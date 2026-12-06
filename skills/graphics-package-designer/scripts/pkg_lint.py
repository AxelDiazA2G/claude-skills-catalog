#!/usr/bin/env python3
"""pkg_lint: check a show's PACKAGE.json and a video's TEXT-TRACK.json (research §7). Exit 1 on FAIL.

TEXT-TRACK.json: {"aspect": "16:9"|"9:16", "elements": [{"role", "text", "in", "out", "box": [x,y,w,h],
  "px", "contrast", "vo": "voice-over words within ±2 s", "anim": "verb", "lines": 1}]}
"""
import json, re, sys

def main():
    pkg = json.load(open(sys.argv[1])); tr = json.load(open(sys.argv[2])); res = []
    def add(lv, n, s): res.append((lv, n, s))
    fam = set(pkg.get("families", []))
    add("FAIL" if len({f.split()[0] for f in fam}) > 2 else "PASS", "families", f"{sorted(fam)} (max 2 families outside doc props)")
    add("FAIL" if len(pkg.get("styles", {})) > 8 else "PASS", "styles", f"{len(pkg.get('styles', {}))} named styles (max 8)")
    over = [r for r, m in pkg.get("motion", {}).items() if m.get("overshoot") and r != "stamp"]
    add("FAIL" if over else "PASS", "overshoot", f"overshoot outside stamps: {over or 'none'}")
    fx = [e for e in pkg.get("effects", []) if e in ("drop-shadow", "glow", "glass", "backdrop-blur", "gradient-text", "emoji", "pill")]
    add("FAIL" if fx else "PASS", "effects", f"banned: {fx or 'none'}")
    v = tr.get("aspect", "16:9") == "9:16"
    els = tr.get("elements", [])
    roles = set(pkg.get("styles", {}).keys()) | {"stamp", "doc"}
    norole = [e["text"][:24] for e in els if e.get("role") not in roles]
    add("FAIL" if norole else "PASS", "roles", f"elements without a package role: {norole or 'none'}")
    floor = 36 if v else 28
    small = [e["text"][:24] for e in els if e.get("px", 0) < floor]
    add("FAIL" if small else "PASS", "size", f"text < {floor} px: {small or 'none'}")
    for e in els:
        if e.get("role") != "caption": continue
        L = len(e["text"]); dur = e["out"] - e["in"]; cps = L / max(dur, 1e-3)
        if L > (24 if v else 42) * e.get("lines", 1) or e.get("lines", 1) > 2:
            add("FAIL", "caption-len", f"'{e['text'][:30]}' {L} chars on {e.get('lines', 1)} line(s)")
        if cps > 20: add("FAIL", "caption-cps", f"'{e['text'][:30]}' {cps:.1f} cps (max 20)")
        if not (0.2 <= dur <= 7): add("FAIL", "caption-dur", f"'{e['text'][:30]}' {dur:.2f} s")
    lowc = [e["text"][:24] for e in els if e.get("contrast", 99) < (3 if e.get("px", 0) >= 48 else 4.5)]
    add("FAIL" if lowc else "PASS", "contrast", f"below WCAG: {lowc or 'none'}")
    x0, x1, y0, y1 = (90, 990, 270, 1250) if v else (96, 1824, 54, 1026)
    out = [e["text"][:24] for e in els if "box" in e and not (e["box"][0] >= x0 and e["box"][0] + e["box"][2] <= x1 and e["box"][1] >= y0 and e["box"][1] + e["box"][3] <= y1)]
    add("FAIL" if out else "PASS", "safe-area", f"outside the safe area: {out or 'none'}")
    t_points = sorted({round(e["in"] + 0.01, 2) for e in els})
    worst = max((sum(1 for e in els if e["in"] <= t < e["out"]) for t in t_points), default=0)
    worstL = max((sum(1 for e in els if e["in"] <= t < e["out"] and e["role"] == "label") for t in t_points), default=0)
    add("FAIL" if worst > 3 or worstL > 2 else "PASS", "simultaneous", f"max {worst} text elements at once (<= 3), {worstL} labels (<= 2)")
    def need(e):
        w = len(e["text"].split()); c = len(e["text"])
        return {"label": max(1.5, 0.3 * w + 0.5), "note": max(2, c / 15), "lower3": 3, "quote": w / 3 + 1}.get(e["role"], 0)
    shorth = [e["text"][:24] for e in els if e["out"] - e["in"] < need(e)]
    add("FAIL" if shorth else "PASS", "hold", f"held too briefly: {shorth or 'none'}")
    echo = []
    for e in els:
        if e["role"] in ("label", "note") and e.get("vo"):
            w = re.findall(r"[a-z0-9']+", e["text"].lower()); vo = set(re.findall(r"[a-z0-9']+", e["vo"].lower()))
            if len(w) >= 3 and sum(x in vo for x in w) / len(w) > 0.5: echo.append(e["text"][:24])
    add("FAIL" if echo else "PASS", "echo", f"labels/notes echoing the narration: {echo or 'none'}")
    hooks = [e for e in els if e["role"] == "hook"]
    for h in hooks:
        if h["in"] > 0.4 or len(h["text"].split()) > 7: add("FAIL", "hook", f"hook '{h['text'][:30]}' late ({h['in']} s) or > 7 words")
    anims = [e.get("anim") for e in els if e["role"] != "caption" and e.get("anim")]
    if anims:
        top = max(anims.count(a) for a in set(anims)) / len(anims)
        add("FAIL" if top > 0.4 and len(anims) >= 5 else "PASS", "sameness", f"{top*100:.0f}% of entrances share one animation (max 40%)")
    print(f"pkg_lint {pkg.get('show')} / {sys.argv[2]}"); fails = 0
    for lv, n, s in res: print(f"  {lv:4}  {n:13} {s}"); fails += lv == "FAIL"
    print("RESULT:", "FAIL" if fails else "PASS"); sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
