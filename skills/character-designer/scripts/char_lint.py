#!/usr/bin/env python3
"""char_lint: fail a code-drawn character that falls into the stock-vector template.

Usage:
  char_lint.py concept.svg [--face face.json --compare other_face.json ...] [--silhouette] [--px 900]

It renders the SVG with headless Chrome on white, builds the figure mask, and reads the SVG source.
Checks (FAIL = exit 1; thresholds come from the 2026-10-21 painter failure, see SKILL.md):
  palette     >12 distinct fills, or >2 high-saturation fills (HSV S>0.75 and V>0.6)
  shading     any hue with >3 lightness variants (shadow + highlight bands on every part)
  line        median outline stroke > 0.6% of figure height
  symmetry    silhouette vs its mirror IoU >= 0.92 FAIL (front A-pose), >= 0.85 WARN
  dominance   largest single colour region < 20% of figure area FAIL, < 30% WARN
  ladder      coefficient of variation of row widths < 0.25 FAIL (even ladder of sizes)
  detail      > 25 small shapes (< 0.15% of figure area each)
  face        face chart equal to a compared chart: < 2 differing categorical fields, or spacing and
              cluster height both within 15%
--silhouette runs only symmetry, ladder and dominance-by-mass (for G4 thumbnails).
"""
import argparse, colorsys, glob, json, os, re, shutil, statistics, subprocess, sys, tempfile
import numpy as np
from PIL import Image
from scipy import ndimage

