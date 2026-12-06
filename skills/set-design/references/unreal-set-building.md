# Building sets in Unreal Engine 5 (and 2.5D renderers)

Load this when the set is built in UE5 (or any real-time 3D), or as layered planes in a code renderer. Shading detail lives in `ue-materials-rendering`; camera math in `cinematic-camera`; light placement in `lighting-design`.

## 1. Local CC0 asset library

Root: `/Volumes/OWCEnvoyUltra/A2GStudio/assets` (all CC0 1.0; see its `README.md`). `MANIFEST.json` has `assets[]` entries with `id`, `type` (`hdri`, `texture`, `model`, `material`, `music`, `sfx`), `files` (relative paths), `tags`, `name`, `source_url`.

| Folder | Layout | Use in sets |
|---|---|---|
| `models/<id>/<id>_2k.gltf` + `<id>.bin` + `textures/` | Poly Haven glTF, 29 models | Furniture and dressing |
| `textures/<id>/<id>_{diff,nor_gl,rough,arm,disp}_2k.jpg` | Poly Haven PBR, 40 sets (some use `albedo` instead of `diff`) | Walls, floors, desk tops |
| `materials-ambientcg/<id>/<id>_2K-JPG_{Color,NormalDX,NormalGL,Roughness,Metalness,Displacement}.jpg` | ambientCG, 20 sets (also `.blend`, `.tres`, preview `.png`) | Metals, stone, carpet, plastics |
| `hdri/<id>/<id>_4k.exr`, `<id>_2k.hdr` | Poly Haven, 25 HDRIs | Window views, reflections, lookdev |

Set-relevant picks (verify with the manifest):

| Need | Assets |
|---|---|
| Desk / tables | `wooden_table_02`, `round_wooden_table_01`, `WoodenTable_01`, `coffee_table_round_01`, `ClassicConsole_01` |
| Seating | `modern_arm_chair_01`, `sofa_02`, `sofa_03`, `Sofa_01`, `GreenChair_01`, `outdoor_table_chair_set_01` |
| Storage / BG1 | `steel_frame_shelves_01`, `GothicCabinet_01`, `GothicCommode_01` |
| Practicals | `Lantern_01`, `Chandelier_01`, `Chandelier_03`, `street_lamp_01`, `Television_01` |
| Dressing | `potted_plant_01/02/04`, `marble_bust_01`, `Camera_01`, `boombox`, `CoffeeCart_01`, `power_box_01`, `WetFloorSign_01` |
| News/talk surfaces | ambientCG `Metal009/011/012` (brushed), `SheetMetal001` (perforated), `MetalPlates006`, `Onyx015`, `Marble012`, `Travertine009`, `Tiles040` (terrazzo), `Plastic010`, `Carpet012/016`, `AcousticFoam003`, `Fabric004`; Poly Haven `oak_veneer_01`, `wood_table_001`, `white_plaster_02`, `grey_plaster`, `marble_01` |
| Lived-in / aged | `wood_table_worn`, `wood_cabinet_worn_long`, `weathered_brown_planks`, `concrete_floor_worn_001`, `worn_tile_floor`, `cracked_concrete_wall`, `rusty_metal_02/04`, `leather_red_02`, `brown_leather` |
| HDRI for windows / reflections | Studios: `studio_small_03/08/09`, `photo_studio_01`, `neon_photostudio`, `poly_haven_studio`; city night: `rooftop_night`, `shanghai_bund`, `modern_evening_street`, `hansaplatz`; day exteriors: `venice_sunset`, `kloppenheim_06_puresky`; interiors: `lebombo`, `cayley_interior`, `fireplace` |

Query examples:

```sh
cd /Volumes/OWCEnvoyUltra/A2GStudio/assets
jq -r '.assets[] | select(.type=="model" and (.tags|index("furniture"))) | .files[0]' MANIFEST.json
jq -r '.assets[] | select(.type=="hdri" and (.tags|index("night"))) | .id' MANIFEST.json
```

Never copy assets into another library; import into the UE project's `Content/` only.

## 2. Build order (target: blockout to dressed set in ~1–2 h)

1. **Units and grid.** UE uses centimetres. Grid snap 10 cm, rotation 5°. Put the talent mark at the world origin facing −X toward camera (or your convention) and build outward.
2. **Blockout** with Modeling Mode boxes (or BSP for quick walls), using numbers from SKILL.md §3:
   - Riser: 30 cm (seated) or 15 cm.
   - Desk: worktop 75 cm (seated) or 107 cm (standing), depth 70 cm, 100 cm per anchor; fascia recessed 8 cm from top edge with a 8 cm kick.
   - Back wall or LED plane: 200–300 cm behind talent; LED height 250–350 cm.
   - Walls ≥ 10 cm thick (thin walls leak light in Lumen; Epic recommends ≥ 10 cm).
   - BG2: a corridor, window plane with HDRI, or newsroom block 6–15 m back.
