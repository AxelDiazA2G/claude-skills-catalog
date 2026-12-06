#!/usr/bin/env python3
"""Four frame tests for style frames and design boards (motion-designer skill).

Usage:
  frame_tests.py frame.png [--focus x,y,w,h] [--out DIR]

Writes <name>_grey.png, <name>_thumb160.png and <name>_values.png (posterised to the value
groups found) next to the frame (or into --out), and prints a report:
  - value groups: L* clustering into at most 6 groups, with each group's share of the frame
  - focal box (if given): WCAG contrast between the box's inner edge ring and the ring just outside
    it, and whether the box holds the frame's highest local contrast and most saturated colour
The silhouette test needs a mask, so run it on the asset itself (asset-creator's model sheet).
"""
import argparse, os, sys
import numpy as np
from PIL import Image

def rel_lum(rgb):
    c = rgb / 255.0
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]

def lstar(Y):
    f = np.where(Y > 216 / 24389, np.cbrt(Y), (24389 / 27 * Y + 16) / 116)
    return 116 * f - 16

def groups(L, k_max=6):
    """1-D k-means on L*, choosing k by the largest gap; returns centres and labels."""
    v = L.ravel()[:: max(1, L.size // 200000)]
    best = None
    for k in range(2, k_max + 1):
        c = np.percentile(v, np.linspace(5, 95, k))
        for _ in range(25):
            lab = np.argmin(np.abs(v[:, None] - c[None, :]), axis=1)
            c = np.array([v[lab == i].mean() if np.any(lab == i) else c[i] for i in range(k)])
        c = np.sort(c)
        gaps = np.diff(c)
        if best is None or (gaps.min() >= 8 and k > len(best)):
            best = c
    assert best is not None
    lab = np.argmin(np.abs(L[..., None] - best[None, None, :]), axis=2)
    return best, lab

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frame")
    ap.add_argument("--focus", help="x,y,w,h of the focal subject box in frame pixels")
    ap.add_argument("--out")
    a = ap.parse_args()
    img = Image.open(a.frame).convert("RGB")
    rgb = np.asarray(img).astype(np.float64)
    Y = rel_lum(rgb)
    L = lstar(Y)
    out = a.out or os.path.dirname(os.path.abspath(a.frame))
    os.makedirs(out, exist_ok=True)
    base = os.path.splitext(os.path.basename(a.frame))[0]
    Image.fromarray(np.clip(L / 100 * 255, 0, 255).astype(np.uint8)).save(os.path.join(out, f"{base}_grey.png"))
    t = img.copy(); t.thumbnail((160, 160 * img.height // img.width)); t.save(os.path.join(out, f"{base}_thumb160.png"))
    centres, lab = groups(L)
    post = (centres[lab] / 100 * 255).astype(np.uint8)
    Image.fromarray(post).save(os.path.join(out, f"{base}_values.png"))
    shares = [float((lab == i).mean()) for i in range(len(centres))]
    print(f"value groups: {len(centres)}  (L* centres {', '.join(f'{c:.0f}' for c in centres)})")
    print("  shares: " + ", ".join(f"G{i+1} {s*100:.0f}%" for i, s in enumerate(shares)))
    print("  PASS" if len(centres) <= 5 else "  WARN: more than 5 value groups; merge similar values")
    if a.focus:
        x, y, w, h = [int(v) for v in a.focus.split(",")]
        r = max(4, min(w, h) // 20)
        inner = np.zeros(L.shape, bool)
        inner[y:y + h, x:x + w] = True
        core = np.zeros(L.shape, bool); core[y + r:y + h - r, x + r:x + w - r] = True
        ring_in = inner & ~core
        grown = np.zeros(L.shape, bool); grown[max(0, y - r):y + h + r, max(0, x - r):x + w + r] = True
        ring_out = grown & ~inner
        yi, yo = float(np.median(Y[ring_in])), float(np.median(Y[ring_out]))
        cr = (max(yi, yo) + 0.05) / (min(yi, yo) + 0.05)
        print(f"focal edge contrast (median ring in vs out): {cr:.2f}:1  {'PASS' if cr >= 3 else 'FAIL (need >= 3:1)'}")
        gi, go = np.bincount(lab[ring_in]).argmax(), np.bincount(lab[ring_out]).argmax()
        print(f"focal value group {gi+1} vs behind {go+1}: {'PASS' if gi != go else 'FAIL (same group)'}")
        mx, mn = rgb.max(axis=2), rgb.min(axis=2)
        sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
        top = sat >= np.percentile(sat, 99.5)
        frac = float((top & inner).sum() / max(1, top.sum()))
        print(f"most-saturated 0.5% of pixels inside the focal box: {frac*100:.0f}%  {'PASS' if frac >= 0.5 else 'CHECK: accent colour is used elsewhere'}")
    print(f"wrote {base}_grey.png, {base}_thumb160.png, {base}_values.png to {out}")

if __name__ == "__main__":
    sys.exit(main())
