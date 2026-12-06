#!/usr/bin/env python3
"""info_lint: check an in-video graphic's GRAPHIC.json against the infographic-designer rules.

Usage: info_lint.py GRAPHIC.json      (exit 1 on any FAIL)
The checks mirror research L1–L25 (references/infographic-research.md §6).
"""
import json, re, sys

def main():
    g = json.load(open(sys.argv[1]))
    res = []
    def add(lv, n, m): res.append((lv, n, m))
    labels = g.get("labels", [])
    small = [l for l in labels if l.get("px", 0) < 32]
    lowish = [l for l in labels if 32 <= l.get("px", 0) < 40]
    add("FAIL" if small else "WARN" if lowish else "PASS", "text-size",
        f"{len(small)} labels < 32 px, {len(lowish)} at 32–39 px (target >= 40 px at 1080p)")
    if g.get("hero_number_px", 0):
        add("FAIL" if g["hero_number_px"] < 120 else "PASS", "hero-number", f"hero number {g['hero_number_px']} px (>= 120)")
    ser = g.get("series", [])
    hl = [s for s in ser if s.get("highlight")]
    add("FAIL" if len(ser) > 5 else "PASS", "series", f"{len(ser)} series (max 5)")
    add("FAIL" if len(hl) != 1 else "PASS", "highlight", f"{len(hl)} highlighted series (exactly 1)")
    add("FAIL" if len(labels) > 6 else "PASS", "labels", f"{len(labels)} labels at once (max 6)")
    add("FAIL" if g.get("ticks_per_axis", 0) > 6 else "PASS", "ticks", f"{g.get('ticks_per_axis', 0)} ticks per axis (max 6)")
    add("FAIL" if g.get("legend") else "PASS", "legend", "legend present" if g.get("legend") else "no legend (direct labels)")
    for s in ser:
        if s.get("kind") == "bar" and not s.get("baseline_zero"):
            add("FAIL", "baseline", f"bar series '{s['name']}' without a zero baseline")
        if s.get("kind") == "line" and not s.get("baseline_zero") and not s.get("break_glyph"):
            lo, hi = s.get("data_min", 0), s.get("data_max", 1)
            if lo > 0 and lo <= 0.5 * hi:
                add("FAIL", "baseline", f"line '{s['name']}': data near 0 without a zero baseline or break glyph")
    lf = g.get("lie_factor", 1.0)
    add("FAIL" if not (0.95 <= lf <= 1.05) else "PASS", "lie-factor", f"lie factor {lf} (0.95–1.05)")
    add("FAIL" if g.get("area_scaled_icons") else "PASS", "isotype", "area-scaled icons" if g.get("area_scaled_icons") else "no area-scaled icons")
    add("FAIL" if not g.get("units") else "PASS", "units", "units present" if g.get("units") else "numbers without units")
    if g.get("time_compressed"):
        add("FAIL" if not g.get("time_compression_note") else "PASS", "time-note", "time compression stated" if g.get("time_compression_note") else "time compressed with no note")
    chars = sum(len(l.get("text", "")) for l in labels)
    need = max(1.5, chars / 15) + 0.5 * g.get("comparisons", 0)
    add("FAIL" if g.get("hold_s", 0) < need else "PASS", "hold", f"hold {g.get('hold_s', 0)} s (need >= {need:.1f} s for {chars} chars)")
    bad_tr = [t for t in g.get("transitions_s", []) if not (0.5 <= t <= 1.2)]
    add("FAIL" if bad_tr else "PASS", "transitions", f"transitions {g.get('transitions_s', [])} (0.5–1.2 s each)")
    fps = g.get("fps", 30)
    for s in g.get("sync", []):
        d = (s["mark_land_s"] - s["keyword_s"]) * fps
        add("FAIL" if not (-3 <= d <= 2) else "PASS", "sync", f"'{s['keyword']}' lands {d:+.1f} frames from the word (−3…+2)")
    if g.get("count_up_s", 0):
        add("FAIL" if g["count_up_s"] > 3 or g.get("final_hold_s", 0) < 1 else "PASS", "counter", f"count {g['count_up_s']} s, final hold {g.get('final_hold_s', 0)} s")
    vo = set(re.findall(r"[a-z']+", g.get("vo_line", "").lower()))
    for l in labels:
        w = re.findall(r"[a-z']+", l.get("text", "").lower())
        if len(w) >= 3 and vo:
            ov = sum(1 for x in w if x in vo) / len(w)
            if ov >= 0.5: add("FAIL", "redundancy", f"label '{l['text']}' repeats the narration ({ov*100:.0f}% shared words)")
    pal = {c.lower() for c in g.get("palette_allowed", [])}
    offp = [s["color"] for s in ser if pal and s.get("color", "").lower() not in pal]
    add("FAIL" if offp or g.get("gradients_on_marks") else "PASS", "palette", f"off-palette {offp}, gradients {g.get('gradients_on_marks')}")
    if g.get("period"):
        anach = [e for e in g.get("effects", []) if e in ("glow", "drop-shadow", "glassmorphism", "rounded-card", "neon", "donut", "pie", "3d")]
        add("FAIL" if anach else "PASS", "period", f"anachronisms for {g['period']}: {anach or 'none'}")
    add("FAIL" if " and " in g.get("takeaway", "") else "PASS", "one-idea", f"takeaway: \"{g.get('takeaway', '')}\"")
    print(f"info_lint {g.get('id', sys.argv[1])}")
    fails = 0
    for lv, n, m in res:
        print(f"  {lv:4}  {n:12} {m}"); fails += lv == "FAIL"
    print("RESULT:", "FAIL" if fails else "PASS"); sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
