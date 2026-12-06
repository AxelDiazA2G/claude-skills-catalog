#!/usr/bin/env python3
"""bg_lint: fail a background or layout frame that falls into the careless/stock background trap.

Usage:
  bg_lint.py frame.png [--focus x,y,w,h] [--ignore x,y,w,h ...]

Run it on a rendered frame (PNG). --focus is the subject's box (character or hero prop).
--ignore boxes (captions, UI) are excluded from all measurements.

Checks (FAIL = exit 1; thresholds from the 2026-10-21 Tacoma failure, see SKILL.md):
  darks       pixels with L* < 35 under 5% of the frame (no value structure; everything mid-pastel)
  groups      fewer than 3 value groups, or one group above 70% of the frame
  empty       over 35% of 32-px blocks are "empty gradient" (L* std < 1.5 and no edges)
  horizon     the strongest horizontal edge sits in the middle band (45–55% of the height); WARN
  framing     no dark mass touching the frame edge (outer 10%: under 8% of it darker than the frame median by 25 L*); WARN
  saturation  over 25% of pixels with HSV S > 0.70 (stock saturated cliché palette)
  detail      edge density nearly uniform across a 4×4 grid (CV < 0.35) = detail spread evenly
  focus       with --focus: edge density inside the focus box under 1.5× the frame average
"""
import argparse, sys
import numpy as np
from PIL import Image

def lab_L(rgb):
    c = rgb / 255.0
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    Y = 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]
    f = np.where(Y > 216 / 24389, np.cbrt(Y), (24389 / 27 * Y + 16) / 116)
    return 116 * f - 16

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frame"); ap.add_argument("--focus"); ap.add_argument("--ignore", nargs="*", default=[])
    a = ap.parse_args()
    rgb = np.asarray(Image.open(a.frame).convert("RGB")).astype(float)
    H, W = rgb.shape[:2]
    keep = np.ones((H, W), bool)
    for b in a.ignore:
        x, y, w, h = [int(v) for v in b.split(",")]; keep[y:y + h, x:x + w] = False
    L = lab_L(rgb)
    gy, gx = np.gradient(L); edge = np.hypot(gx, gy) > 6
    res = []
    def add(level, name, msg): res.append((level, name, msg))
    Lk = L[keep]
    dark = float((Lk < 35).mean())
    add("FAIL" if dark < 0.05 else "PASS", "darks", f"{dark*100:.1f}% of the frame below L*35 (need >= 5%: a dark family must exist)")
    hist, _ = np.histogram(Lk, bins=[0, 25, 45, 65, 85, 101])
    shares = hist / hist.sum(); groups = int((shares > 0.04).sum())
    add("FAIL" if groups < 3 or shares.max() > 0.70 else "PASS", "groups", f"{groups} value groups; largest {shares.max()*100:.0f}% (need >= 3 and <= 70%)")
    bs = 32; empty = tot = 0
    for y in range(0, H - bs, bs):
        for x in range(0, W - bs, bs):
            if not keep[y:y + bs, x:x + bs].all(): continue
            tot += 1
            blk = L[y:y + bs, x:x + bs]
            if blk.std() < 1.5 and not edge[y:y + bs, x:x + bs].any(): empty += 1
    ef = empty / max(1, tot)
    add("FAIL" if ef > 0.35 else "PASS", "empty", f"{ef*100:.0f}% of blocks are empty gradient (max 35%: big areas need designed shapes)")
    rows = np.abs(gy).mean(axis=1); r = int(np.argmax(rows[int(H * 0.05):int(H * 0.95)])) + int(H * 0.05)
    add("WARN" if 0.45 <= r / H <= 0.55 else "PASS", "horizon", f"strongest horizontal edge at {r/H*100:.0f}% of the height (avoid the middle band)")
    med = np.median(Lk); border = np.zeros((H, W), bool)
    bw, bh = int(W * 0.1), int(H * 0.1)
    border[:bh, :] = border[-bh:, :] = True; border[:, :bw] = border[:, -bw:] = True
    border &= keep
    fr = float((L[border] < med - 25).mean())
    add("WARN" if fr < 0.08 else "PASS", "framing", f"{fr*100:.0f}% of the frame edge is dark framing mass (want >= 8% foreground framing)")
    mx, mn = rgb.max(axis=2), rgb.min(axis=2); S = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    sat = float((S[keep] > 0.70).mean())
    add("FAIL" if sat > 0.25 else "PASS", "saturation", f"{sat*100:.0f}% of pixels highly saturated (max 25%)")
    cells = []
    for i in range(4):
        for j in range(4):
            ys, xs = slice(i * H // 4, (i + 1) * H // 4), slice(j * W // 4, (j + 1) * W // 4)
            k = keep[ys, xs]
            if k.mean() > 0.5: cells.append(edge[ys, xs][k].mean())
    cv = np.std(cells) / max(1e-6, np.mean(cells))
    add("FAIL" if cv < 0.35 else "PASS", "detail", f"edge-density variation across the frame {cv:.2f} (need >= 0.35: detail must cluster, not spread evenly)")
    if a.focus:
        x, y, w, h = [int(v) for v in a.focus.split(",")]
        inside = edge[y:y + h, x:x + w][keep[y:y + h, x:x + w]].mean(); allm = edge[keep].mean()
        ratio = inside / max(1e-6, allm)
        add("FAIL" if ratio < 1.5 else "PASS", "focus", f"detail at the focus is {ratio:.2f}× the frame average (need >= 1.5)")
    print(f"bg_lint {a.frame}  ({W}x{H})")
    fails = 0
    for lv, n, m in res:
        print(f"  {lv:4}  {n:10} {m}"); fails += lv == "FAIL"
    print("RESULT:", "FAIL" if fails else "PASS")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
