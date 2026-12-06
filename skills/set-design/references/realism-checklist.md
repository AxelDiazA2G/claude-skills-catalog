# De-CG checklist for sets (Unreal / real-time / offline)

Use this when a set "looks like Unreal": clean, slabby, floating, empty. It extends `set-design` (§7 dressing layers) and `references/unreal-set-building.md` (§3 materials, §4 nits). Go through it in order and fix each FAIL before moving to the next section. Numbers are starting points taken from real fabrication and real camera exposure.

Worked example: `A2G-Growth/studio/sets/the-signal-newsroom/` (DESIGN.md + build.json).

## 1. Proportion and scale (check first; materials cannot rescue bad scale)

| Check | Pass |
|---|---|
| A 180 cm mannequin stands on the mark | Eye at 160–170 cm standing (on riser) or 115–125 cm seated |
| Desk height | Seated 74–76 cm, standing 105–110 cm, top depth 55–75 cm |
| Desk width per person | 75–100 cm standing, 90–120 cm seated |
| Back wall / desk width | 1.8–3:1. Above 3:1 gives the "kid's table" effect. |
| Talent to LED wall | ≥ 150 cm (P1.2–1.9), ≥ 300 cm for P2.5+; 250–350 cm typical |
| Riser height | 15 cm (standing) or 30 cm (seated). Never 0 on a hero desk. |
| Ceiling or header in the frame top | A header, soffit, or visible grid within 1.5–4.5 m of the floor in wides. Never black void. |
| At least 5 known-size objects in each wide | See §7 |
| Modules on a real grid | 10 cm snap. Real modules: 50 cm LED cabinets, 60 cm ceiling tiles, 120 × 240 cm panels, 100–120 cm glass bays |
| Every glTF bounds-checked after import | Compare against the real size. Example: Poly Haven `steel_frame_shelves_01` is authored 10× too big. |

## 2. Edges: bevels and shadow lines

| Element | Bevel radius | Notes |
|---|---|---|
| Desk / counter top, solid wood or solid surface | 1.5–2.0 cm bullnose (≈ 40–50% of thickness) | Long edges only. Butt joints between segments stay sharp. |
| Laminate/MDF casework edges | 0.2–0.5 cm | |
| Metal trim, extrusions, caps | 0.1–0.5 cm (extrusions), 0.5–1.0 cm (cast/folded caps) | |
| Wood slats | 0.1–0.3 cm | |
| Riser lip / terrazzo | 0.2–0.4 cm | |
| Screens / TV housings | 0.3–0.6 cm | |
| Glass edges | 0.05–0.1 cm (polished arris) | |
| Walls, flats | 0.2–0.5 cm on exposed edges | |

- Bevel segments: 2–4 for radii under 1 cm, 4–6 for bullnoses. Use weighted normals so flat faces stay flat.
- **Shadow lines sell joinery.** Use a top overhang of 3–6 cm, a reveal of 0.5–1.5 cm wide × 1–2 cm deep, a kick recess of 8–15 cm, and a riser lip of 2–4 cm. Panel joints get a 3–10 mm reveal or a cover strip, never invisible.
- Flats and walls are ≥ 10 cm thick (and also ≥ 10 cm for Lumen). Every free edge shows its thickness.

## 3. Roughness by material (final values after remap + breakup)

