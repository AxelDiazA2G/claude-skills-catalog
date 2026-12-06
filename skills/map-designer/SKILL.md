---
name: map-designer
description: >
  MANDATORY before drawing any map, route, border, campaign or locator in a video made in code
  (SVG/fframes/canvas/HTML, drawn from offline vector geodata, no live tiles). It forces maps out of
  the stock-map trap: web-blue water on Web Mercator, every country a random saturated colour, a
  Mercator world, drop shadows and glossy pins, 40 tiny labels, modern borders on a historical
  story, satellite texture, sandpaper coastlines, floating countries, and straight cartoon arrows.
  It enforces:
  - a muted base with one accent;
  - land and water separated by value;
  - the projection chosen by extent;
  - generalisation by scale;
  - Imhof labelling;
  - borders and names as of the narrated date;
  - one change at a time, never during camera motion;
  - read-time holds;
  - licence-clean data.
  `MAP.json` plus `map_lint.py` must pass. Use it for history, politics, travel, war and
  geography beats, or when someone says the maps look generic, cluttered, wrong for the period, or
  like Google Maps.
---

# Map designer: period-correct, readable, muted maps

The research with sources (Vox Atlas, Kings and Generals, Imhof, Natural Earth, projection
science, change-blindness studies, licences) is in `references/map-research.md`. Read §0, §2
and §5 before designing.

**Rule of authority:** no map enters a shot without a passing `MAP.json` and `map_lint.py`, and a
rendered hold frame checked for label contrast.

## Banned defaults
| # | Banned | Replace with |
|---|---|---|
| M1 | Web-blue water, Web Mercator base, app-screenshot look | Custom low-chroma water; projection by extent: Equal Earth for the world, an equal-area or conformal conic for wide mid-latitude regions, Lambert azimuthal equal-area for compact ones |
| M2 | A rainbow of country colours | One neutral fill for non-subject land (OKLCH chroma ≤ 0.05); the accent on the subject only; ≤ 4 categorical colours |
| M3 | Drop shadows, bevels, glossy pins, lens flares, gradient fills | Flat fills, crisp strokes; lift the subject with value and saturation |
| M4 | Tiny, overlapping, centred labels; dozens at once | Imhof: water italic, areas in tracked caps, points top-right; ≤ 7 labels, ≤ 3 per second, 1 accent label; halos; ≥ 28 px font |
| M5 | Modern borders and names in a historical story | `as_of` date; borders and names valid for it; uncertain borders dashed or fuzzy; period names |
| M6 | Satellite imagery or busy relief under labels | A light generalised hillshade (darkest ≥ 35% grey) or flat fills |
| M7 | 10m coastlines on a world shot (shimmer) | Natural Earth 110m, 50m or 10m by zoom, plus Visvalingam simplification; median segment ≥ 1.5 px |
| M8 | A floating country with its neighbours deleted | Neighbours kept and muted; a locator inset for unfamiliar places |
| M9 | Straight, uniform cartoon arrows | Curved, tapered routes in the faction colour, head about 2.5× the shaft width, drawn on the narration word, tip ≤ 0.6 frame-widths per second |
| M10 | Changes during camera moves; several things changing at once | One change per beat, never while the camera moves; hold ≥ 1 s after each change |
| M11 | A north arrow or scale bar by default | Only when meaningful (bearing ≠ 0 or span < 50 km; scale bar for spans < 1,000 km, never on Mercator) |
| M12 | Unlicensed data (CShapes non-commercial, GeaCron proprietary) | Natural Earth (public domain), SRTM (public domain), Newberry (reuse allowed), OSM with a visible credit; check each licence |

## Gates
1. **G0: Beat.** What the map must say in one sentence; the narration line; the `as_of` date; the
   region and extent.
2. **G1: Data.**
   - Pick the sources and record their licences.
   - Pick the generalisation level by zoom.
   - Write anchor tests for historical polygons (points that must fall inside or outside).
3. **G2: Projection and frame.**
   - Choose the projection by extent and the camera path (pushes and flyovers).
   - Add a locator inset if the region is unfamiliar.
4. **G3: Style.**
   - Set the base and accent from the show's look spec.
   - Land and water ΔL* ≥ 8.
   - Pick ≤ 2 type families, with water labels in italic.
   - Match the period (a 1930s–40s newsreel or atlas look for those eras; parchment clichés are
     banned, see graphics-package-designer).
5. **G4: Choreography.**
   - Plan one change per beat, synced to narration keywords.
   - Holds follow the read time: max(1.2 s, 0.3 s × words + 0.5 s).
   - The camera never moves while a fill or border changes.
6. **G5: Spec and lint.** Fill `MAP.json`, then run `scripts/map_lint.py MAP.json`. It must PASS.
7. **G6: Frame review.**
   - Render the hold frames and check label contrast ≥ 4.5:1 (3:1 for ≥ 30 px caps) with the
     motion-designer's `frame_tests.py`.
   - Squint test at 160 px.
   - Self-audit M1–M12.

## Related skills
- `motion-designer` (shot list, look spec, navigation)
- `graphics-package-designer` (label role, type system)
- `infographic-designer` (charts on maps)
- `background-designer` (when the map is a physical prop in a scene: a table map, a wall chart)
- `fx-animator` (smoke and armies over terrain)
