---
name: photoreal-rendering
description: Make Unreal Engine 5.8 / MetaHuman (and any real-time or offline CG) renders read as photographed footage instead of "Unreal", "game-looking", "CG" or "plastic". Procedure-first, with numbers for render path choice (Lumen high quality vs Path Tracer, Lumen HWRT vs software), Movie Render Queue / Movie Render Graph samples (spatial vs temporal, Reference Motion Blur, NNE/NFOR denoiser, anti-aliasing override, warm-up frames, screen percentage, high-res tiling, cinematic cvars), locked manual exposure (EV100, ISO/shutter/aperture, local exposure off), tonemapper (5.8 Filmic vs Standard ACES on ACES 2.0, AgX, linear EXR to Resolve), post realism (bloom convolution vs standard, lens flares, vignette, chromatic aberration, film grain, halation, lens distortion/lens files, bokeh blade count, anamorphic squeeze, focus breathing), lighting realism (inverse square, source size, bounce, no pure black, HDRI/skylight fill, practicals, contact shadows), materials realism (albedo 0.04-0.9, no 0/1 roughness, roughness breakup, micro-normals, edge wear, crevice dirt, imperfection maps, Substrate), MetaHuman realism (LOD0 forced, skin SSS and texture resolution, wrinkle maps, peach fuzz, eye wetness/caustics/catchlights, strands vs cards on Mac/Metal), wardrobe sources (MetaHuman Creator parametric outfits, Fab .mhpkg, Marvelous Designer, licences), camera realism (real focal lengths, sensor sizes, handheld micro-shake, rack-focus timing), compositing tells, Apple Silicon M-series constraints (no Path Tracer on macOS, M2+ Nanite/strands with SM6) and a draft-vs-final cost table for an M4 32 GB Mac. Includes a "CG tells" diagnostic checklist. Use when someone says "make it photoreal", "looks like a video game", "looks CG/fake/plastic/Unreal", "make my MetaHuman look real", "cinematic render settings", "MRQ settings", "path tracer vs Lumen", "film look in Unreal", "add film grain/halation", "skin looks waxy", "dead eyes", "hair looks like a helmet", "where do I get MetaHuman clothes", or asks why a frame doesn't look like a photograph.
---

# Photoreal rendering (UE 5.8 + MetaHumans)

A render reads as "CG" because of a stack of small, *correlated* errors, not one big one: everything too clean, too sharp, too evenly lit, too saturated, too perfectly moving, with game-engine defaults left on (auto exposure, local exposure, bloom, lens flare, TAA softness, LOD pops). Photographs are made of **physical light through a real lens onto a real sensor, then a film/colour pipeline**. Fix the frame in that order: *world (light + materials) -> lens/camera -> sensor/exposure -> pipeline (tonemap, grade, grain)*. Never fix a lighting or material problem with post.

All UE property/cvar names in this skill are believed correct for 5.x; anything not confirmed for 5.8 is marked **(verify in 5.8)** in `references/unreal-settings.md`. Check the Details panel tooltip or `help <cvar>` in the console before relying on a default.

Reference files (load when the task needs depth):

| File | Load when |
|---|---|
| `references/unreal-settings.md` | Exact PPV/CineCamera/MRQ/MRG properties, cvar presets (draft/review/final), Lumen HQ and Path Tracer cvars, Mac/Metal project settings |
| `references/materials.md` | Albedo/roughness/specular tables, breakup recipes, wear/dirt masks, Substrate notes, texel density |
| `references/metahuman-realism.md` | Skin, eyes, teeth, hair strands vs cards, peach fuzz, wrinkle maps, LOD forcing, MetaHuman lighting |
| `references/wardrobe-sources.md` | Where to get MetaHuman-compatible clothing legally, .mhpkg, parametric outfits, Marvelous Designer, licences and logins |
| `references/film-emulation.md` | Tonemapper choice, ACES 2.0 / AgX / film print, grain, halation, CA, distortion, bokeh, anamorphic, Resolve finishing |
| `references/sources.md` | URLs and confidence tags for every claim |

Related skills: **lighting-design** (plots, ratios, photometric units, UE light units), **set-design** (dressing, clutter, practicals, surface wear on sets), **camera-operation** (lens choice, moves, focus pulling), **cinematic-camera** (CoC/DoF maths, sub-frame motion blur, finishing chain for code-rendered video), **color-grade** (.cube LUTs, shot matching, measuring frames), **ue-materials-rendering** (C++/Blueprint API for MIDs, PPV, Lumen, Substrate, MegaLights), **on-camera-performance** (MetaHuman acting, eyelines, micro-expressions, blinks).

