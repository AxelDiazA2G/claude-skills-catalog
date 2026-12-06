---
name: set-design
description: Design and build sets the way real production designers and broadcast scenic firms do, with numbers. Covers TV news studios (seated 74–76 cm and standing 105–110 cm anchor desks, desk depth and curvature, LED video walls with pixel pitch vs talent/camera distance and moiré, foreground/midground/background depth layering, risers, floors, multi-camera sightlines, branded elements), talk-show sets, film production design (palette, texture, aging/breakdown, scale, practicals built into sets, lived-in set-dressing layers, wild walls and ceilings, in the manner of Rick Carter, Dante Ferretti, Sarah Greenwood, Patrice Vermette, Adam Stockhausen, Jack Fisk), documentary interview location selection and dressing, and virtual production (LED volumes, set extension, matching a real foreground to a virtual background). Maps everything to Unreal Engine 5 (primitives and modular kits, the local CC0 Poly Haven/ambientCG library, emissive in nits, reflective floors, Lumen) and to 2.5D/code renderers (layered planes at real depths). Use whenever someone asks for a set, studio, newsroom, anchor desk, virtual set, LED wall background, interview backdrop, "make the background look real/expensive", room dressing, environment for a scene, or when an Unreal/3D/AI scene looks empty, flat, fake or like a showroom.
---

# Set design

A set is not a background. It is a **space built for a lens, a light and a performer**: it has depth bands the camera can see through, surfaces that take light the way the cinematographer needs, things the talent can touch, and a history (who uses this room, what has happened in it). A set that is only "a nice picture behind someone" will read as fake on camera, even if every asset is photoreal.

Run this procedure in order. Numbers are in metres/centimetres; inches are in brackets where the US trade uses them.

## 0. Inputs (ask or decide before drawing anything)

| Question | Why it changes the design |
|---|---|
| Genre: news, talk, drama, doc interview, virtual production, explainer | Desk/no desk, palette, how "lived-in" vs "clean" |
| Shots: list of framings and camera count (see `multicam-directing`, `cinematic-director`) | Every wall exists only where a lens can see it |
| Sensor + lenses + stop (see `camera-operation`, `cinematic-camera`) | Decides whether backgrounds go soft by optics or must be designed sharp |
| Lighting approach (see `lighting-design`) | Grid height, practical placement, floor/desk finish |
| Brand or story palette (see `design-direction`, `color`) | 3–5 hue palette, accent budget |
| Output: physical build, Unreal, 2.5D/code render, AI generation | Which mapping section to follow (§8, §9) |

Write a one-paragraph **design concept** first: a metaphor and a palette (Vermette: brutalism as "a show of power"; Stockhausen: pastel resort photochroms; Fisk: "like I'm making a documentary"). Every later choice must serve it. Use `design-direction` to write it.

## 1. Plan from the shot list, not the room

1. Draw the floor plan top-down with every camera position, lens and its horizontal field of view cone. FOV = 2·atan(sensor width / 2f) (formula and table in `cinematic-camera`).
2. Shade only what the cones see. Anything unseen is not built (or is a wild wall that can be pulled).
3. For each shot, list what sits in the **four depth bands**:

| Band | Distance from talent | Job | Typical content |
|---|---|---|---|
| Foreground (FG) | 0.3–1.5 m toward camera | Frames, gives parallax on moves | Desk edge, shoulder of a chair, plant, glass, a practical |
| Talent plane (MG) | 0 | The performer | Desk, chair, mark |
| Near background (BG1) | 1.5–4 m behind | Context, separation, brand | Video wall, set wall with texture, shelving, window |
| Deep background (BG2) | 5–20 m+ behind | Scale and "the world continues" | Newsroom, corridor, city translight/LED skyline, another room |

A shot with only MG + BG1 looks like a webcam. Aim for at least three bands in every hero frame, and at least one FG element for any camera that moves.

## 2. Talent-to-background distance (the core number)

The background must be **far enough to separate (light and focus) and close enough to stay readable**.