| Material | Base albedo (linear) | Roughness range | Metallic | Breakup amplitude |
|---|---|---|---|---|
| Polished/sealed concrete or epoxy floor | 0.04–0.15 | 0.18–0.45 | 0 | ±0.06–0.1 (smudges, scuffs, wheel tracks) |
| "Glossy black" studio floor | 0.02–0.04 | 0.08–0.20 | 0 | ±0.05 (never 0.0–0.05 flat) |
| Terrazzo, honed | 0.1–0.5 | 0.3–0.5 | 0 | ±0.05 |
| Satin lacquered wood | texture, mean 0.15–0.45 | 0.35–0.55 | 0 | grain-driven ±0.08 |
| Raw/oiled wood slats | texture | 0.5–0.7 | 0 | per-slat random ±0.05 |
| Brushed aluminium (clear anodized) | 0.6–0.8 (F0) | 0.25–0.40 | 1 | anisotropy 0.4–0.7, edge wear +0.05–0.1 |
| Dark anodized aluminium | 0.08–0.15 | 0.30–0.46 | 1 | ±0.05 |
| Powder-coat / painted steel | 0.03–0.6 | 0.40–0.60 | 0 (paint) | ±0.1 |
| Galvanised pipe | 0.5–0.6 | 0.35–0.60 | 1 | spangle/patchy ±0.1 |
| Matte wall paint | 0.3–0.7 (never > 0.85) | 0.80–0.92 | 0 | ±0.03 + plaster normal |
| Fabric / acoustic panels | 0.04–0.5 | 0.85–1.0 | 0 | weave normal, fuzz via sheen if available |
| Carpet tile | 0.05–0.3 | 0.9–1.0 | 0 | tile-to-tile tint ±3% |
| Plastics (housings) | 0.03–0.8 | 0.35–0.55 | 0 | ±0.05, fine bump |
| Glossy plastic / ceramic | any | 0.15–0.30 | 0 | ±0.03 |
| Clear glass | n/a (opacity 0.08–0.15, IOR 1.5) | 0.02–0.05 | 0 | smudges 0.03–0.08, heavier 80–140 cm above floor |
| Frosted glass/acrylic | 0.8–0.9 | 0.4–0.6 | 0 | n/a |
| Black glass / screen off | 0.01 | 0.05–0.10 | 0 | fingerprints near edges |
| Paper | 0.7–0.8 | 0.85–0.95 | 0 | n/a |
| Rubber | 0.02–0.05 | 0.7–0.9 | 0 | dust lighter near floor |

Hard rules:

- No surface has roughness 0.0 or 1.0.
- No albedo is below 0.02 or above 0.9.
- No metal is coloured dark through albedo alone; use roughness and tint instead.
- Metallic is exactly 0 or 1, except for painted metal and dust.

## 4. Texel density and tiling

| Zone | Target | 2k texture covers |
|---|---|---|
| Hero (≤ 1.5 m from lens: desk top, fascia, FG props) | 10–20 px/cm (1,024–2,048 px/m) | 100–200 cm |
| Set (1.5–5 m) | 5–10 px/cm | 200–400 cm |
| Deep BG (> 5 m, behind glass) | 2.5–5 px/cm | 400–800 cm |

- Set tiling from the texture's **real-world size**: tiling = surface size ÷ texture size. Poly Haven gives this in `https://api.polyhaven.com/info/<id>` → `dimensions` (mm). Examples: oak_veneer_01 is 183 cm, concrete_floor_worn_001 is 300 cm, white_plaster_02 is 100 cm. For ambientCG, check the size on the asset page (assume 100 cm if it is not listed).
- Kill visible repeats on any surface larger than 3 × the tile:
  - Pick one: world-aligned UVs with a rotated second sample, macro variation (a low-frequency noise at 5–10 m multiplying albedo ±5% and roughness ±0.05), or per-instance UV offset.
  - Wood grain runs along the long dimension of each part. Rotate the UVs per part.
- Normal maps: Poly Haven `nor_gl` needs green flipped in UE; ambientCG should use `NormalDX`. A wrong green channel makes bevels look inverted under a key light.

## 5. Wear, dirt and use (apply with masks, not hand-painted everywhere)

| Layer | Where | Amount |
|---|---|---|
| Edge wear (metal brighter/rougher, paint chipped to primer) | Convex edges within reach (0–200 cm) and at touch points | Mask from curvature/AO. 1–3 mm wide on trims, 5–10 mm on high-traffic corners. Roughness +0.05–0.1. |
| Grime / dust gradient | 0–20 cm above any floor, in corners and crevices | Albedo ×0.9 and slightly warm, roughness +0.1, using AO and world-Z masks |
| Floor traffic | Camera aisles, pedestal routes, step-up points | Decal scuffs, rubber marks (dark, rough), wheel arcs; 10–25% opacity |
| Smudges / fingerprints | Glass 80–140 cm, screen bezels, desk front edge, door push plates | Roughness only, +0.03–0.08 |
| Tape | Spike marks (1.9 cm), gaffer over cables (5 cm), scuffed and lifting ends | 3–8 per wide shot |
| Fade / sun | Fabric and wood near windows | Saturation −5–10% |

A news set is maintained, so it gets **light** wear: edge wear ≤ 15% of edges, no rust and no chips on hero pieces. Wear is what makes it read as real, so do not skip it. Drama sets scale up from there.

## 6. Light and luminance sanity (expose like a camera)

- Lock manual exposure. Put the face at 90–120 nits (≈ 0.3 pre-tonemap at EV100 8–8.5). Auto-exposure is how CG gives itself away.
- Emissive values are in real nits:

