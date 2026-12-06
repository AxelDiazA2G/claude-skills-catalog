# Mapping real lighting to Unreal Engine 5

The aim is to rebuild a real plot with **real units and locked exposure**, so ratios measured on set mean the same thing in the engine. Pair this with **ue-materials-rendering** (skin, eyes, post-process) and **ue-sequencer-cinematics** (Cine Camera, light keyframes, Movie Render Queue). Engine distances are in **centimetres**.

---

## 1. Project setup (once)

| Setting | Value | Why |
|---|---|---|
| Project Settings → Rendering → Default Light Units | **Candelas** | matches photometric data (cd = lux at 1 m) |
| Project Settings → Rendering → "Extend default luminance range in Auto Exposure settings" | On (UE5 default) | exposure expressed in EV100 |
| Dynamic Global Illumination | Lumen (interactive) | |
| Reflections | Lumen | |
| Shadow Map Method | Virtual Shadow Maps | sharp, stable character shadows |
| Support Hardware Ray Tracing / Use HWRT | On if the GPU allows | better Lumen, RT shadows, path tracer |
| Path Tracing | Enabled (for a reference render) | ground truth for checking ratios |

Turn ray tracing on at project start, since it forces shader recompiles (Gnomon/Epic guidance).

## 2. Units cheat sheet (Epic, "Using Physical Lighting Units")

| Light | Unit | Real reference |
|---|---|---|
| Directional (sun/moon) | **lux** | sun 75,000-120,000; overcast 1,000-10,000; real full moon ~0.1-0.3 (cinematic "moon" is far brighter; see §6) |
| Sky Light | **cd/m²** | clear sky roughly a few thousand cd/m² (calibrate to the sun with a grey card) |
| Point / Spot / Rect | **cd**, lm or unitless; also Nits on Rect | 1,000 cd = 1,000 lux at 1 m; 1 cd = 1 lm/sr; 1 cd = 625 unitless |
| Emissive (static GI) | cd/m² | practical shades and screens |
| Exposure | **EV100** | |

- With **Candela**, the light's intensity is independent of the cone angle. With **Lumen**, total output stays constant, so narrowing a spot makes it brighter.
- For a RectLight, intensity is averaged over its area (Epic). If you resize the source, re-check the level on the grey card.
- **Nits** on a RectLight ties output to its size, like a real LED panel or soft box face. Use it when you want size and brightness to scale together.
- Units only exist with **Inverse Squared Falloff** on (Point/Spot/Rect). Keep it on for physical work.

**Convert a real fixture:** I(cd) = E(lux) × d²(m). From the BBC data, an ARRI 1K Fresnel on flood (2,028 lux at 3 m) is ≈ 18,250 cd, and on spot ≈ 122,000 cd. For a bulb, 800 lm ÷ 4π ≈ 64 cd, or set units to Lumen = 800.

## 3. Exposure: lock it first

Auto exposure makes lighting ratios meaningless, because it renormalises every change. Use one of these:

**A. Manual with physical camera exposure (preferred for cinematics)**
- Post Process Volume (Unbound) or Cine Camera post-process → Exposure → **Metering Mode = Manual**, **Apply Physical Camera Exposure = On**.
- Set ISO, Shutter Speed and Aperture (f-stop) in the Camera section of the post-process settings, matching the Cine Camera.
- Camera EV100 = log2(N²/t) − log2(ISO/100). Example: T2.8, 1/48, ISO 800 → **EV100 ≈ 5.55**.
- Use **Exposure Compensation** only as a deliberate bias (for example −0.5 for a Willis/Young underexposed look).

**B. Auto exposure clamped:** Min EV100 = Max EV100 = target.

**Matching the key to the camera:** the incident key gives EV100 ≈ log2(E/2.5). Make it equal the camera EV100 and an 18% grey card reads correctly. Example: 118 lux key ↔ EV 5.56 ↔ T2.8/ISO 800/1/48, the same values as the real-world T-stop table in `photometry.md`.

