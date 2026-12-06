#!/usr/bin/env python3
"""fx_lint: check an effect's FX.json against fx-animator rules (research §6). Exit 1 on FAIL."""
import json, sys

LIFE = {"muzzle flash": (2, 3), "impact flash": (1, 2), "spark": (4, 12), "impact dust": (12, 48), "gunsmoke": (18, 40),
        "explosion smoke": (24, 90), "rain splash": (3, 5), "ink splat": (2, 4), "smoke": (18, 90), "fire": (6, 400), "debris": (6, 48)}

def angdiff(a, b): d = abs(a - b) % 360; return min(d, 360 - d)

def main():
    fx = json.load(open(sys.argv[1])); res = []
    def add(lv, n, s): res.append((lv, n, s))
    comps = fx.get("components", [])
    peaks = sorted(c.get("peak_f", 0) for c in comps)
    clash = any(b - a < 2 for a, b in zip(peaks, peaks[1:]))
    add("FAIL" if clash else "PASS", "peak-stagger", f"component peaks {peaks} (min gap 2 frames)")
    add("FAIL" if not 2 <= len(fx.get("palette_tones", [])) <= 4 else "PASS", "tones", f"{len(fx.get('palette_tones', []))} flat tones (2–3; 4 only for fire/explosion cores)")
    r = fx.get("fx_stroke_px", 0) / max(1e-6, fx.get("character_stroke_px", 1))
    add("FAIL" if not 0.75 <= r <= 1.25 or len(fx.get("palette_tones", [])) > fx.get("character_tones", 3) + 1 else "PASS", "parity", f"stroke ratio {r:.2f} (0.75–1.25); tones vs character")
    add("FAIL" if fx.get("step", 1) == 1 and fx.get("drawn_show", True) else "PASS", "step", f"animated on {fx.get('step')}s")
    for c in comps:
        t = c["type"]; lo, hi = LIFE.get(t, (1, 10**6))
        if not (lo * 0.5 <= c.get("life_f", 0) <= hi * 2): add("FAIL", "lifetime", f"{t} lives {c.get('life_f')} f (expected {lo}–{hi})")
        if "size_cv" in c and c["size_cv"] < 0.35: add("FAIL", "spray", f"{t} size CV {c['size_cv']} (>= 0.35)")
        if "lobe_spacing_cv" in c and c["lobe_spacing_cv"] < 0.25: add("FAIL", "popcorn", f"{t} lobe spacing CV {c['lobe_spacing_cv']} (>= 0.25)")
        if c.get("identical_alive_max", 0) > 2: add("FAIL", "copy-paste", f"{t}: {c['identical_alive_max']} identical instances alive")
        d = c.get("dissipate")
        if d is not None and d == ["opacity"]: add("FAIL", "fade", f"{t} dissipates by opacity only")
        if "opacity_first_half_min" in c and c["opacity_first_half_min"] < 0.8: add("FAIL", "fade", f"{t} opacity drops early")
        if "shadow_offset_deg" in c and angdiff(c["shadow_offset_deg"], fx.get("light_dir_deg", 0) + 180) > 45:
            add("FAIL", "light", f"{t} shadow tone not opposite the key light")
        if "drift_dir_deg" in c and angdiff(c["drift_dir_deg"], fx.get("wind_dir_deg", 0)) > 20:
            add("FAIL", "wind", f"{t} drifts {c['drift_dir_deg']}° vs wind {fx.get('wind_dir_deg')}°")
        if c.get("mirror_iou", 0) >= 0.85: add("FAIL", "twinning", f"{t} symmetric (mirror IoU {c['mirror_iou']})")
        if c.get("glow_area_frac", 0) > 0.15: add("FAIL", "glow", f"{t} glow covers {c['glow_area_frac']*100:.0f}% (max 15%)")
        if c.get("flash_event") and c.get("scene_dL", 0) < 5: add("FAIL", "light-event", f"{t} doesn't light the scene (ΔL* {c.get('scene_dL')})")
    add("FAIL" if fx.get("flashes_per_second_max", 0) > 3 else "PASS", "photosensitive", f"{fx.get('flashes_per_second_max')} flashes per second (max 3)")
    add("FAIL" if not fx.get("deterministic_checked") else "PASS", "determinism", "frame N re-render identical" if fx.get("deterministic_checked") else "not checked")
    if not fx.get("loop"): add("FAIL" if not fx.get("ends_at_zero_area") else "PASS", "tail", "one-shot ends at zero area" if fx.get("ends_at_zero_area") else "pieces pop off")
    print(f"fx_lint {fx.get('id')}"); fails = 0
    for lv, n, s in res: print(f"  {lv:4}  {n:14} {s}"); fails += lv == "FAIL"
    print("RESULT:", "FAIL" if fails else "PASS"); sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