def chrome():
    for c in (shutil.which("chromium"), shutil.which("google-chrome"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              *sorted(glob.glob(os.path.expanduser("~/Library/Caches/ms-playwright/chromium-*/chrome-mac*/Chromium.app/Contents/MacOS/Chromium")))):
        if c and os.path.exists(c): return c
    sys.exit("no Chrome/Chromium found")

def render(svg_path, px):
    s = open(svg_path).read()
    s = re.sub(r"(<svg\b[^>]*?)\s(width|height)=\"[^\"]*\"", r"\1", s)
    s = re.sub(r"(<svg\b[^>]*?)\s(width|height)=\"[^\"]*\"", r"\1", s)
    s = s.replace("<svg", f'<svg style="height:{px}px;width:auto;display:block"', 1)
    d = tempfile.mkdtemp()
    open(f"{d}/p.html", "w").write(f'<html><body style="margin:0;background:#fff">{s}</body></html>')
    subprocess.run([chrome(), "--headless", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=2000",
                    f"--screenshot={d}/p.png", f"--window-size={px * 2},{px}", f"file://{d}/p.html"], check=True, stderr=subprocess.DEVNULL)
    return np.asarray(Image.open(f"{d}/p.png").convert("RGB")).astype(np.int16)

def hexes(svg):
    cols = re.findall(r'fill="(#[0-9a-fA-F]{6}|#[0-9a-fA-F]{3})"', svg)
    out = []
    for c in cols:
        c = c.lower()
        if len(c) == 4: c = "#" + "".join(ch * 2 for ch in c[1:])
        if c not in ("#ffffff",): out.append(c)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("svg"); ap.add_argument("--face"); ap.add_argument("--compare", nargs="*", default=[])
    ap.add_argument("--silhouette", action="store_true"); ap.add_argument("--px", type=int, default=900)
    a = ap.parse_args()
    src = open(a.svg).read()
    img = render(a.svg, a.px)
    mask = (np.abs(img - 255).sum(axis=2) > 24)
    # drop the faint ground shadow / soft shapes: keep pixels that are not near-white-grey
    rows = np.where(mask.any(axis=1))[0]; cols = np.where(mask.any(axis=0))[0]
    if len(rows) == 0: sys.exit("empty render")
    y0, y1, x0, x1 = rows[0], rows[-1], cols[0], cols[-1]
    fig_h = y1 - y0 + 1
    m = mask[y0:y1 + 1, x0:x1 + 1]; im = img[y0:y1 + 1, x0:x1 + 1]
    area = m.sum()
    res = []  # (level, name, message)
    def add(level, name, msg): res.append((level, name, msg))

    # symmetry: mirror around the mask's centroid column
    cx = int(round(np.nonzero(m)[1].mean())); w = m.shape[1]
    half = min(cx, w - cx - 1)
    L = m[:, cx - half:cx]; R = m[:, cx + 1:cx + 1 + half][:, ::-1]
    iou = (L & R).sum() / max(1, (L | R).sum())
    add("FAIL" if iou >= 0.92 else "WARN" if iou >= 0.85 else "PASS", "symmetry", f"mirror IoU {iou:.2f} (front A-pose if >= 0.92)")
    # ladder: variation of row widths
    widths = m.sum(axis=1).astype(float); widths = widths[widths > 0]
    cv = widths.std() / widths.mean()
    add("FAIL" if cv < 0.25 else "PASS", "ladder", f"row-width variation {cv:.2f} (need >= 0.25: one mass must dominate)")
    # dominance: largest colour region share (quantised colours inside the mask)
    q = (im // 24).astype(np.int32); key = q[..., 0] * 10000 + q[..., 1] * 100 + q[..., 2]
    ink = (img[y0:y1 + 1, x0:x1 + 1].sum(axis=2) < 200)  # outline pixels don't count as a mass
    _, counts = np.unique(key[m & ~ink], return_counts=True)
    dom = counts.max() / max(1, (m & ~ink).sum()) if len(counts) else 0
    add("FAIL" if dom < 0.20 else "WARN" if dom < 0.30 else "PASS", "dominance", f"largest colour mass {dom*100:.0f}% of figure (need >= 30%)")
    if not a.silhouette:
        cs = hexes(src); distinct = sorted(set(cs))
        hs = [colorsys.rgb_to_hsv(*(int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))) for c in distinct]
        sat = [c for c, (_h, s_, v) in zip(distinct, hs) if s_ > 0.75 and v > 0.6]
        add("FAIL" if len(distinct) > 12 or len(sat) > 2 else "PASS", "palette",
            f"{len(distinct)} fills; high-saturation: {', '.join(sat) or 'none'} (max 12 fills, max 2 saturated)")
        buckets = {}
        for h, s_, v in hs:
            if s_ < 0.15: continue
            buckets.setdefault(int(h * 24), set()).add(round(v * 20))
        worst = max((len(v) for v in buckets.values()), default=0)
        add("FAIL" if worst > 3 else "PASS", "shading", f"max lightness variants of one hue: {worst} (more than 3 = rendered shading bands)")
        sw = [float(x) for x in re.findall(r'stroke-width="([0-9.]+)"', src)]
        vb = re.search(r'viewBox="([-0-9.]+) ([-0-9.]+) ([0-9.]+) ([0-9.]+)"', src)
        if sw and vb:
            fig_units = fig_h / a.px * float(vb.group(4))   # figure height in SVG units
            frac = statistics.median(sw) / fig_units
            add("FAIL" if frac > 0.006 else "PASS", "line", f"median stroke {frac*100:.2f}% of figure height (max 0.6%)")
        # small designed shapes: components between 30 px (above anti-alias specks) and 0.15% of the figure
        q2 = (im // 40).astype(np.int32); key2 = q2[..., 0] * 10000 + q2[..., 1] * 100 + q2[..., 2]
        small = 0; lo = max(30, int(0.00004 * area)); hi = 0.0015 * area
        for k in np.unique(key2[m & ~ink]):
            comp, cn = ndimage.label((key2 == k) & m & ~ink)
            if cn:
                sizes = np.asarray(ndimage.sum(np.ones(comp.shape), comp, list(range(1, cn + 1))), dtype=float)
                small += int(((sizes >= lo) & (sizes < hi)).sum())
        add("FAIL" if small > 25 else "PASS", "detail", f"{small} small shapes (< 0.15% of figure area each; budget 25)")
    if a.face and a.compare:
        me = json.load(open(a.face)); cat = ["eye_type", "brow_type", "nose_type", "mouth_type", "head_shape"]
        for other in a.compare:
            o = json.load(open(other))
            diff = sum(1 for f_ in cat if me.get(f_) != o.get(f_))
            sp = abs(me.get("eye_spacing", 0) - o.get("eye_spacing", 0)) / max(1e-6, o.get("eye_spacing", 1))
            ch = abs(me.get("cluster_height", 0) - o.get("cluster_height", 0)) / max(1e-6, o.get("cluster_height", 1))
            ok = diff >= 2 and (sp >= 0.15 or ch >= 0.15)
            add("PASS" if ok else "FAIL", "face", f"vs {os.path.basename(other)}: {diff} categorical differences, spacing Δ{sp*100:.0f}%, cluster Δ{ch*100:.0f}% (need >= 2 and >= 15%)")
    fails = 0
    print(f"char_lint {os.path.basename(a.svg)}  (figure {fig_h}px tall in render)")
    for level, name, msg in res:
        print(f"  {level:4}  {name:9} {msg}")
        fails += level == "FAIL"
    print("RESULT:", "FAIL" if fails else "PASS")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