3. **Cameras first**: CineCamera actors at the real positions (pedestal lens height 120–150 cm seated, 155–165 cm standing; 300–350 cm from talent). Set filmback (2/3" = 9.59 × 5.39 mm for broadcast look; S35 or FF for drama) and focal length. Look through each before dressing.
4. **Kit-bash modular pieces**: one 100 × 300 cm wall panel, one 100 cm slat module, one column, one header, one desk segment; instance them. Keep pivots on the floor corner, dimensions on the 10 cm grid.
5. **Import dressing**: drag `.gltf` into the Content Browser (Interchange importer). Check scale against a 180 cm mannequin; Poly Haven models are real-world scale.
6. **Materials** (see §3), then **lights** (see §4), then **dress in layers** (SKILL.md §7), then **camera-check** each shot.
7. **Sequencer** pass: a 1–2 m dolly or 15° arc to check parallax and reflection stability.

## 3. Materials

Master material `M_SetSurface` with parameters: BaseColor texture, Normal texture, ARM or separate R/M textures, UV tiling (world-aligned for walls/floors so modules tile seamlessly), Tint (multiply), Roughness Min/Max remap, Breakdown mask strength. Make Material Instances per surface.

Import settings:
- Poly Haven `nor_gl` is OpenGL convention: tick **Flip Green Channel** on the texture. ambientCG: use `NormalDX` (no flip).
- `arm` = AO (R) / Roughness (G) / Metallic (B): **sRGB off**, compression Masks. Roughness, Metalness, Displacement: sRGB off.
- Base colour: sRGB on. Keep albedo within ~0.04–0.85 (no pure black or white surfaces; same rule as real sets).

Surface targets:

| Surface | Base value (linear) | Roughness | Notes |
|---|---|---|---|
| Matte wall paint | 0.2–0.6 | 0.8–0.95 | Add subtle normal (plaster) so key light rakes |
| Wood slat | texture | 0.45–0.7 | Slats every 5–10 cm; real gaps, not texture, for depth |
| Brushed metal | metallic 1, 0.5–0.8 | 0.3–0.45 | Anisotropy if available |
| Satin desk top | 0.1–0.4 | 0.35–0.5 | Not mirror |
| Glossy news floor | 0.02–0.06 (dark) | 0.08–0.2 with a breakup map | Breakup map (scuffs/smudges, ±0.05) kills the "CG mirror" look |
| Frosted acrylic | translucent or thin translucent | 0.3–0.6 | Backlit with a rect light or emissive |
| Glass panel | thin translucent / Substrate | 0.0–0.05 | Rotate 5–10° off the lens axis |

Breakdown: blend a grime layer by AO, by world-Z (heavier near floor), and by a hand-painted vertex/RVT mask at touch points.

## 4. LED walls and practicals: nits ↔ emissive

With Epic's physical lighting units, emissive luminance is in **cd/m² (nits)**, the same unit as a real LED wall spec. Keep **Extend default luminance range** enabled (UE5 default).

Exposure link (UE uses the Lagarde/Frostbite model): pre-tonemap pixel value `v = L / (1.2 · 2^EV100)` for luminance L (nits). Middle grey (0.18) therefore sits at `L ≈ 0.216 · 2^EV100`.

Worked example: a TV-bright interior with the face at ~110 nits (1,000 lux key, 35% skin reflectance: L = E·ρ/π). Using Manual exposure at **EV100 ≈ 8**:

| Element | Real luminance | Emissive / result at EV100 8 |
|---|---|---|
| Face (lit, not emissive) | ~110 nits | v ≈ 0.36 |
| LED wall content (peak white) | 150–250 nits | emissive 150–250 → v ≈ 0.5–0.8 |
| Backlit acrylic / desk fascia | 100–200 nits | 100–200 |
| Lampshade practical | 300–800 nits | 300–800 → v ≈ 1–2.6 (glows, holds detail) |
| Bare bulb / LED strip | 2,000–20,000 nits | 2,000+ → clips and blooms (keep it small, away from faces) |
| Window HDRI (day, interior shot) | 1,000–5,000 nits | Scale the HDRI backdrop intensity to hit this |

Key light check: a Rect or Spot light at distance d needs intensity `I = E · d²` (cd) for illuminance E. For 1,000 lux at 2.5 m: I ≈ 6,250 cd.

LED wall material: Unlit (or Default Lit with black base colour) emissive = `MediaTexture or Texture × Nits (scalar) × ColorTint`. For an LED wall that should also light the talent, keep it emissive *and* add a soft Rect Light matching its colour and roughly its luminance × area for controllable fill. Do not add a fake LED pixel-grid texture unless the shot is a deliberate extreme close-up; it aliases into moiré in CG just like on camera.

nDisplay/ICVFX (real LED volumes): Epic's colour-calibration workflow drives the wall in PQ with bloom, vignette, tone curve and expand gamut set to 0 so linear scene values reach the wall. Epic's OCIO configs for ICVFX commonly map scene-linear 1.0 to 100 nits (verify against the project's OCIO config).

## 5. Lumen considerations

- Project settings: Dynamic GI = Lumen, Reflections = Lumen; enable hardware ray tracing if the GPU supports it, and use **Hit Lighting** for reflections when floors or glass need accurate mirror reflections (otherwise reflections show the cheaper surface cache).
- **Small, very bright emissives make noise** (Epic Lumen and emissive docs). Let them glow for the eye, and light the scene with real lights. For tiny emissive meshes, turn off their contribution to indirect light (Lighting section of the mesh: Affect Dynamic Indirect Lighting).
- Big emissive LED walls are fine as GI sources (Matrix Awakens lit a city with emissive windows), but expect slower convergence when they animate. Hold the wall content still for beauty frames.
- Walls ≥ 10 cm thick; close gaps; avoid single-sided planes for walls that should block light.
- Lumen Reflections trace up to **Max Roughness to Trace** (default 0.4); rougher surfaces fall back to cheaper reflections. Keep "glossy" floors under 0.4.
- Screen traces cannot see off-screen objects; if the floor should reflect the ceiling or grid behind camera, use hardware RT with hit lighting, or add the geometry and a reflection capture.
- Thin practicals (lamp cords, chandelier arms) can flicker in GI: exclude them from Lumen with "Affect Distance Field Lighting" off.

## 6. Reflective floor recipe

1. Dark base (0.02–0.06), roughness 0.12, breakup map ±0.05, faint normal (tile seams or scratches, strength 0.1–0.2).
2. Reflections: hardware RT + Hit Lighting; or for a single hero angle a Planar Reflection actor (expensive, one plane only).
3. Design the reflection: the LED wall and desk fascia should reflect; ensure nothing ugly is above (add a ceiling piece or black grid).
4. Check the camera move: reflections must not pop. Raise roughness to 0.18 if they do.

## 7. Dressing for parallax

- Real geometry within ~10 m; cards or HDRI beyond.
- A flat card is safe when its internal depth error is invisible: `parallax error (px) ≈ t · ΔZ / Z² × (Wpx / FOV_rad)`, with camera travel t, card distance Z, true depth range ΔZ. Keep it under ~2 px. Example: 1 m dolly, a 5 m deep building at 40 m, 40° FOV at 1920 px → ≈ 8 px, so use geometry or a 2-layer card.
- FG elements at 0.5–1.5 m in front of talent give the strongest parallax; keep them soft (focus on talent) and out of the face zone.
- Scatter small objects at varied depths on shelves (3 depths per shelf) so the eye reads volume.

## 8. LED-volume-style sets inside UE

- Build the "physical" FG (desk, floor patch, props) as separate actors from the "virtual" BG. Match the floor seam material and colour exactly, and hide the join behind props or with a colour-correct region.
- Add haze (Exponential Height Fog, low density, volumetric on) to unify FG and BG.

## 9. 2.5D / code renderers (fframes, HyperFrames, Three.js)

Use the pinhole camera from `cinematic-camera`: `k = f / S × Wpx`, `x_px = Wpx/2 + (X − camX)·k/(Z − camZ)`.

Layer stack for a news/talk frame (talent at Z = 3 m, camera at 0):

| Layer | Z (m) | Plane width to fill a 40° FOV (+15% overscan) | Content |
|---|---|---|---|
| FG | 1.8–2.4 | 1.5–2.0 m | Desk edge, plant, glass edge (blurred) |
| Talent | 3.0 | 2.5 m | Cut-out of person + desk |
| BG1 | 4.5–6 | 3.8–5.0 m | Video wall / set wall |
| BG2 | 10–30 | 8–25 m | Newsroom, skyline |
| Sky | ∞ | screen-locked | Gradient |

Width formula: `W = 2·Z·tan(FOV/2) × (1 + overscan)`. Blur each layer with the circle-of-confusion formula in SKILL.md §2, scaled to the layer's own resolution. Move only the camera, never the layers, so parallax is physically right.