Hard limits for this workflow: do not drive the Unreal editor from the agent unless the user explicitly asks; give the user settings to apply. Fab/Epic/Marvelous logins and licence acceptance are the user's job.

---

## 1. Procedure (do it in this order)

1. **Get references first.** Collect 3-5 real photographs/film frames of the same situation (location, time of day, lens, skin tone). Put them beside the render at the same size and exposure. Every decision below is "match the reference", not "make it nicer".
2. **Choose the render path** (table 2.1). On an Apple Silicon Mac the answer is *Lumen* (Path Tracer is not available on macOS as of 5.8; verify). Use a Windows RTX machine or cloud GPU only for path-traced finals.
3. **Lock exposure and the tonemapper before lighting anything** (2.2). Manual metering, physical camera exposure, local exposure neutral (1.0), no eye adaptation, Filmic (5.8 ACES 2.0 base) or linear EXR out.
4. **Light with physical units and real source sizes** (2.4). Sun in lux, interiors in lux at the subject, every light with a source radius/width, inverse-square on, bounce present, no pure-black shadows, practicals at real wattages.
5. **Fix materials** (2.5). Run the albedo/roughness range check, add breakup, wear, dirt and micro-normal detail. 80% of "plastic" is uniform roughness plus too-clean albedo.
6. **Fix the human** (2.6). LOD0 forced, skin maps at full res, wrinkle maps on, eyes wet with catchlights, peach fuzz, groom strands (or best cards), wardrobe with real folds.
7. **Make it a real camera** (2.7). Real focal length on a real sensor, f-stop that gives believable DoF, 180-degree shutter, blade count, no game FOV, imperfect operator motion, motivated rack focus.
8. **Add the lens and film layer last, subtly** (2.3). Vignette, CA, distortion, bloom/halation, grain. Each one should be *barely* visible on its own; together they sell the photograph.
9. **Render with MRQ/MRG at the right sample budget** (2.1, section 4). Draft first; final only after the checklist passes.
10. **Run the CG-tells checklist** (section 3) on a still and on the moving clip at 100% and at phone size. Fix the highest-ranked failures, re-render, repeat.

---

## 2. Core numbers

### 2.1 Render path

| Need | Path | Why | Mac (Apple Silicon) |
|---|---|---|---|
| Stills, hero close-ups, product/beauty, glass/liquids, accurate soft shadows and GI | **Path Tracer** (MRQ/MRG) | Ground-truth GI, reference DoF/motion blur, correct SSS, translucency, caustics approximation | **Not supported on macOS** (Epic doc lists Win10 1809+, DX12, RTX/DXR). Render on Windows RTX / cloud |
| Animation with MetaHumans, crowds, long shots, iteration | **Lumen** (High/Epic/Cinematic scalability) + MRQ temporal samples | Fast, stable, hair strands and Groom fully supported, temporal samples remove noise and add real motion blur | Software Lumen M1+; HWRT Lumen/MegaLights M2+ **experimental**; recommended chip M3 |
| Huge numbers of shadowed lights | Lumen + **MegaLights** (Production Ready in 5.8) | Stochastic direct lighting | HWRT dependent, experimental on Mac |
| Real-time preview only | Lumen at Epic + TSR | | Lumen Lite (Beta in 5.8) only for speed, not finals |

MRQ sample budget (total samples per pixel = spatial x temporal):

| Mode | Spatial | Temporal | AA override | Warm-up | Notes |
|---|---|---|---|---|---|
| Lumen draft | 1 | 4 | Off (TSR) | 32 render / 32 engine | Check framing, timing, exposure |
| Lumen review | 1 | 8 | Method None | 64 | Check flicker, hair, motion blur |
| Lumen final | 1 | 16-32 (64 Epic guide) | **Method None** | 64-120 | Epic's HQ guide: 1 x 64, warm-up 120/120 |
| Path traced still | 64-1024 | 1 | None | 0-8 | Raise spatial until noise is fine *before* denoise |
| Path traced animation | 1 | 64-256 | None | 8-32 | **Reference Motion Blur ON** (denoise once after all samples), NFOR temporal denoiser, frame count 1-2 |