| Source | Nits |
|---|---|
| LED wall content on air | 100–300 (peak); 40–80 average |
| Office monitors | 45–200 |
| TVs | 120–300 |
| Backlit acrylic | 100–200 |
| LED troffers | 1,000–4,000 (they clip, which is correct) |
| LED tape behind a diffuser | 200–2,000 |
| EXIT signs | 50–150 |
| Fixture lens seen by camera | 2,000+ |

- Light intensities come from lux targets: I(cd) = E(lux) × d(m)². Talent 500–860 lux, ratio 1.5–2:1, BG −0.5 to −1.5 stops.
- Small bright emissives get "affect indirect" off, and a real light does the lighting.
- Background separation needs both value and colour temperature. Example: studio 5,600 K against newsroom 4,000 K at −1.5 stops.
- Studio haze: exponential fog 0.002–0.006 so beams and grid read faintly. A clean vacuum looks CG.
- Floor reflections: polished floors reflect the wall as a soft smear, with a roughness floor of about 0.18. Mirror reflections of the wall are a tell.

## 7. Scale cues (put at least 5 in every wide and 2 in every single)

Use objects with fixed real sizes:

| Object | Size |
|---|---|
| US-letter / A4 paper | 21.6 × 27.9 / 21 × 29.7 cm |
| Mug | Ø 8–9 × 9.5 cm |
| Laptop (14–16 in) | 31–36 cm wide |
| Monitor 24 in | 53.8 × 32.4 cm |
| Task chair seat | 45–51 cm |
| Desk | 74 cm |
| Door | 90–100 × 210 cm, handle at 100–105 cm |
| EXIT sign | ~33 × 20 cm |
| Light switch | 120 cm high |
| Electrical outlets | 30–45 cm high |
| Ceiling tile | 60 × 60 cm |
| Wall clock | Ø 30 cm |
| Fire extinguisher | Ø 15 × 50 cm |
| Pipe grid | 4.83 cm OD at 120–150 cm centres |
| Fixtures | S60 body 82.5 × 43 cm; 7-inch Fresnel ~Ø 38 cm |
| Plants | Real-scale glTF |
| Spike tape | 1.9 cm |

## 8. Depth and "the world continues"

- No frame edge shows void. Every wide has BG2 (5–20 m): a newsroom, corridor, windows, or a grid with fixtures above.
- Real geometry within ~10 m. Use a card only if the parallax error is < 2 px (formula in `unreal-set-building.md` §7).
- BG2 is lived in but people-free: chairs pushed out at random (yaw ±25°, position ±20 cm), varied screen content, papers, mugs, a coffee station, plants, a whiteboard with ghosted marker.
- Glass between zones is angled 5–10° off the main lenses, with manifestation bands at 85–100 and 140–160 cm. Check every camera for its own or a prompter's reflection.
- Ceiling: a suspended grid of 60 cm tiles plus troffers in BG2, and a pipe grid, fixtures, a duct and blacks above the set. Wides from a jib must hold up.

## 9. Imperfection and asymmetry

- Nothing is perfectly aligned. Props are rotated ±2–8°, chairs ±25°, papers offset by 1 cm.
- Repeated instances (slats, chairs, monitors) vary per instance: UV offset, ±3% tint, ±0.05 roughness, different screen content.
- The composition is asymmetric: different materials camera-left and right, accent pieces on one side only.
- Cables are visible and dressed (taped, drooping loops at the grid, a crossover ramp). A studio with no cables is CG.
- No logo sits behind a head. Brand accent is ≤ 10% of the frame area (thin lines, one wordmark per shot).

## 10. Final camera pass (render all hero cameras at locked EV)

Look for each of these and fix it if present:

- Any 90° unbevelled edge catching the key
- Any surface with uniform roughness over > 1 m²
- A mirror-sharp floor reflection
- A visible texture repeat
- Albedo pure black or white (check the buffer visualisation: BaseColor < 0.02 or > 0.9)
- Void at the frame top or sides
- Fewer than 5 scale cues in a wide
- A screen with identical content to its neighbour
- A camera or prompter reflected in glass
- LED moiré (it should not appear without a deliberate pixel texture)
- Emissives blooming over faces
- Desk front brighter than the face by more than +1 stop
- No contact shadow under props (enable contact shadows 0.02–0.05 or check that Lumen/RT gives them)
