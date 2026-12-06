#!/usr/bin/env python3
"""Clean Rhubarb Lip Sync cues for 2D mouth swaps (animator skill).

Usage:
  rhubarb_post.py line.json [--fps 30] [--offset 12.40] [--lead 2] [-o cues.json]

Input: Rhubarb JSON ({"mouthCues": [{"start","end","value"}]}, shapes A–F + G/H/X).
Output: [{"frame", "time", "shape", "blair"}] in film frames (offset = line start in the film):
  1. shift every cue `lead` frames early (the drawing never comes after the sound)
  2. merge cues shorter than 2 frames into a neighbour (closed A/MBP wins over weak vowels)
  3. force every A (M/B/P) to hold a full close for at least 2 frames
  4. on open vowels held > 12 frames, insert a 20 %-closed variant (marked "ease")
  5. return to X (rest) within 5 frames after the last cue of a phrase
Blair names: A=MBP B=etc C=E D=AI E=O F=U G=FV H=L X=rest.
"""
import argparse, json, sys

BLAIR = {"A": "MBP", "B": "etc", "C": "E", "D": "AI", "E": "O", "F": "U", "G": "FV", "H": "L", "X": "rest"}
OPEN = {"C", "D", "E"}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json"); ap.add_argument("--fps", type=float, default=30); ap.add_argument("--offset", type=float, default=0.0)
    ap.add_argument("--lead", type=int, default=2); ap.add_argument("-o", "--out")
    a = ap.parse_args()
    cues = json.load(open(a.json))["mouthCues"]
    fr = lambda t: int(round((t + a.offset) * a.fps))
    seq = [[max(0, fr(c["start"]) - a.lead), max(0, fr(c["end"]) - a.lead), c["value"]] for c in cues]
    # 2. merge short cues
    changed = True
    while changed:
        changed = False
        for i, (s, e, v) in enumerate(seq):
            if e - s < 2 and len(seq) > 1:
                j = i - 1 if i > 0 else i + 1
                if v == "A" and seq[j][2] != "A":
                    seq[j][2] = "A"  # the closed mouth wins
                lo, hi = min(seq[j][0], s), max(seq[j][1], e)
                seq[j][0], seq[j][1] = lo, hi
                del seq[i]; changed = True; break
    # 3. full close for M/B/P
    for i, (s, e, v) in enumerate(seq):
        if v == "A" and e - s < 2:
            seq[i][1] = s + 2
            if i + 1 < len(seq): seq[i + 1][0] = max(seq[i + 1][0], s + 2)
    out = []
    for i, (s, e, v) in enumerate(seq):
        out.append({"frame": s, "time": round(s / a.fps, 3), "shape": v, "blair": BLAIR.get(v, v)})
        # 4. long open vowel eases toward closed
        if v in OPEN and e - s > 12:
            m = s + (e - s) * 2 // 3
            out.append({"frame": m, "time": round(m / a.fps, 3), "shape": v, "blair": BLAIR[v], "ease": 0.2})
        # 5. back to rest after a phrase end
        nxt = seq[i + 1][0] if i + 1 < len(seq) else None
        if v != "X" and (nxt is None or nxt - e > 8):
            r = e + min(5, (nxt - e) if nxt else 5)
            out.append({"frame": r, "time": round(r / a.fps, 3), "shape": "X", "blair": "rest"})
    out.sort(key=lambda c: c["frame"])
    txt = json.dumps(out, indent=1)
    if a.out: open(a.out, "w").write(txt)
    else: print(txt)
    shortest = min((b["frame"] - c["frame"] for c, b in zip(out, out[1:]) if b["frame"] > c["frame"]), default=0)
    print(f"{len(out)} cues; shortest hold {shortest} frames", file=sys.stderr)

if __name__ == "__main__":
    main()