- Spatial samples = sub-pixel jitter (AA + noise). Temporal samples = sub-frame time slices across the shutter (motion blur + AA + noise). Prefer temporal for anything that moves.
- With >= 8 total samples set Anti-Aliasing Method to **None**: accumulation is the AA, and TAA/TSR ghosting/softness disappears.
- Screen percentage: 100% with >= 8 samples. Use 125-150% only when sample count is low and the GPU has memory headroom (it costs ~1.5-2.25x). For > 4K or out-of-memory, use High Resolution tiling (2x2) with overlap 0.1-0.2; avoid tiling with screen-space effects (SSR, SSAO, bloom) where seams can appear.
- Path Tracer: Max Bounces 8-16 interiors, 4-8 exteriors; Max Path Intensity raise from default only if highlights look dull (watch fireflies); disable Emissive Materials if emissive geometry duplicates a real light.

### 2.2 Exposure and tonemapping (lock it)

| Setting | Photoreal value | Default/game value it replaces |
|---|---|---|
| Exposure Metering Mode | **Manual** | Auto Exposure Histogram (adapts = "game eye") |
| Apply Physical Camera Exposure | On (ISO/shutter/aperture drive EV) | |
| Exposure Compensation | 0, set scene with lights not this slider | |
| Local Exposure Highlight/Shadow Contrast Scale | **1.0** (neutral) | <1.0 compresses = HDR-video-game look |
| Tonemapper (5.8) | Film > Method **Filmic** (ACES 2.0 based, has Slope/Toe/Shoulder) for in-engine looks; or render **linear EXR** and finish in Resolve | Standard ACES is more neutral but has no curve controls/LMT yet |
| Bloom | Method **Convolution** for finals (lens-shaped glare), or Standard at Intensity 0.05-0.2 | Standard 0.675 (visible game glow) |
| Lens Flares | **Intensity 0** (or 0.02-0.1 only if a real bright source is in frame) | 1.0 |

EV100 scene references (set lights so the camera EV lands here; table from photographic exposure values):

| Scene | EV100 | Example camera (ISO 800, 1/48 s) |
|---|---|---|
| Direct sun, sand/snow | 15-16 | not practical without ND; use ISO 100, f/16 or ND 1.2-1.8 |
| Daylight, overcast | 12-13 | f/8-11 at ISO 100 |
| Bright office / studio set | 8-10 | f/2.8-4 at ISO 800 |
| Home interior, day | 6-8 | f/2-2.8 at ISO 800 |
| Evening interior, practicals | 4-6 | f/1.4-2 at ISO 800-1600 |
| Night street, sodium/LED | 3-5 | f/1.4 at ISO 1600-3200 |
| Candlelit face | 1-3 | f/1.4 at ISO 3200 |

EV100 = log2(N^2 / t) - log2(ISO / 100). Keep shutter at 180 degrees (1/48 at 24 fps, 1/50 at 25, 1/60 at 30); change exposure with ISO, aperture or *light level*, never shutter, unless the look demands it.

Skin and grey targets after the tonemap (Rec.709 waveform): 18% grey ~41-45%, light skin 60-70%, medium 50-60%, deep 35-50% with sheen kept; whites <= 90-95%. Details in lighting-design `photometry.md`.

### 2.3 Lens and film layer (subtle by default)

| Effect | UE control | Photoreal range | Overdone tell |
|---|---|---|---|
| Vignette | PPV Vignette Intensity | 0.2-0.4 (about 0.5-1 stop corner falloff wide open) | > 0.6, visible dark oval |
| Chromatic aberration (lateral) | Scene Fringe Intensity + Start Offset | Intensity 0.1-0.5, Start Offset 0.5-0.7 (edges only); target 0.5-1.5 px fringe at 4K corners | Colour fringes in frame centre, > 3 px |
| Film grain | Film Grain Intensity / Texel Size (Shadows/Mids/Highlights weights) | Intensity 0.05-0.2, Texel Size 1.0-1.5 at 4K; or add in Resolve on the final (preferred) | Static grain, coarse "TV noise", grain on titles |
| Halation | Not native: Resolve/Dehancer/Nuke, or a custom post material | Red-orange fringe on highlights > ~+2.5 stops, radius 0.2-0.5% of frame width, strength 5-15% | Pink glow around everything |
| Lens distortion | Camera Calibration Lens File / LensComponent (spherical k1,k2), or ST-map in comp | Spherical primes: barrel k1 about -0.01 to -0.05 at 18-25 mm, ~0 at 50 mm; render 5-10% overscan | Fisheye; straight lines perfect at 18 mm (also a tell) |
| Bokeh shape | CineCamera Diaphragm Blade Count; Min/Max F-stop | 7-11 blades; set Min F-stop to the lens's real max (1.3-2.0) so stopped-down highlights go polygonal | Perfect circles at f/5.6, giant creamy blur on a wide shot |
| Anamorphic | Lens Squeeze Factor / PPV DoF Squeeze Factor (verify in 5.8) | 1.33x, 1.5x, 1.8x or 2x; oval bokeh, horizontal flare only if motivated | Blue streak flares on every light |
| Focus breathing | Animate focal length 1-3% across a full rack, or lens file | Subtle FOV change during racks | Zero breathing is fine; big zoom is a tell |
| Sharpening | r.Tonemapper.Sharpen / TSR sharpness | 0-0.5 | Halos on edges, crunchy skin |