| Situation | Talent → background | Source / basis |
|---|---|---|
| Documentary interview, minimum | 1.8 m (6 ft); camera ~1.8 m from subject | Robert C. Morton interview guide |
| Documentary interview, preferred | ≥ 3 m (10 ft) | International Documentary Association guide |
| News anchor → set wall / video wall | 1.5–3 m (typical); more if wall is coarse pitch | Practice; see LED rule below |
| Talk-show host desk → skyline backing | 3–6 m | Practice (backing must defocus, desk light must not hit it) |
| LED volume, talent → wall | ≥ 1 m per 1 mm pixel pitch (2.6 mm wall → ≥ 2.6 m); 2–3 m/mm for safe close-ups | DP rule of thumb (Oseman/RedShark); stricter vendor "×3" rules exist |

**How soft will it be?** Background blur disc on the sensor:

`b = f² / (N·(s − f)) × |d − s| / d`  (f focal length, N f-stop, s focus distance, d background distance, all in mm, measured from the camera)

Blur as a fraction of frame = b / sensor width. Worked examples at 1920 px width:

| Camera | Lens / stop | Talent at | BG +1 m | +2 m | +3 m | +5 m | ∞ |
|---|---|---|---|---|---|---|---|
| Full frame 36 mm | 50 mm f/2.8 | 2.5 m | 5.6 px | 8.6 px | 10.6 px | 13 px | 19 px |
| 2/3" broadcast 9.6 mm | 35 mm f/4 | 3.5 m | — | 6.4 px | — | 9.4 px (+4) | 12 px (+8) |

