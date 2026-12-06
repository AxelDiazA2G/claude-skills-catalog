# Lighting for compositing and 2.5D (plates, keyed talent, CG inserts)

Before anyone compares edges, the eye checks that the light agrees: direction, softness, colour, black level and contact. Work in scene-linear (EXR) wherever possible. See **color-grade** for matching LUTs and **cinematic-camera** for grain and lens.

## 1. Read the plate (before lighting the foreground)

| Read | How | Record |
|---|---|---|
| Key azimuth/elevation | shadow direction and length on the ground (elevation = atan(object height / shadow length)); highlights on spheres, faces and cars; a chrome ball if shot | angle ±10° |
| Key softness | shadow edge: sharp = sun/small source; a penumbra that widens with distance = large source | source angle (sun 0.5°, overcast 180°) |
| Key colour | sample a neutral surface in direct light | CCT/tint or RGB ratio |
| Fill/ambient colour | sample a neutral in shadow (sky-blue shadows outdoors) | |
| Ratio | the same neutral surface in light versus shadow | stops |
| Black level and haze | darkest pixel per depth band; atmospheric lift with distance | per depth |
| Grain/noise, lens | per channel, blur and chromatic aberration at the edges | |

For a live-action foreground shot on green screen, **light talent to the plate's numbers**: same key side and elevation, same softness, same ratio, and fill colour equal to the plate's shadow colour (often ¼-½ CTB outdoors). Keep the screen even and 0 to −½ stop relative to the key. Talent ≥ 2-3 m from the screen, with a backlight to neutralise spill.

## 2. Integrating the foreground

| Technique | What it does | Typical settings (1080p; scale for 4K) |
|---|---|---|
| **Light wrap** | the background bleeds onto the foreground's edges, as real light wraps a subject against a bright background | blur the BG 10-40 px, mask to the inside edge of the matte 3-15 px, add/screen at 10-40%; stronger against a bright BG or backlight |
| **Edge/rim match** | if the plate has a backlight (sun behind), add a matching rim to CG/talent | colour = plate highlight colour |
| **Contact shadow** | grounds the object | two layers: a dark **core** (occlusion) at the contact, 1-5 px, 70-90% density; a soft **cast** shadow in the plate's direction, with density = the plate's shadow density and the penumbra widening with distance |
| **Shadow colour** | shadows aren't black; they carry the fill/sky colour | multiply with the plate's shadow RGB, not grey |
| **Reflections** | glossy floors, glass and cars must reflect the subject; the subject reflects the environment | flipped and blurred subject on the floor with a Fresnel falloff; env map/HDRI from the plate for CG |
| **Bounce/spill** | coloured ground or walls tint the subject's underside | soft gradient of the ground colour at 5-15% on the lower body |
| **Atmosphere** | match the haze/black lift at the subject's depth | add a lift and desaturate according to the depth band |
| **Black and white points** | the foreground's darkest and brightest must match the plate at the same depth | levels per channel |
| **Grain and lens** | identical noise and softness | re-grain after the comp; match blur and CA |

## 3. CG character in a plate (UE or DCC)

1. Build the light from the plate read: a Directional (or Rect for interiors) at the measured azimuth/elevation, Source Angle matching the softness, Temperature/colour from the sampled key; Sky/HDRI from the plate for fill and reflections.
2. Lock exposure so that a grey card in the CG reads the same as a grey card or neutral in the plate.
3. Render passes: beauty, shadow-catcher (shadow only on a holdout ground plane), AO/contact, reflection-catcher, and a matte.
4. Composite the shadow pass with **multiply** at the plate's shadow RGB. Composite the reflection with screen/add over the floor and a Fresnel mask.
5. Add light wrap, grain and lens effects. Check that the ratio on the character equals the ratio on plate surfaces at a similar angle.

## 4. 2.5D (cards and projections)

- Projected plates keep their baked lighting. Any element added must follow the **baked** key direction, so don't relight the plate inconsistently.
- If you move the camera on a 2.5D projection, specular highlights on the plate don't move (they're baked). Limit parallax moves on glossy surfaces, or paint the speculars out and re-add them as CG.
- A relight on cards (normals from depth) is acceptable within about ±15° of the original key. Beyond that it reads as fake.

## 5. QC

- [ ] Key azimuth/elevation within ±10° of the plate; softness matches the shadow edges.
- [ ] Key colour within about ¼ CTO/CTB; shadow fill colour matches.
- [ ] Contact core + cast shadow present; shadow density matches plate shadows.
- [ ] Light wrap visible against bright BG areas; no dark matte halo.
- [ ] Reflections on glossy surfaces; black levels and atmosphere match at that depth.
- [ ] Grain, blur and CA matched; no edge chatter over time.