Rule: if a viewer can name the effect, it is too strong. Toggle each one off/on at 100%: it should look "a bit more real", not "a bit more processed".

### 2.4 Lighting realism (full plots in lighting-design)

| Rule | Number |
|---|---|
| Inverse square on all point/spot/rect lights | Use Inverse Squared Falloff = true; Attenuation Radius >= 2x the farthest lit surface |
| Every light has size | Point/Spot Source Radius 2-10 cm for bulbs/fresnels; RectLight Source Width/Height = the real softbox (60x60, 120x120, 4x4 ft = 122x122 cm); Directional sun Source Angle 0.5 deg (clear), 2-5 deg (hazy) |
| Sun / sky | Directional 75,000-120,000 lux; sky fill from Sky Atmosphere + SkyLight (real-time capture) or a calibrated HDRI; HDRI never as the only light in a hard-sun scene |
| Interior light at face | 300-1,000 lux (film/TV set), practicals 2,700-3,000 K at 400-800 lm per bulb |
| No pure black | Darkest diffuse shadow on a lit set rarely below ~1-2% reflectance luminance; check the waveform: shadows sit at 2-8%, not 0 |
| Contrast (key:fill) | Drama 4:1-8:1, doc 3:1-4:1, news 2:1 (lighting-design 2.1) |
| Bounce | Keep Lumen GI on; place a real bounce card (high-albedo plane, 0.7-0.8) rather than an unshadowed fill |
| AO | With Lumen, SSAO Intensity 0-0.3 (Lumen short-range AO already darkens contact) |
| Contact shadows | Character key lights: Contact Shadow Length 0.02-0.1 (screen-space), helps hair, eyelids, collars |
| Colour | Mixed colour temperatures are realistic (window 5,600-6,500 K vs tungsten 2,700-3,200 K); a perfectly neutral everything is a tell |
| Atmosphere | Exponential Height Fog with volumetric fog at very low density (0.002-0.02) gives depth and light falloff; no haze at all reads as vacuum |

### 2.5 Materials realism (detail in materials.md)

| Rule | Range |
|---|---|
| Albedo (linear base colour) | 0.04-0.9 (sRGB ~ 50-243). Charcoal 0.04, asphalt 0.05-0.1, skin 0.1-0.5, concrete 0.25-0.4, white paint 0.7-0.85, fresh snow 0.9. Never pure 0 or 1 |
| Roughness | Avoid 0.0 and 1.0. Glossy 0.15-0.35, satin 0.35-0.55, matte 0.6-0.9. Always a breakup map varying +/-0.05-0.15 |
| Specular (dielectric) | Leave 0.5 (F0 = 4%). Use only for cavity occlusion (0.2-0.4 in crevices) |
| Metallic | 0 or 1 per texel (except blends at rust/dirt boundaries) |
| Micro-normals | Tiling detail normal at 5-50x UV scale, intensity 0.1-0.3, fading with distance |
| Wear and dirt | Edge wear from curvature, grime from AO/cavity + world-Z gradient, fingerprints/smudges on glossy surfaces, dust on up-facing surfaces |
| Repetition | Break tiling with macro variation (0.5-5 m scale), decals, vertex paint; no visible repeat at any framed size |
| Texel density | Hero 1,024-2,048 px/m at 4K output close-ups; mid 512 px/m; far 128-256 px/m |

### 2.6 MetaHuman realism (detail in metahuman-realism.md)

