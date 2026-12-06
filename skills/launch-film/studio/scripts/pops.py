#!/usr/bin/env python3
"""Scan a rendered video for single-frame pops and sudden jumps.

    python3 scripts/pops.py out/film.mp4 [--ignore 7.93,12.4]

A pop is a frame that differs from both neighbours while the neighbours match each other (something flashed
for one frame). A jump is a frame-difference spike 3x the median of the 8 frames around it (half the screen
changed in one frame: a flood that is too fast, a layer that snapped). Times within 0.05 s of --ignore are skipped.
"""
import os, subprocess, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sfx import ffmpeg  # noqa: E402

path = sys.argv[1]
ign = [float(v) for v in sys.argv[sys.argv.index('--ignore') + 1].split(',')] if '--ignore' in sys.argv else []
info = subprocess.run([ffmpeg(), '-hide_banner', '-i', path], capture_output=True, text=True).stderr
fps = float(next(s for s in info.split(',') if ' fps' in s).split()[0])
W, H = 192, 108
raw = subprocess.run([ffmpeg(), '-v', 'error', '-i', path, '-vf', f'scale={W}:{H},format=gray', '-f', 'rawvideo', '-'],
                     capture_output=True, check=True).stdout
f = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
d1 = np.abs(np.diff(f, axis=0)).mean((1, 2))            # d1[i] = |f[i+1] - f[i]|
d2 = np.abs(f[2:] - f[:-2]).mean((1, 2))                 # d2[i] = |f[i+2] - f[i]|
found = []
for i in range(1, len(f) - 1):
    a, b, skip = d1[i - 1], d1[i], d2[i - 1]
    t = i / fps
    if any(abs(t - g) < 0.05 for g in ign):
        continue
    if min(a, b) > 1.5 and skip < 0.35 * min(a, b):
        found.append((t, 'pop', round(float(min(a, b)), 2)))
    lo, hi = max(0, i - 4), min(len(d1), i + 5)
    around = np.median(np.r_[d1[lo:i - 1], d1[i + 1:hi]]) if hi - lo > 2 else 0
    if b > 3 * max(around, 0.4) and b > 2.5:
        found.append((t, 'jump', round(float(b), 2)))
print(f'{path}: {len(f)} frames at {fps:g} fps, mean frame change {d1.mean():.2f}')
for t, k, v in found:
    print(f'  {k:4s} at {t:7.3f}s (frame {round(t * fps)}), size {v}')
print('clean' if not found else f'{len(found)} to look at: render stills around them with scripts/stills.mjs --times')
json.dump([{'t': t, 'kind': k, 'size': v} for t, k, v in found], open(os.path.splitext(path)[0] + '.pops.json', 'w'))
