#!/usr/bin/env python3
"""map_lint: check a map beat's MAP.json against map-designer rules (research §6). Exit 1 on FAIL."""
import json, sys

def main():
    m = json.load(open(sys.argv[1])); res = []
    def add(lv, n, s): res.append((lv, n, s))
    labels = m.get("labels", [])
    small = [l["text"] for l in labels if l.get("px", 0) < 28]
    area_small = [l["text"] for l in labels if l.get("kind") == "area" and l.get("px", 0) < 40]
    add("FAIL" if small or area_small else "PASS", "label-size", f"<28 px: {small or 'none'}; area labels <40 px: {area_small or 'none'}")
    acc = [l for l in labels if l.get("accent")]
    add("FAIL" if len(labels) > 7 or len(acc) != 1 else "PASS", "label-count", f"{len(labels)} labels (max 7), {len(acc)} accent (exactly 1)")
    add("FAIL" if m.get("labels_per_second_max", 0) > 3 else "PASS", "label-rate", f"{m.get('labels_per_second_max')} new labels per second (max 3)")
    short = [l["text"] for l in labels if l.get("dwell_s", 0) < max(1.2, 0.3 * len(l["text"].split()) + 0.5)]
    add("FAIL" if short else "PASS", "dwell", f"too short: {short or 'none'}")
    add("FAIL" if m.get("label_collisions", 1) else "PASS", "collisions", f"{m.get('label_collisions')} label collisions")
    upside = [l["text"] for l in labels if not -90 <= l.get("rotation_deg", 0) <= 90]
    add("FAIL" if upside else "PASS", "upright", f"upside-down: {upside or 'none'}")
    water_bad = [l["text"] for l in labels if l.get("kind") == "water" and not l.get("italic")]
    add("FAIL" if water_bad else "PASS", "water-italic", f"non-italic water labels: {water_bad or 'none'}")
    add("FAIL" if m.get("land_water_deltaL", 0) < 8 else "PASS", "land-water", f"ΔL* {m.get('land_water_deltaL')} (>= 8)")
    add("FAIL" if m.get("hue_count", 99) > 5 else "PASS", "hues", f"{m.get('hue_count')} hues (max 5)")
    add("FAIL" if m.get("base_chroma_max", 1) > 0.05 or m.get("accent_chroma", 0) < 0.12 else "PASS", "chroma",
        f"base chroma {m.get('base_chroma_max')} (<= 0.05), accent {m.get('accent_chroma')} (>= 0.12)")
    e = m.get("extent_deg", {}); proj = m.get("projection", "")
    merc = "mercator" in proj.lower()
    add("FAIL" if merc and (e.get("lat_span", 0) > 15 or e.get("max_abs_lat", 0) > 60) else "PASS", "projection", f"{proj} for a {e.get('lat_span')}° latitude span")
    add("FAIL" if not m.get("as_of") else "PASS", "as-of", f"as_of {m.get('as_of')}")
    bad_layers = [b["name"] for b in m.get("border_layers", []) if not (b["valid_from"] <= m.get("as_of", "") <= b["valid_to"])]
    add("FAIL" if bad_layers else "PASS", "border-dates", f"layers not valid on the as-of date: {bad_layers or 'none'}")
    add("FAIL" if not m.get("anchor_tests") and m.get("border_layers") else "PASS", "anchors", f"{len(m.get('anchor_tests', []))} anchor tests")
    bad_lic = [s["name"] for s in m.get("sources", []) if s.get("licence", "").lower() in ("non-commercial", "proprietary", "unknown", "cc-by-nc")]
    add("FAIL" if bad_lic else "PASS", "licence", f"unusable data: {bad_lic or 'none'}")
    if m.get("osm_used"):
        add("FAIL" if not m.get("osm_credit_visible_s", 0) >= 3 else "PASS", "osm-credit", "OSM credit visible >= 3 s")
    span = m.get("span_km", 0)
    add("FAIL" if m.get("north_arrow") and span >= 50 else "PASS", "north-arrow", f"north arrow {'on' if m.get('north_arrow') else 'off'} at {span} km")
    add("FAIL" if m.get("scale_bar") and (span >= 1000 or merc) else "PASS", "scale-bar", f"scale bar {'on' if m.get('scale_bar') else 'off'} at {span} km")
    bad_fx = [x for x in m.get("effects", []) if x in ("drop-shadow", "glow", "bevel", "gradient-fill", "glossy-pin", "lens-flare", "satellite")]
    add("FAIL" if bad_fx else "PASS", "effects", f"banned effects: {bad_fx or 'none'}")
    add("FAIL" if len(m.get("fonts", [])) > 2 and len({f.split()[0] for f in m.get('fonts', [])}) > 2 else "PASS", "fonts", f"{m.get('fonts')}")
    moving = [c["what"] for c in m.get("changes", []) if c.get("camera_moving")]
    short_hold = [c["what"] for c in m.get("changes", []) if c.get("hold_after_s", 0) < 1.0]
    add("FAIL" if moving or short_hold else "PASS", "one-change", f"changes during camera moves: {moving or 'none'}; holds < 1 s: {short_hold or 'none'}")
    fast = [r["name"] for r in m.get("routes", []) if r.get("tip_speed_fw_per_s", 0) > 0.6 and not r.get("camera_follows")]
    straight = [r["name"] for r in m.get("routes", []) if not (r.get("curved") and r.get("tapered"))]
    add("FAIL" if fast or straight else "PASS", "routes", f"too fast: {fast or 'none'}; not curved+tapered: {straight or 'none'}")
    print(f"map_lint {m.get('id')}"); fails = 0
    for lv, n, s in res: print(f"  {lv:4}  {n:12} {s}"); fails += lv == "FAIL"
    print("RESULT:", "FAIL" if fails else "PASS"); sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