| Item | Final setting |
|---|---|
| LOD | Force LOD0 on face, body, groom (LODSync Forced LOD = 0, or `r.ForceLOD 0` in MRQ cvars) |
| Textures | Highest assembly texture resolution (4K-8K head; verify options in 5.8 Creator); disable texture streaming in MRQ Game Overrides or `r.Streaming.FullyLoadUsedTextures 1` |
| Skin | Subsurface Profile (Burley); do not raise scatter radius to "soften" (waxy ears/nose); keep specular lobes and micro-normal detail; add subtle redness/vascular variation |
| Wrinkle maps | On (driven by RigLogic at LOD0-1); verify they animate on extreme expressions |
| Eyes | Eye shading model with refraction, tear-line/meniscus and eye-occlusion shell visible; one clear motivated catchlight (a RectLight or emissive card reflected); slight sclera vein/redness; never pure white sclera (sRGB ~ 200-220) |
| Peach fuzz / vellus | Enable the peach fuzz groom on close-ups (rim/backlight reveals it) |
| Hair | Strands for finals (Mac: M2+ with SM6 only, M1 cannot render strands); cards for drafts/crowds; flyaways and baby hairs present |
| Teeth | Off-white (sRGB ~ 210-230), wet specular, gum AO; no glowing white teeth |
| Motion | Blinks every 2-10 s (more when talking/thinking), saccades, breathing, micro-head motion: see on-camera-performance |

### 2.7 Camera realism (detail in camera-operation, cinematic-camera)

| Item | Photoreal choice |
|---|---|
| Sensor/filmback | Super 35 (24.89 x 18.66 mm, 16:9 crop 24.89 x 14.00), ARRI Alexa 35 (27.99 x 19.22), Alexa LF / full frame (36.70 x 25.54 / 36 x 24) |
| Focal lengths | Prime set values only: 18, 21, 25, 27, 32, 35, 40, 50, 65, 75, 85, 100, 135 mm. Close-ups 50-100 mm (S35); wides 18-32 mm. Avoid the game default ~90 deg horizontal FOV |
| Aperture | T1.4-2.8 interiors/night, T2.8-5.6 day exteriors; check DoF with the CoC formula (cinematic-camera); a full-figure wide with background mush reads as miniature |
| Shutter | 180 deg; motion blur from MRQ temporal samples (MRQ shutter settings) |
| Handheld | Rotation noise 0.1-0.5 deg amplitude, 0.5-2 Hz body sway + low 5-8 Hz jitter at 10-20% of that amplitude; translation 0.5-2 cm; add operator "settle" after moves. Prefer captured virtual-camera data (iPhone VCam / Live Link) over Perlin noise |
| Dolly/crane moves | Ease in/out over 0.5-1.5 s; slight overshoot/settle; never linear constant-speed starts |
| Rack focus | 0.5-1.5 s (12-36 frames at 24 fps) ease-in/out; on reactive racks the puller lags 2-6 frames and may slightly overshoot |
| Focus | Not always perfect: focus plane on the near eye in close-ups; slight buzz on moving actors in doc style |

---

## 3. CG tells: diagnostic checklist

Score each item 0 (clean), 1 (visible on inspection), 2 (visible at a glance). Fix 2s first, then 1s. Ranked roughly by how strongly they say "CG".

| # | Tell | Look for | Fix |
|---|---|---|---|
| 1 | Auto/local exposure "game eye" | Exposure drifts on pans; flat HDR-compressed contrast | Manual metering, Local Exposure 1.0, physical camera |
| 2 | Uniform roughness / plastic sheen | Same highlight width across a surface; skin like vinyl | Roughness breakup maps, cavity specular, micro-normals |
| 3 | Too clean | No dust, smudges, scuffs, frayed edges, lint, cable clutter | Wear/dirt masks, decals, set-design dressing |
| 4 | Hard-edged or sourceless light | Razor shadow terminators from "soft" sources; fill with no direction | Source radius/width, real softbox sizes, bounce cards |
| 5 | Pure-black or milky shadows | Waveform at 0% or lifted grey flat shadows | Real bounce, correct exposure, reduce AO/fog washing |
| 6 | Dead eyes | No catchlight, no wet meniscus, static gaze, white sclera | Eye setup, catchlight source, saccades and blinks |
| 7 | Waxy skin | Glowing ears/nose, no pores, no colour variation | SSS radius default, full-res maps, LOD0, no extra blur |
| 8 | Helmet hair / cards | Solid silhouette, no flyaways, aliasing shimmer | Strands at LOD0, MSAA samples up, flyaway groom |
| 9 | Game FOV / perfect camera | Wide distortion-free FOV; robotic linear moves | Real focal length, eased moves, operator noise |
| 10 | Wrong DoF | Miniature-faking blur on wides, or infinite sharpness indoors at night | Compute DoF from sensor + f-stop + distance |
| 11 | Missing motion blur / stutter | Sharp spinning wheels, strobing hands | 180 deg shutter via MRQ temporal samples |
| 12 | Bloom and lens flares | Glowing halos, hexagon ghost trails | Convolution or low bloom, flares 0 |
| 13 | Oversaturated / over-neutral colour | Candy primaries, everything D65 white | Grade to reference; mixed colour temperature; film print emulation |
| 14 | Perfect clothing | No compression folds at elbows/waist, no stretch, cloth too thick/stiff | Simulated outfit, wrinkle normals, Chaos Cloth |
| 15 | Floating contact | Feet/props without contact shadows; objects not sitting in surfaces | Contact shadows, AO at contact, slight penetration/deformation |
| 16 | Temporal artefacts | Lumen boiling/lag, TAA ghosting, LOD pops, texture streaming blur at shot start | Warm-up 64-120, AA None with samples, force LOD0, disable streaming |
| 17 | Repetition | Tiled textures, cloned props, identical crowd faces | Macro variation, decals, scale/rotate variants |
| 18 | Clean digital image | No grain/noise in shadows; razor-sharp edges corner to corner | Grain, slight lens softness to corners, CA at edges |
| 19 | Over-processed post | Visible vignette ring, centre CA, heavy grain | Back every effect off by half |
| 20 | Compositing mismatch | CG black levels/grain/sharpness/colour differ from the plate; no light wrap; edges too clean | Match blacks and grain, light wrap 2-5 px, edge blur 0.5-1 px, shared lens distortion |

