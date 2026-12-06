# MetaHuman realism (UE 5.8)

A MetaHuman out of Creator is already a very good digital human; most "uncanny" results come from (a) running at lower LOD / streamed textures, (b) wrong lighting on skin and eyes, (c) cards hair, (d) lifeless motion. Performance and micro-motion live in **on-camera-performance**; this file covers rendering.

## 1. LOD and texture fidelity (always LOD0 for anything closer than a full shot)

| Item | Setting |
|---|---|
| Face/body LOD | MetaHuman Blueprint `LODSync` component: Forced LOD = 0 (verify name in 5.8 assembled BP); or MRQ cvar `r.ForceLOD 0` |
| Groom LOD | Groom component LOD Forced = 0 / Groom asset LOD 0 = Strands |
| Skeletal mesh bias | `r.SkeletalMeshLODBias -10` in MRQ cvars |
| Assembly quality | Cinematic / highest (Creator assembly options); highest texture resolution offered for head (4K-8K; verify options in 5.8) |
| Texture streaming | MRQ Game Overrides: Disable Streaming; or `r.Streaming.FullyLoadUsedTextures 1` |
| Virtual textures | 5.8 MetaHuman Editor disables VT in the editor; assembled MetaHumans still support VT **[5.8 notes]**. For finals prefer non-VT full-res textures if memory allows |
| Memory (32 GB Mac) | 8K head + strands + LOD0 for one hero is fine; for 2-3 characters use 4K heads and cards for background people |

## 2. Skin

- **Shading:** Subsurface Profile (Burley) in legacy; Substrate SSS slab in Substrate projects. Path tracer requires Burley for Subsurface Profile **[Epic]**.
- **Do not** raise Scatter Radius or "Subsurface Color" to soften: it produces waxy, glowing ears and nostrils. Backlit ears should glow red-orange only with a strong backlight.
- **Specular:** keep MetaHuman dual-lobe specular. Oily T-zone (forehead, nose) roughness ~0.3-0.4; cheeks 0.45-0.6. Add a subtle sweat/oil map for hot scenes.
- **Micro detail:** pore normal at LOD0 is essential; never blur it. Check at 100% in a 4K close-up: pores, fine lines, small blemishes, slight redness around nose/eyes, vascular variation.
- **Colour variation:** real faces are redder at nose/cheeks/ears, yellower on forehead, bluer/greener at beard shadow and under-eye. Uniform skin tone is a tell.
- **Makeup:** a light matte powder (roughness up on T-zone) is how real productions get "good skin"; heavy beauty makeup on a CG face reads doubly fake.
- **Exposure:** skin on target (light 60-70%, medium 50-60%, deep 35-50% Rec.709). Under-exposed skin hides detail; over-exposed loses SSS colour.
- **Lighting:** big soft key (RectLight 100-200 cm at 1.5-2.5 m), a little directional texture (key 30-60 deg off axis), negative fill. Flat frontal light destroys pore modelling and makes SSS look like plastic. See lighting-design.

## 3. Wrinkle maps and deformation

- MetaHuman face uses animated wrinkle maps (normal/colour blend masks driven by RigLogic) at the high LODs. Check that brow raise, squint and smile produce forehead lines, crow's feet and nasolabial deepening.
- If wrinkles don't appear: wrong LOD, or Animated Maps disabled in the face material instance/quality setting.
- Body: corrective shapes for shoulders/elbows; clothing should cover worst areas. Neck tendons and the seam between head and body need checking in profile shots.

## 4. Eyes (the #1 uncanny tell)

| Element | Requirement |
|---|---|
| Catchlight | At least one clear specular reflection of a motivated source on the cornea. Lumen reflects RectLights only through their reflection/visible representation: add an emissive card (or rely on Lumen hit-lighting / path tracer) placed where the key is. Light Specular Scale must not be 0 |
| Wetness | Tear line (meniscus) mesh and its material visible at LOD0; slight specular along the lower lid edge |
| Eye occlusion | The occlusion shell darkens the eye corners and under the upper lid; if it is missing, eyes look "stuck on" |
| Refraction/caustics | Eye shading model with cornea refraction (Iris Depth/IOR ~1.33-1.4); caustic highlight on the opposite iris side from the key. Path tracer approximates caustics (`r.PathTracing.ApproximateCaustics 1`) |
| Sclera | Not pure white: sRGB ~200-220, slight pink/red at corners, subtle veins; brighter at centre, darker toward lids |
| Iris | Detailed, with limbal ring; pupil size motivated by light level (2-4 mm bright, 5-8 mm dark) |
| Focus | Focus plane on the near eye in close-ups |
| Motion | Saccades (fast 20-50 ms jumps), blinks every 2-10 s, vergence on near objects, lids follow vertical gaze |

## 5. Hair, brows, lashes, peach fuzz

| Asset | Final | Draft / crowd |
|---|---|---|
| Scalp hair | Strands (Groom), LOD0 | Cards (LOD 1-3) or meshes |
| Brows / lashes | Strands | Cards |
| Beard/stubble | Strands; stubble also as a texture layer | texture |
| Peach fuzz (vellus) | Peach fuzz groom on at LOD0; visible only with rim/back light, which is exactly when its absence reads as CG | off |
| Flyaways | Add 1-3% stray strands, baby hairs at hairline | |

Strand quality cvars (verify): `r.HairStrands.Visibility.MSAA.SamplePerPixel 8`, `r.HairStrands.DeepShadow.SuperSampling 1`, voxelization on for hair self-shadow under Lumen. Use MRQ temporal samples >= 8 to remove strand aliasing and shimmer.

Path tracer: hair strands supported but experimental; heavy grooms can time out GPU; lower `r.PathTracing.HairStrands.RaytracingProceduralSplits` to 1-2 **[Epic]**.

**Mac/Metal:** strands require M2 or newer and SM6 enabled; M1 cannot render strands **[MetaHuman hardware docs]**. Older Mac reports of invisible grooms are usually SM5 / M1 / Groom plugin disabled. On M4: enable SM6, restart, recompile shaders; if strands still fail, force card LODs and add flyaway strands only on the hero.

Hair realism: root-to-tip colour/roughness variation, slight frizz, clumping variation, and a dual specular (primary white, secondary tinted). Avoid perfectly combed symmetric hair.

## 6. Teeth, tongue, mouth

- Teeth off-white to ivory (sRGB ~210-230), translucent edges, wet specular, darker toward gums and back teeth (mouth interior AO). Glowing white teeth in a dark mouth = CG.
- Saliva/wet lips: lower lip roughness 0.2-0.35 with a subtle wet highlight.

## 7. Lighting MetaHumans quickly (Creator 5.8)

- MetaHuman Creator 5.8 viewport supports Lumen and custom lighting scenarios (skydome hemisphere, PPV, light groups) **[5.8 notes]**. Use it to preview skin under your target lighting before assembly.
- Use a neutral studio HDRI + one soft key for look-dev; then light in the shot with motivated sources.

## 8. MetaHuman realism checklist

1. LOD0 face, body, groom in every close/medium shot.
2. Full-res textures, streaming disabled, wrinkle maps animating.
3. Catchlight present and motivated; tear line and occlusion visible.
4. Strands (or best cards) with flyaways; peach fuzz on in backlit close-ups.
5. Skin not waxy (ears/nose), colour variation present, pores visible.
6. Teeth and sclera not white.
7. Blinks, saccades, breathing, micro head motion present (on-camera-performance).
8. Clothing folds and contact with the body are believable (wardrobe-sources.md).