**Calibration props** (hide them for final renders):
- A grey card plane with BaseColor 0.18 (linear), Roughness 1, Specular 0.5. Use it to check that the key reads as intended and to compare ratios: put the card at the face, facing each light.
- A white card (0.9) and a black card (0.03) to check clipping and black levels.
- A chrome ball and a grey ball to check light direction and catchlights, and to match a plate (`compositing-2_5d.md`).
- Use the Pixel Inspector or the HDR/exposure visualisation to read values, and compare stops between the key side and the fill side.

## 4. Light-by-light mapping

| Real unit | UE light | Key settings |
|---|---|---|
| Soft box / 4x4 frame / book light / LED panel | **RectLight** | Source Width/Height = real size (4x4 ft = 122 cm; 8x8 = 244 cm; 1x2 panel = 30x60). Barn Door Angle/Length to cut spill (the grid/egg-crate equivalent). Temperature on. Source Texture for a shaped catchlight |
| Fresnel / LED Fresnel | **SpotLight** | Outer Cone = beam angle (flood ~55°, spot ~11°); Inner Cone ~70-80% of outer for a soft field; Source Radius 5-15 cm (lens size) for a slightly soft edge |
| Profile / ellipsoidal (news key at distance) | SpotLight | narrow cone; IES profile if available; Source Radius small |
| Bare bulb practical | **PointLight** inside the shade + emissive shade material | Lumen units (e.g. 800 lm), 2,700K; Source Radius = bulb radius; a separate low emissive on the shade for its look |
| Tube (Astera/Titan, fluorescent) | PointLight with **Source Length** = tube length, or a thin RectLight | |
| Sun / moon | **DirectionalLight** | lux; Source Angle 0.53° for the sun (bigger = softer shadows) |
| Sky / overcast / window ambient | **SkyLight** (+ SkyAtmosphere or HDRI) | cd/m², Real Time Capture or a captured cubemap |
| Bounce / ultrabounce | RectLight facing the subject at the bounce position (a "fake bounce"), Specular ≈ 0 | or a real white plane and Lumen GI (slower to converge, noisier) |
| Negative fill (black solid) | a black plane (BaseColor ≈ 0.02) near the subject, hidden from camera | Visible off / not rendered in the main pass, **Cast Hidden Shadow = On**, **Affect Indirect Lighting While Hidden = On**, so it removes bounce and blocks light without appearing in shot. Check the exact flags for your UE version |
| Flags / cutters / cookies | geometry planes with Cast Hidden Shadow, or a **Light Function** material on Spot/Point/Directional (RectLights don't support light functions in volumetric fog) | |
| LED wall / TV screen | RectLight with a Source Texture (the screen content) + emissive mesh | the texture tints both the light and its reflections |

**Per-light controls that mirror set practice**

| Set practice | UE property |
|---|---|
| "This light is for her only" | **Lighting Channels**: enable Channel 1 on the light *and* the character, disable 0 on the light. Works for direct light on opaque materials only, with Movable/Stationary lights. Bounce from the light can still reach the set through Lumen GI, so reduce Indirect Lighting Intensity on that light |
| "No second catchlight from the fill" | **Specular Scale = 0** on fill and bounce lights |
| "Don't let the key bounce round the room" | Indirect Lighting Intensity 0-0.5 on the key |
| "Haze beams" | Exponential Height Fog + Volumetric Fog, with Volumetric Scattering Intensity per light |
| "Contact shadow under the eyelids / nose" | Contact Shadow Length 0.02-0.1 (screen space) on the key |
| "Hair self-shadowing" | Cast Deep Shadow on the key and the back light for Groom hair |
| "Cheap character-only shadows" | Cast Shadows only from components marked cinematic (bCastCinematicShadows); dynamic shadow maps only |
| Ray-traced vs shadow-map shadows | per light Cast Ray Traced Shadows; RT shadows soften correctly with source size |
| Colour temperature | Use Temperature + Temperature (K); camera/post White Balance Temp to the scene's chosen WB (e.g. 3,200 or 5,600) |
| Gels | shift the light Temperature by the mired amount (`photometry.md`), or use Light Color for green/magenta tint |

## 5. Converting a plot (worked example: doc interview, short-side key)

Subject seated, eye height ≈ 120 cm. Camera EV100 5.55 (T2.8, 1/48, ISO 800), WB 5,600K.

| Unit | UE light | Position from the face | Size | Intensity (start, then verify on the grey card) | Notes |
|---|---|---|---|---|---|
| Key (4x4) | RectLight | 150 cm, 55° to the far side of the eyeline, +30° up → about z = 195 cm | 122 x 122 | target ~118 lux at the face → ≈ 265 cd (I = E·d²; near-field, so adjust by reading) | Barn doors 45°, Temp 5,600 |
| Negative fill | black plane 120x120 | 80 cm, camera side | | | hidden-shadow flags |
| Kicker | RectLight 30x60 | 200 cm, 140°, head height | | ~30-60 lux at the cheek → 120-240 cd | Specular on, Temp 5,000 |
| Practical | PointLight 800 lm in a lamp shade | background 3 m | | | 2,700K, dimmer to taste |
| Ambient | SkyLight low, or a RectLight bounce | | | sets the ratio near 4:1 | Specular 0 |

Then measure: grey card at the face toward the key versus toward the camera side. That should be about 2 stops (4:1) different.

**Multi-camera news desk in UE:** build all three Cine Cameras first. Place each anchor's key RectLight (100x50 cm panel, 15-25° off the centre camera, toward that anchor's single camera, +35° up, 300-500 cm away), add a big soft fill RectLight at the centre camera (Specular 0), a backlight SpotLight per anchor (45-60° elevation), and a background on its own lighting channel. Check every camera with **camera cuts in Sequencer** before you call it lit.