Test method: compare render and reference side by side at 100% and at 25% (phone size), flip both to greyscale (checks contrast and value structure), then watch in motion at full speed. Ask "which one is the photo?" of someone who hasn't seen either.

---

## 4. Draft vs final on an M4 Mac with 32 GB unified memory

Times are planning estimates for a 1-2 MetaHuman interior with Lumen, not measurements; measure your own first 10 frames and scale. 32 GB is shared CPU/GPU memory, so it is the real ceiling.

| Tier | Resolution | Path / quality | Samples (S x T) | Warm-up | Hair | Est. time/frame | 10 s @ 24 fps |
|---|---|---|---|---|---|---|---|
| Blocking | 1280x720 | Lumen SW, High scalability | 1 x 1, TSR | 16 | cards | 0.3-1 s | 1-4 min |
| Draft | 1920x1080 | Lumen (HWRT if stable on M4, else SW), Epic | 1 x 4, TSR | 32 | strands (SM6) or cards | 2-6 s | 8-25 min |
| Review | 1920x1080 | Lumen Epic/Cinematic, cinematic cvars | 1 x 8, AA None | 64 | strands | 6-15 s | 25-60 min |
| Final (Mac) | 3840x2160 | Lumen Cinematic, full cvar preset, LOD0, no streaming | 1 x 16-32, AA None | 64-120 | strands, 8 MSAA | 30-120 s | 2-8 h |
| Final path traced | 3840x2160 | Path Tracer, Windows RTX 4090/5090 or cloud | 1 x 64-256 + NFOR | 8-32 | strands | 20-180 s (RTX) | 1.5-12 h |

Mac-specific rules:
- Path Tracer: unavailable on macOS (verify in your 5.8 build: the Path Tracing view mode is absent / "not supported on your platform"). Plan path-traced shots on Windows.
- Enable SM6 (Project Settings > Platforms > Mac > Metal shader standard / SM6, macOS 15+) for Nanite and MetaHuman strands on M2+. Restart to recompile shaders.
- Lumen HWRT on Metal is experimental (M2+ listed, M3 recommended); if you see flicker, crashes or black reflections, fall back to software Lumen.
- Memory: 4K head textures instead of 8K, one hero groom at strands and secondary characters on cards, close other apps, and render via MRQ "Render (Remote)/new process" so the editor's memory is freed. Use EXR (16-bit half, PIZ/DWAA) not PNG for grading headroom.
- Export ProRes 4444 or EXR from MRQ, then grade/grain/halation in Resolve (color-grade skill) rather than spending GPU time on post in-engine.

---

## 5. Output and handoff

Deliver: (1) the settings table actually applied (PPV, CineCamera, MRQ cvars) as a diff from defaults; (2) a scored CG-tells checklist for the latest render; (3) the next 3 highest-impact fixes. When unsure whether a 5.8 property exists, say so and give the 5.x name plus how to verify (Details panel search, `help <cvar>`, or the Python API page).
