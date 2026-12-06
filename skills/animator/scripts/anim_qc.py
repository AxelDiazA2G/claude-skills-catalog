#!/usr/bin/env python3
"""Automated animation QC on a per-frame pose log (animator skill).

Usage:
  anim_qc.py pose_log.jsonl [--fps 30] [--limits RIG.json] [--audio-onsets onsets.json]

Each line of pose_log.jsonl is one rendered frame:
  {"frame": 0, "bones": {"thigh_l": 12.0, ...}, "feet": {"l": [x, y], "r": [x, y]},
   "planted": {"l": true, "r": true}, "cog": [x, y], "held": false, "falling": false,
   "mouth": "X", "blink": 0.0, "face_visible": true, "squash_area": 1.0,
   "pairs": [["upperarm_l", "upperarm_r"], ["thigh_l", "thigh_r"]]}
Only the fields you log are checked. Exits 1 if any check fails.
"""
import argparse, json, sys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("log"); ap.add_argument("--fps", type=float, default=30)
    ap.add_argument("--limits"); ap.add_argument("--audio-onsets")
    a = ap.parse_args()
    fr = [json.loads(l) for l in open(a.log) if l.strip()]
    fails = []
    lim = {}
    if a.limits:
        for b in json.load(open(a.limits)).get("bones", []):
            if "limits" in b: lim[b["name"]] = b["limits"]
    for side in ("l", "r"):  # foot slide
        prev = None
        for f in fr:
            p = f.get("feet", {}).get(side); pl = f.get("planted", {}).get(side)
            if p and pl and prev and prev[1]:
                d = ((p[0] - prev[0][0]) ** 2 + (p[1] - prev[0][1]) ** 2) ** 0.5
                if d > 0.5: fails.append(f"frame {f['frame']}: foot {side} slides {d:.2f} px while planted")
            prev = (p, pl) if p else None
    for f in fr:  # joint limits
        for b, ang in f.get("bones", {}).items():
            if b in lim and not (lim[b][0] - 0.5 <= ang <= lim[b][1] + 0.5):
                fails.append(f"frame {f['frame']}: {b} {ang:.1f}° outside {lim[b]}")
    run = {}  # twinning
    for f in fr:
        for pa in f.get("pairs", []):
            k = tuple(pa); x, y = f["bones"].get(pa[0]), f["bones"].get(pa[1])
            if x is None or y is None: continue
            run[k] = run.get(k, 0) + 1 if abs(abs(x) - abs(y)) < 5 else 0
            if run[k] == int(12 * a.fps / 24):
                fails.append(f"frame {f['frame']}: {pa[0]}/{pa[1]} twinned (within 5° for 12+ frames)")
    shapes = [(f["frame"], f.get("mouth")) for f in fr if "mouth" in f]  # mouth holds
    i = 0
    while i < len(shapes):
        j = i
        while j + 1 < len(shapes) and shapes[j + 1][1] == shapes[i][1]: j += 1
        if j - i + 1 < 2 and 0 < i and j + 1 < len(shapes):
            fails.append(f"frame {shapes[i][0]}: mouth {shapes[i][1]} held only {j-i+1} frame")
        i = j + 1
    last = None  # blinks
    for f in fr:
        if not f.get("face_visible", True): last = f["frame"]; continue
        if f.get("blink", 0) >= 0.9 or last is None: last = f["frame"]
        if f["frame"] - last > 8 * a.fps:
            fails.append(f"frame {f['frame']}: no blink for 8 s"); last = f["frame"]
    for f in fr:  # balance
        if f.get("held") and not f.get("falling") and "cog" in f and "feet" in f:
            xs = sorted(p[0] for p in f["feet"].values())
            if not (xs[0] - 4 <= f["cog"][0] <= xs[-1] + 4):
                fails.append(f"frame {f['frame']}: centre of gravity outside the base on a held pose")
    for f in fr:  # squash volume
        if abs(f.get("squash_area", 1.0) - 1.0) > 0.10:
            fails.append(f"frame {f['frame']}: squash area drift {abs(f['squash_area']-1)*100:.0f}%")
    if a.audio_onsets:  # mouth cue must not trail its sound
        on = json.load(open(a.audio_onsets))
        first_open = {}
        for fnum, m in shapes:
            if m not in ("X", None):
                first_open.setdefault(round(fnum / a.fps, 2), m)
        for t in on:
            near = [ft for ft in first_open if 0 <= ft - t <= 0.5]
            if near and min(near) - t > 0.0 and not [ft for ft in first_open if -0.15 <= ft - t <= 0.0]:
                fails.append(f"t={t:.2f}s: first mouth shape after the audio onset")
    print(f"checked {len(fr)} frames: {len(fails)} problems")
    for x in fails[:60]: print("  " + x)
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
