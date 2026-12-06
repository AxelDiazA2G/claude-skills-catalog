---
name: background-designer
description: >
  MANDATORY before drawing any background, environment, set, landscape, sky, water, interior or
  city in code (SVG, fframes, canvas, HTML, Three.js), and before showing any background or style
  frame to a user. It forces the work out of the careless/stock background trap: an empty gradient
  sky with ellipse clouds, triangle trees, flat water, a mid-frame horizon, every element at one
  mid value, no foreground framing, detail spread evenly or missing, no light direction, nothing
  that says *this* place and period, or a saturated cliché scene like stock vector landscapes. It
  runs hard gates in order:
  - brief and real-place research;
  - a stock check against image search;
  - period or show art direction;
  - value thumbnails (3–4 values) before colour;
  - a layout with staging area and framing;
  - a colour key from one light object;
  - a kit of designed nature, architecture and human-scale pieces;
  - a detail gradient toward the focal point;
  - a side-by-side review with real animation backgrounds.
  `bg_lint.py` must pass on rendered frames, and a self-audit must be printed. Use it whenever a
  scene, set, background, environment or world is designed or critiqued, or when someone says
  backgrounds look empty, flat, careless, generic, stock or "AI". Works under asset-creator, which
  must hand all environment design to this skill.
---

# Background designer: no careless or stock backgrounds

## Why this skill exists

On 2026-10-21 the user said of the Tacoma test: "the surrounds assets no care at all". Side by side
with real animation backgrounds (Hilda, Eyvind Earle's *Sleeping Beauty*, Kazuo Oga's *Totoro*) and
with an image search for "cartoon bridge landscape vector", our v9 frames showed the failure
(`references/why-bg-fails-example.png`):

- pastel mid-values everywhere, with **no dark family** (1.3% of pixels below L*35, against 21–72% in
  the references);
- **70–81% of the frame was empty gradient** (sky and water), against 1–10%;
- no foreground framing;
- clouds as ellipses and bluffs as noise;
- nothing that said 1940 Tacoma.

The stock results showed the opposite failure: saturated cliché scenes (stone bridge, autumn trees,
mountains) at equal detail, centred like stickers.

A background is **composition, value and place**, designed for the shot. It is not a sky gradient
plus props scattered by a physics camera.

**Rule of authority:** gates are not suggestions. No background goes into a shot, to the user, or to
the animators until it passes G0–G7 and `bg_lint.py`.

## Banned defaults

| # | Banned default | Replace with |
|---|---|---|
| E1 | Big empty gradient areas (sky, water, ground) > 35% of the frame | Designed shapes: cloud banks in perspective, water bands with reflections, ground patterns and texture, or a framing mass |
| E2 | Everything in mid-values, no dark family | A 3–4 value plan: a dark family (framing, near uprights), a mid family, a light family (sky and focal area) |
| E3 | Horizon through the middle of the frame or through the subject's eyes or neck | Horizon on a third, at camera height, clear of the subject's features |
| E4 | No foreground | A dark, low-detail framing silhouette (rocks, foliage, railing, beams) cropped by the frame edge |
| E5 | Ellipse or three-circle clouds | Lobed tops, **flat bases** on one receding plane, a lit top and a shaded base, smaller and flatter toward the horizon |
| E6 | Triangle or lollipop trees, noise-line hills | Tiered or clumped tree masses with sky holes, merged into walls; designed ridge lines with one dominant peak |
| E7 | Flat water rectangle | Bands thinning to the horizon, sliced reflections of verticals, glints only at the sun azimuth, foam only at disturbances |
| E8 | Same contrast and saturation at every depth | Exponential haze per plane; darks lift fastest; far planes converge on the sky colour |
| E9 | Detail spread evenly, or none at all | A detail gradient: densest within about 15% of frame width of the focal point, quiet at the edges |
| E10 | No light direction, or shadows disagreeing | One global light object (azimuth, elevation, key, fill, haze); every asset derives from it |
| E11 | Nothing at human scale; nothing period-specific | Curbs, railings, lamps, doors, vehicles and people at true size; period architecture, signage and objects from research |
| E12 | Saturated cliché palette (stock autumn-scene look) | A limited chord from the show's look spec and the place; saturation saved for the focal accent |
| E13 | Evenly spaced repeats (trees, posts, lamps, peaks) | Seeded variation in spacing, height and lean; no twins; check pans for strobing |
| E14 | A background as busy or contrasty as the character | The subject owns the extreme values. The background's value range stays under about 60% of the subject's; the staging area stays simple. |

## Gates

Work in `assets/backgrounds/<scene>/`. Templates are in `templates/`.

### G0: Brief and place research
**File:** `BRIEF.md`.

**What it covers:**
- the scene's job in the story;
- the shots that use it, with camera, aspect and the subject's position and size;
- time of day and weather;
- period and place.

**References.** Collect at least 8:
- **≥ 3 real photos or documents of the actual place and period** (archives, HAER, museums, period
  postcards);
- **≥ 3 real animation backgrounds** with a comparable mood or style;
- **≥ 2 period art pieces** for the style (posters, paintings).

Write "take:" lines for each, and record facts (dimensions, materials, vegetation, weather, light).

**Pass test:** at least 5 place-specific facts are written down, and every one is visible in the
plan.