## 6. Night and day presets (starting points, exposure locked)

| Scene | Exposure EV100 | Sun/Moon (Directional) | Sky | Notes |
|---|---|---|---|---|
| Sunny exterior | 14.5-15.3 | 100,000 lux, 5,600K, Source Angle 0.53° | calibrated to give 3-4 stops of shadow | sunny 16 |
| Overcast | 11-12 | off or low; sky dominant | high | soft, top-heavy, add a negative fill on one side |
| Day interior, window key | 7-9 | sun through the window | sky through the window | interior skin at about EV 7-8; window 2-4 stops over |
| Studio / news | 8-8.5 | — | — | key 500-860 lux |
| Night exterior (cinematic) | 2-5 | "movie moon" 5-30 lux, ½ CTB look (≈ 4,300K on a 3,200 WB) | very low, blue | real moonlight (~0.2 lux) needs EV ≈ −3.6, which is noisy and unreadable, so fake it like a film set does |
| Firelight | 3-5 | — | — | PointLights at 1,800-2,000K with a flicker curve ±0.5 stop |

## 7. Lumen vs path tracer

| | Lumen | Path tracer |
|---|---|---|
| Use for | interactive lighting, Sequencer previews, real-time output | final frames, and as the **reference** to validate a Lumen frame |
| Strengths | fast; correct-enough GI and reflections; supports channels and most tricks | physically correct soft shadows, area lights, GI, multiple bounces, translucency |
| Caveats | small, very bright emissives give noisy GI, so use real lights for keys. Bounce can leak through thin walls. Screen traces miss off-screen bounce | slow. Some rasterizer-only tricks (contact shadows, cinematic-shadow-only flags, some channel behaviour, hidden-shadow cheats) may behave differently. **Verify each one in your version** |
| Practice | build the plot in Lumen → render one PT frame per setup → compare the grey card stops → adjust → final in MRQ with high-quality Lumen settings or PT | |

## 8. Common UE lighting failures and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Changing a light changes nothing / everything | auto exposure on | lock exposure (§3) |
| Faces look "CG flat" | key too frontal, fill too high, everything at 6,500K | short-side key, Specular 0 on fill, negative fill, warm/cool split |
| Dead eyes | no catchlight / top light | low-level RectLight near the lens with specular on, or a Source Texture on the key |
| Plastic skin | specular from every light; no SSS | Specular 0 on the fills; check skin SSS (ue-materials-rendering) |
| Character "floats" | no contact shadow / AO | VSM + contact shadow length; check Lumen/AO; add a shadow-only light |
| Light leaks onto the set from the character light | Lighting Channel bounce through GI | lower Indirect Lighting Intensity on that light |
| Banding on a soft gradient wall | 8-bit output / heavy grade | MRQ EXR output, grain, or a dither in the grade |