Lessons: (a) blur grows fast over the first 2–3 m, then flattens, so **depth beyond ~5 m buys little extra blur but a lot of scale**; (b) studio broadcast cameras (2/3", f/4–5.6, long zooms) give similar blur for the same framing, which is modest, so **news sets must be designed to look good nearly sharp**: clean shapes, controlled contrast, no fine patterns.

**LED moiré check:** imaged pixel pitch on sensor ≈ p·f/(d_wall − f). If blur disc b on the wall is < 2× that, expect moiré. Fix by moving talent forward, opening up, focusing off the wall plane, or avoiding steep angles to the wall (Epic ICVFX docs).

## 3. Desk, seating and riser numbers

| Item | Value | Notes |
|---|---|---|
| Seated desk worktop | 74–76 cm (29–30") | Standard table height; anchors on normal chairs |
| Standing desk worktop | 105–110 cm (41–43") | Bar height; anchors stand or perch on ~76 cm (30") stools (Fox Austin/FX Design Group, E! News/Jet Sets are standing-height desks) |
| Stool seat → underside of top | 25–30 cm (10–12") | Leg clearance |
| Desk depth (talent side to front fascia) | 60–90 cm | 60 cm minimum for scripts/laptop; >90 cm pushes cameras back and hides hands |
| Width per anchor | 90–120 cm | 2-anchor straight desk ≈ 2.4–3 m; add 60–90 cm per extra guest |
| Front fascia height (seated) | to ~70–75 cm, hides knees | Keep a 5–10 cm kick/shadow gap at floor so it "floats" |
| Curved desk | Radius centred on the 2-shot camera, 3–6 m | Each anchor's body faces the centre lens without twisting |
| Riser / platform | 15, 30, 45, 60 cm (6/12/18/24") | Standard 1.2 × 2.4 m (4×8 ft) decks; 15–30 cm lifts seated eye-line to pedestal lens height and separates the set from the studio floor |
| Seated eye height (on floor) | ~1.15–1.25 m | Pedestal lens at or slightly above eye |
| Standing eye height | ~1.5–1.7 m | |
| Desk-to-desk / walkway | ≥ 1.2 m | Talent walks, pedestal passes |
| Camera-to-anchor (studio pedestal + prompter) | 2.5–4 m | Prompter readability; also gives the lens room for MCU on 2/3" zooms |

Scale warning (NewscastStudio on KPRC): a desk too small for its video wall makes the anchor look like they sit at "the kid's table". Size the desk to the wall, or the wall to the desk.

## 4. Video walls and LED

| Parameter | Typical | Rule |
|---|---|---|
| Pixel pitch, news studio | P1.2–P2.6 | Finer pitch when talent stands close or shoots are tight |
| Pixel pitch, VP volume | P1.5–P2.8 (2.6–2.8 mm common in early volumes) | ≥ 1 m distance per mm pitch, more for focus near wall |
| Refresh | ≥ 3,840 Hz; 7,680 Hz for high-frame-rate/shutter work | Avoid scan lines on camera |
| Rated brightness | 600–1,500 nits | Studio walls ship far brighter than camera needs |
| On-camera brightness | ~100–300 nits (≈10–30% of rating) | Match face luminance: face at 1,000 lux × 0.35 reflectance / π ≈ 110 nits; run wall 0 to +1 stop over face |
| Colour temp | Match key (often 5,600 K or 3,200 K) | Tagesschau case: a wall at 3,200 K lost most of its brightness |
| Content | Low-contrast, slow motion, ≤ 2 brand moves per minute | Never > 3 flashes/s over > 25% of the screen (Ofcom/ITU PSE limits) |
| Bezels | Zero-bezel LED or keep LCD mullions out of the anchor's head zone | |

Content layout: keep the 15–20% of the wall behind the anchor's head a calm area (no text). Lay out graphics per camera so the "OTS box" lands beside the head in the one-shot (CNN 17N changed shooting direction because the wall graphics cropped badly).

## 5. Surfaces, materials and floors

| Surface | Choose | Avoid | Why |
|---|---|---|---|
| Desk top | Satin/matte, mid value (20–50% reflectance) | Gloss black, mirror, pure white | Gloss reflects prompter hoods and grid; white bounces hot onto chins |
| Set walls | Matte/eggshell textured (wood slat, fabric, stone, perforated metal) at 15–60% reflectance | Pure white (>80%) or pure black (<4%) | Camera exposure range; texture gives light something to rake |
| Floor (news) | Satin dark floor or carpet; gloss only by design | Busy patterns, fine grid tiles | Gloss doubles the video wall (dramatic) but also shows every grid light and cable |
| Glass / acrylic | Angled 5–10° off the lens axis; frosted or etched for depth | Flat-on clear glass | Reflections of cameras and lights |
| Metal | Brushed, not polished | Chrome | Specular hot spots and visible crew |
| Patterns | Large scale, low contrast | Stripes/herringbone/grids finer than ~1% of frame | Moiré on camera sensors (also a wardrobe rule) |

Palette discipline: 1 dominant neutral (60–70% of the frame area), 1 secondary (20–30%), 1 accent (≤10%) used on brand and practicals. News: cool neutrals + one brand accent; drama: a story palette per set (colour script); doc: whatever is there, minus clutter. Build ramps in OKLCH with `color`.

## 6. Practicals and light-ready architecture

- Practicals are **lights the audience sees**: lamps, sconces, LED strips, screens, windows. Each one must *motivate* a real lighting unit (coordinate with `lighting-design`).
- Brightness: lampshades and diffused fixtures 1–2 stops over the face; bare bulbs and LED strips may clip slightly but should not bloom over talent. Put practicals on dimmers (or set emissive values; §8).
- Place a practical in the back third of the frame, on the key-light side, so it reads as the source (PremiumBeat interview advice).
- Build for lights: ceiling pieces and teasers removable; lighting grid typically 4–6 m in small news studios, ~10.7 m floor-to-grid in a large TV studio (BBC TC3 drawing; TC1 is 45 ft overall). Keep set tops at least 0.6–1 m below grid bars for backlight angles of 35–45°.
- Wild walls (flats that pull out) wherever a camera needs to shoot from "inside" a wall. Film flats commonly 3–5 m tall; TV flats 2.4–3.6 m with a header or ceiling piece only where a low angle sees above.

## 7. Dressing in layers (all genres)

Dress from the architecture inward. Each layer must have a reason tied to character or brand.

| Layer | Contents | Test |
|---|---|---|
| 1 Architecture | Walls, openings, floor, ceiling, scale | Does the room's shape alone tell where we are? |
| 2 Surface | Paint, wallpaper, panelling, tile, finish | Does it take light and hold the palette? |
| 3 Furniture | Desk, seating, storage | Does the blocking work around it? |
| 4 Dressing | Books, frames, soft goods, plants, objects | Is it relevant, not generic (no "bookshelf + plant + desk lamp" cliché unless it is the point)? |
| 5 Personal / hero props | Things the character uses | Could a stranger guess who lives/works here? |
| 6 Breakdown | Wear at touch points: door edges, switches, desk front, floor paths; dust in corners, sun fade | Does age follow use, not random grime? |

Rules: dress to the lens (densest where the camera looks, sparse at frame edge), keep detail out of the head zone, odd-number groupings, vary heights, and leave negative space. In doc and news, **subtract first** (remove 30–50% of what is there), then add 1–3 meaningful pieces. Remove clocks, live monitors and anything that changes with time (continuity).

## 8. Unreal Engine 5 mapping (summary; full guide in `references/unreal-set-building.md`)

1. Units: UE = centimetres. Block out with Modeling Mode cubes on a 10 cm grid using the numbers above (desk 75 or 107 cm, riser 30 cm, wall 2 m behind talent).
2. Assets: `/Volumes/OWCEnvoyUltra/A2GStudio/assets` (CC0). Query `MANIFEST.json` by tag. Poly Haven `models/<id>/<id>_2k.gltf` (furniture, practicals: `Lantern_01`, `Chandelier_01/03`, `street_lamp_01`, `Television_01`, plants), `textures/<id>/` (diff, nor_gl, rough, arm, disp), `hdri/<id>/` (`studio_small_08/09`, `neon_photostudio`, `rooftop_night` for windows), ambientCG `materials-ambientcg/<id>/` (Color, NormalDX, Roughness, Metalness).
3. Normals: Poly Haven `nor_gl` is OpenGL, so tick **Flip Green Channel**; ambientCG ships `NormalDX`, so use that. ARM, roughness and metalness textures: **sRGB off**.
4. LED walls and practicals: Unlit or Default Lit emissive. With physical light units, emissive luminance is in cd/m² (nits). Set wall emissive ≈ face luminance (100–300) under manual exposure; see reference for the EV100 math.
5. Lumen: small, very bright emissives cause noise. Let emissives glow, and light with real Rect/Spot lights; disable indirect contribution on tiny emissive meshes.
6. Reflective floor: roughness 0.08–0.2 + a subtle roughness map; Lumen reflections need hit lighting or hardware RT for clean mirror floors.
7. Parallax: place FG dressing 0.5–1.5 m in front of talent and BG2 elements 5–20 m back; check with a 2 m dolly in Sequencer (`ue-materials-rendering` for shading, `cinematic-camera` for the move).

## 9. 2.5D / code renderer mapping

Treat every layer as a card at a real depth Z (metres) and project it through the pinhole camera from `cinematic-camera`. Card width to fill frame at depth Z: `W = 2·Z·tan(FOV/2) × (1 + overscan)` with 10–20% overscan for moves. Default depths for a news/talk frame with talent at Z = 3 m: FG 1.8–2.4 m, talent 3 m, BG1 4.5–6 m, BG2 10–30 m, sky ∞. Blur each card by the §2 formula, not by eye. Never put brand text on a card that moves faster than the talent card.

## 10. QC checklist (run on a real render or camera test)

- [ ] Concept paragraph exists; palette is 3–5 hues with one accent ≤10% of area.
- [ ] Every hero frame shows ≥ 3 depth bands; moving cameras have a FG element.
- [ ] Talent ≥ 1.8 m from the nearest background (doc), 1.5–3 m (news), ≥ pitch-in-metres from any LED.
- [ ] Desk height matches stance (74–76 seated / 105–110 standing); desk depth 60–90 cm; desk scaled to wall.
- [ ] Eye-line matches lens height; riser used if needed.
- [ ] No fine patterns, no pure white or black large surfaces, no flat-on glass.
- [ ] LED wall at 0 to +1 stop over face; no moiré at tightest shot; content ≤ 3 flashes/s.
- [ ] Head zone behind talent is calm (no text, no hot practical, no lines through the head).
- [ ] Every practical motivates a real light; none blooms over talent.
- [ ] Dressing passes the 6-layer table; breakdown follows use; nothing time-dependent in frame.
- [ ] Each camera's reverse/cross-shot background is different and intentional (multi-cam).
- [ ] UE: normals flipped correctly, no Lumen emissive noise, floor reflections stable in motion.
- [ ] Finish with `critique` on a rendered frame.

## References

- `references/news-studio.md`: news and talk-show sets, text floor plans, camera plots, wall and desk specs.
- `references/film-production-design.md`: how named production designers work; palette, texture, aging, scale, practicals, VP sets.
- `references/documentary-locations.md`: scouting checklist, subtract/add dressing, interview depth recipes.
- `references/unreal-set-building.md`: UE5 step-by-step, local asset paths, nits ↔ emissive, Lumen, floors, LED volume.
- `references/sources.md`: citations.

Related skills: `lighting-design`, `camera-operation`, `multicam-directing`, `cinematic-camera`, `cinematic-director`, `ue-materials-rendering`, `design-direction`, `color`, `critique`.