### G1: The stock check
**File:** `STOCK-CHECK.md` plus `stock.png`.

**What to do:** image-search `cartoon <place> background` and `<place> vector illustration`. Write the
5 most common traits. Those are banned for this scene, on top of E1–E14.

### G2: Art direction from real backgrounds
**File:** `DIRECTION.md`.

**What to decide:**
- the source references, from `references/case-studies.md` and the show's look spec;
- the line policy per plane;
- the shading model (flat; flat plus one shadow; painterly);
- the texture family;
- how detail is drawn (pattern like Earle, masses like Hilda, or brush clusters like Oga);
- simplification parity with the characters.

**Pass test:** a stranger could name which references these rules came from.

### G3: Value thumbnails (before colour)
**File:** `values.png`: 3–6 thumbnails (160×90) per shot, in 3–4 greys only.

**What to show:**
- the dark family (framing and uprights);
- the light family (sky and focal area);
- the subject's staging area kept simple, in a value group different from the subject's.

**Pass tests:**
- At 160 px wide the focal area is found in about 1 s.
- The subject's group differs from the group behind it.
- There is a dark family.

### G4: Layout
**File:** `layout.png` per shot, line only.

**What it shows:**
- the horizon line at camera height, on a third;
- leading lines toward the subject;
- the staging area marked;
- the FG/MG/BG planes with their depths in world units;
- parallax factors (d₀/d);
- tangents checked (nothing grazing the frame edge or the subject's head; horizon clear of object
  edges).

**Pass test:** the tangent checklist is clean, and a camera move doesn't strobe repeated verticals.

### G5: Colour key
**File:** `colour-key.png` per shot, plus the light object in `LIGHT.json`.

**What to decide:**
- one light object;
- the sky ramp (3 stops);
- the haze colour;
- the shadow colour;
- at most 2 local hues per plane;
- the accent kept for the focal subject;
- the haze mix per plane (action 0–10%, mid 25–40%, far 55–70%, mountain 75–88%).

**Pass test:** greyscale matches the G3 value thumbnail.

### G6: Kit build
**File:** `kit.png` (every kit piece on every plane, in one sheet).

**What to build:** nature (clouds, trees, water, mountains, rocks), architecture, and human-scale props
from the recipes in `references/environment-research.md` §3, as kit pieces with these rules:
- colour tokens (no baked hexes);
- the light object as an input;
- seeded variation;
- world units;
- one stroke policy per plane.

Hero pieces and structures go through anatomy's craft rules (real construction, lines that resolve,
4× junction checks), in the shot's own camera.

**Pass test:** no E-item visible in the kit sheet, and no twins in any row.

### G7: Style frame and review
**Files:** `frame.png` (the full-quality shot with the subject in place), `REVIEW.png`, and
`SELF-AUDIT.md`.

**What to do:**
1. Run `scripts/bg_lint.py frame.png --focus <subject box> --ignore <caption box>`. It must PASS.
2. Run the motion-designer's `frame_tests.py` for edge contrast at the subject (≥ 3:1).
3. Build REVIEW.png: the frame beside 3 real animation backgrounds and the stock grid.
4. Fill SELF-AUDIT.md: every E-item and every G1 banned trait gets PASS or FAIL with evidence.

**Only then** is the frame shown or used.

## Lint

`bg_lint.py frame.png [--focus x,y,w,h] [--ignore x,y,w,h ...]`:

| Check | Fails or warns when |
|---|---|
| **Darks** | Under 5% of the frame below L*35 (FAIL) |
| **Groups** | Fewer than 3 value groups, or one group above 70% (FAIL) |
| **Empty** | Over 35% of 32-px blocks are empty gradient (FAIL) |
| **Horizon** | The strongest horizontal edge is at 45–55% of the height (WARN) |
| **Framing** | Under 8% of the frame edge is dark framing mass (WARN) |
| **Saturation** | Over 25% of pixels at HSV S > 0.70 (FAIL) |
| **Detail** | Edge density nearly uniform across a 4×4 grid, CV < 0.35 (FAIL) |
| **Focus** | Detail at the focus box under 1.5× the frame average (FAIL) |

**Calibration (2026-10-21):**
- Our v9 Tacoma frames FAIL on darks (0.6–1.3%) and empty (70–81%).
- Hilda, Earle and Oga backgrounds PASS (darks 21–72%, empty 1–10%).

Tighten the thresholds per show; never loosen them to pass a frame.

## Present to the user

Show these together, never a frame alone:
- the value thumbnails;
- the layout;
- the colour key;
- the style frame;
- REVIEW.png;
- the self-audit summary.

## When a user says "the backgrounds look empty, careless or stock"

Don't add props at random. Go back to G3 and G4: value plan, framing, staging. Most often a dark
family and foreground framing are missing (E2, E4), and the sky and water are empty gradients (E1).

## Related skills

- `motion-designer` (look spec, shot list, style frames)
- `asset-creator` (builds kit pieces, rig parts)
- `anatomy` (craft rules for structures and props, in the shot's camera)
- `set-design` (real-world and Unreal sets)
- `lighting-design`
- `cinematic-camera` and `camera-operation` (lenses, moves)
- `fx-animator` (weather, smoke, water FX)
- `map-designer` (maps are not backgrounds)

References: `references/case-studies.md`, `references/environment-research.md`.
