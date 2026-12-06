---
name: lighting-design
description: Design and QC real-world production lighting with numbers, the way gaffers and DPs actually do it, then carry it into Unreal Engine 5 and 2.5D compositing. Covers key/fill/back/kicker/rim placement (angles, heights, distances), contrast ratios by genre (news ~2:1, drama 4:1-8:1, noir 8:1+), colour temperature and gels (3200K/5600K, CTO/CTB, plus/minus green, mireds), soft vs hard (source size vs distance), negative fill, bounce, book light, top light, background separation, catchlights, skin exposure (IRE/%, false colour), broadcast light levels (lux/foot-candles), multi-camera news desks, talk shows, two-camera interviews (short-side key), daylight interiors (window key), night exteriors, product/commercial tabletop, LED walls and virtual production, plus UE5 light units (candela/lux/EV100), RectLight source size, barn doors, lighting channels, Lumen vs path tracer, and compositing light wrap/contact shadows. Use when someone says "light this scene", "lighting plot", "lighting diagram", "key light", "three-point lighting", "make it look cinematic/moody/noir", "news set lighting", "interview lighting", "talk show lighting", "match the plate lighting", "light my MetaHuman", "UE5 lighting looks fake/flat/CG", "what lux/EV should I use", "virtual production lighting", or reviews a frame for lighting problems.
---

# Lighting design

Lighting is a set of decisions made in a fixed order: **story/motivation, then contrast ratio, then source size, then direction, then colour, then level.** Exposure comes last. Gaffers measure, they don't guess: an incident meter for ratios, a waveform or false colour for skin, a colour meter for mixed sources. This skill gives you those numbers and the order to use them in, and it works for real sets, Unreal Engine 5 and 2.5D composites.

Reference files (load when the task needs depth):

| File | Load when |
|---|---|
| `references/genre-plots.md` | You need a plot: news desk (3-camera), talk show, two-camera interview, dialogue scene, noir, documentary, daylight interior, night exterior, product tabletop |
| `references/photometry.md` | Exact numbers: inverse square, lux/fc and T-stop tables, gels and mireds, practical colour temperatures, TLCI, skin levels, broadcast levels |
| `references/dp-methods.md` | "Light it like Deakins / Willis / Lubezki / Storaro / Bradford Young / van Hoytema", or TV lighting-director practice |
| `references/virtual-production.md` | LED volumes, ICVFX, wall brightness, moiré, interactive light |
| `references/unreal-mapping.md` | Rebuilding any plot in UE5: units, EV100, RectLight sizes, barn doors, channels, shadows, Lumen vs path tracer |
| `references/compositing-2_5d.md` | Putting CG or keyed talent into a plate: key direction/colour match, light wrap, contact shadows, reflections |
| `references/sources.md` | Citations. Every number in this skill is traceable here |

Related skills: **cinematic-director** (blocking and shot list come first, since lighting follows them), **camera-operation** (camera positions in multi-cam), **cinematic-camera** (lens, T-stop, shutter, DoF), **set-design** (practicals, windows, backing, surface reflectance), **on-camera-performance** (marks, eyelines, finding the key), **color-grade** (matching and LUTs after the fact), **ue-materials-rendering** (skin SSS, exposure and post-process in UE), **ue-sequencer-cinematics** (animating lights and cine cameras).

---

## 1. Procedure (do it in this order)

1. **Read the scene.** Get the genre, time of day, location, story beat and emotional temperature. Get the camera plan too: how many cameras, where they sit, the widest shot and every reverse. A plot that works for one camera often fails on the reverse. Ask for the shot list (cinematic-director) and the camera positions (camera-operation) before you design anything.
2. **Choose the motivation.** Name the source the audience believes in: a window, a practical lamp, the sun, the moon, a monitor, firelight, or "the studio" (news and talk shows are allowed to be unmotivated). Every major light must answer "where is this coming from?" Unmotivated fill is fine as long as it's invisible.
3. **Set the contrast ratio from the genre** (table 2.1). This single number does most of the work of setting the mood.
4. **Pick the source size and quality** from table 2.3. Soft for flattery and naturalism, hard for sun, noir and graphic looks.
5. **Place the key.** Default to the **short side**: key the side of the face turned *away* from camera. Only flat-genre work (news, beauty, some comedy) keys from near the lens axis.
6. **Shape it.** Control the fill with **negative fill** before you add any. Then add back, kicker or rim for separation, and flag spill off the background.
7. **Light the background as a separate layer.** Set its level relative to the face (table 2.2). Never light the background with spill from the key.
8. **Set the colour.** Pick the white balance, then gel or tune each source to tell the story (warm practicals against a cool ambient, for example). Correct green spikes from LEDs and fluorescents.
9. **Set the level.** Choose the T-stop for depth of field, read the incident key level from the T-stop table (`photometry.md`), and put skin on target (2.4).
10. **Check every camera.** Look at every angle, every mark and every eyeline, and run the QC checklist (section 6).

---

## 2. Core numbers

### 2.1 Contrast (lighting) ratio by genre

The ratio is **(key + fill) : fill**, measured with an incident meter at the face, dome pointed at each source. In stops: 2:1 = 1 stop, 3:1 ≈ 1.6, 4:1 = 2, 8:1 = 3, 16:1 = 4.

| Genre / use | Ratio | Stops key-to-fill side | Notes |
|---|---|---|---|
| TV news, weather, sport desk | **1.5:1-2:1** | 0.5-1 | Shoots from several angles, must cut seamlessly and be "trustworthy" |
| Talk show / entertainment | 2:1-3:1 | 1-1.6 | Host a touch hotter than guests; audience 1-2 stops under |
| Corporate / explainer interview | 2:1-3:1 | 1-1.6 | |
| Documentary interview | 3:1-4:1 | 1.6-2 | Short-side key, negative fill on the camera side |
| Commercial beauty / product talent | 2:1-3:1 | 1-1.6 | Very large sources, frontal |
| Comedy (single-camera) | 2:1-4:1 | 1-2 | |
| Drama | **4:1-8:1** | 2-3 | Sets the mood scene by scene |
| Thriller / horror / noir | 8:1-16:1+ | 3-4+ | Shadow side may go to black with no fill at all |

### 2.2 Separation and background levels (relative to the key-side skin reading)

| Element | News / talk show | Interview / doc | Drama | Noir / night |
|---|---|---|---|---|
| Backlight / hair | 0.75-1.5x key (dark hair needs more, blond/grey hair less) | 0.5-1x | as motivated, often 0-1x | rim from a practical or the moon, often brighter than the key |
| Background wall / set | −0.5 to −1.5 stops | −1 to −2 | −1 to −3 | pools of light, −3 stops or more between them |
| Talent-to-background distance | ≥ 1 m (VLS minimum ~3 ft); 2-3 m preferred | 2-4 m | as blocked | |
| Separation methods | Use at least **one**, ideally two: brightness (≥ 1 stop), hue (warm against cool), backlight, depth/defocus | | | |

### 2.3 Source size, softness and distance

- Softness depends on the source's **apparent size as the subject sees it**, not on the fixture. Doubling the distance halves the apparent size, makes the light harder and costs 2 stops.
- **Source size ≥ the source-to-subject distance** gives very soft, wrapping light: a 4x4 ft frame at 4 ft, or an 8x8 at 6-8 ft.
- **Source size about ½ the distance** gives soft light with a defined shadow edge. This is the usual drama key.
- **Source size ≤ 1/10 the distance** gives hard light: a bare Fresnel, an HMI par, the sun, the moon.
- The inverse square law holds when the distance is at least about 5x the source's largest dimension. Closer than that, a large soft source falls off more slowly. That's why a close, large soft key gives an even level across moving talent.
- **Falloff as a tool:** pull a soft source *in* to darken the background through falloff, or push a hard source *back* (and go bigger) so the light stays even across a walk.

### 2.4 Exposure for skin (light skin about +1 stop over 18% grey; adjust by skin tone)

| Reading | 18% grey | Light skin | Medium skin | Deep skin | Specular / white |
|---|---|---|---|---|---|
| Rec.709 waveform (%/IRE) | ~41-45% | **~60-70%** | ~50-60% | ~35-50% (keep texture and sheen, don't lift to "medium") | whites ≤ 90-95%; luma ≤ 100% (EBU R 103 tolerates −1/+103%) |
| ARRI LogC3 (EI 800) | 38.4% | ~45-50% | | | |
| ARRI false colour | green = 18% grey | pink ≈ +1 stop (light-skin reference) | | | |
| Stops vs grey | 0 | +1 (≈ 36% reflectance) | +0.5 | −0.5 to −1 | |

**Rule:** expose for the face on the key side, then judge the shadow side by the ratio, not by the waveform. Rich, deep skin needs **less light and more shine control** (Bradford Young bounces and underexposes to deepen skin rather than flatten it). Don't fix it by adding fill.

### 2.5 Placement (angles measured from the camera-to-subject axis; heights relative to the eyes)

| Light | Horizontal | Vertical | Typical distance / source | Purpose |
|---|---|---|---|---|
| **Key** (standard drama) | 30-45° | 30-45° above the eyes | soft 1-2 m (4x4 or 1.2 m octa); hard 3-6 m | modelling, Rembrandt or loop shadow |
| **Key** (news / beauty) | 10-30° | 25-40° | grid 3-6 m; profile spots 6-10 m+ for wide shots | flat, flattering, works for several cameras |
| **Short-side key** (interview) | 45-75° on the far side of the eyeline | 20-35° | 1-2 m soft | shadow side faces the lens, giving shape |
| **Fill** | 0-15° near the lens, opposite the key | at lens height to slightly above | bounce or a large diffused source | sets the ratio; under-fill rather than over-fill |
| **Back / hair** | ~180° (behind, opposite camera) | 45-60° (TV grid up to ~70°) | | separation; below ~30° flares the lens, too steep hits the nose tip |
| **Kicker** | 120-160° (behind and to the side) | head height to +20° | | edge on the cheek/jaw, usually on the shadow side |
| **Rim** | 150-180° | 0-30° | | silhouette edge; noir and night |
| **Top light** | overhead | 75-90° | space lights, overhead soft box, book light from above | Willis/Deakins mood, ambient for a whole room |
| **Eye light** | on the lens axis | at lens height | small soft source or a ring | one catchlight at 10-11 or 1-2 o'clock; kill doubles |
| **Background** | separate fixtures | | | wash, cookie (cucoloris), slash, gradient, practicals |

**Glasses:** move the key higher (40-50°) and/or wider, or tilt the frames down 2-3°. A reflection appears whenever the angle of incidence equals the angle of reflection toward the lens.

### 2.6 Colour temperature and gels (mired = 1,000,000 / K)

| Source | K | | Gel / correction | Mired shift | Effect |
|---|---|---|---|---|---|
| Candle / fire | 1,800-1,900 | | Full CTO (Lee 204) | +159 | 5,600 → ~3,200 |
| HPS sodium streetlight | ~2,000-2,100 (green spike) | | ½ CTO (205) | +81 | 5,600 → ~3,800 |
| Household bulb / warm LED | 2,700 | | ¼ CTO (206) | +42 | 5,600 → ~4,600 |
| Tungsten studio | 3,200 | | Full CTB (201) | −137 | 3,200 → ~5,700 (−1.5 stops of light) |
| Moonlight convention | 4,000-4,300 WB or ½ CTB | | ½ CTB (202) | −78 | 3,200 → ~4,300 |
| Sun at midday / HMI / daylight LED | 5,500-5,600 | | ¼ CTB (203) | −35 | 3,200 → ~3,600 |
| Overcast | 6,500-7,500 | | Plus/Minus Green (full, ½, ¼, ⅛) | G/M axis | match fluorescents / remove an LED green spike |
| Open shade / north sky | 8,000-10,000+ | | ND 0.3 / 0.6 / 0.9 | 1 / 2 / 3 stops | windows and practicals |

**Rules:** (1) Pick one white balance and let the other sources depart from it **on purpose**. A ½ to full CTO difference reads as "warm practical", a ½ CTB difference reads as "cool ambient". (2) LED fixtures: set CCT *and* G/M tint to the scene and check TLCI. Use TLCI ≥ 90 for keys on skin. (3) Mixed daylight and tungsten in one frame is fine if it's motivated and the skin key is the corrected one.

### 2.7 Broadcast and set light levels

| Context | Incident on talent |
|---|---|
| Modern HD/4K news or TV studio | **45-80 fc ≈ 500-860 lux** (TV Technology; CHCH 4K studio specified 60-80 fc) |
| Small or educational studio guidance | 400-600 lux |
| Early-1970s tube cameras | ~300 fc |
| Cinema camera, ISO 800, 1/48, T2.8 | ~120 lux (~11 fc) |
| Cinema camera, ISO 800, 1/48, T4 | ~240 lux (~22 fc) |
| Daylight exteriors | 10,000-100,000+ lux, so ND is mandatory |

Formula: **E(lux) ≈ 250 · N² / (t · ISO)**. The classic check is 100 fc at ISO 100, 1/48 ≈ T2.8. Full tables are in `photometry.md`.

---

## 3. Decision rules

- **Where's the camera?** If the camera sees the lit side of the face, the image is flat. Rotate the key to the far side of the eyeline (short-side) before you change any intensities.
- **Multi-camera (news/talk):** each presenter's key must sit *between* the cameras that shoot them, so the nose shadow never crosses the cheek on any angle. Use a broad, near-frontal soft key, keep the ratio ≤ 2:1, and backlight everyone. In two-shots, **cross-key**: the person on the left is keyed from right of centre and vice versa (`genre-plots.md`).
- **Wide shots with no room for a soft key** (key throw over ~6 m): switch to profile/ellipsoidal spots with frost and accept harder light (NewscastStudio). Within about 3 m, soft panels work.
- **Looks too flat?** Remove fill first and add negative fill. Then move the key wider. Only then drop the key's level.
- **Looks too contrasty?** Add bounce or a book light near the lens (it's invisible) before raising a hard fill.
- **The subject merges with the background?** Do one of: drop the background 1 stop, add a back/kicker, change the background hue, or increase the distance.
- **Practicals in frame** should read +1 to +2.5 stops over grey on the shade or bulb, with detail held in the shade. Put them on dimmers. Their output on faces is "help" only, so the real key matches their direction and colour.
- **Windows in frame:** the exterior should be 2-4 stops over the interior key for a natural look. ND the glass (0.6-0.9) or raise the interior level. Beyond +4 stops it will clip; that's acceptable only if it's the look.
- **Day interiors:** the window *is* the key. Put the subject 45-90° to it and shoot into the shadow side. Recreate the window with a large source outside (an 18K HMI or a large LED through diffusion) for continuity across the day.
- **Night exteriors:** backlight everything, light the background in pools, and wet the ground for specular reflections. Use a high, hard, cool "moon" source from a condor. Practicals carry the warm colour.
- **Top light** gives eyes with no catchlight. Use it only on purpose (menace, mystery, Willis). If eyes are needed, add a tiny on-axis eye light or a low bounce.
- **Talent can't hold a mark** (documentary/run-and-gun): use one big soft source placed high and wide plus negative fill. It forgives ±0.5 m.
- **Glass, chrome, bottles (product):** you light the *reflection*, not the object. Use large gradient or strip sources at the angles that reflect into the lens (bright-field/dark-field edges). See `genre-plots.md`.
- **Green screen:** light the screen to an even level (±⅓ stop) that's 0 to −½ stop relative to the key. Keep talent ≥ 2-3 m from it. Add a backlight to fight spill. Match the key direction and colour of the background plate you'll comp into (`compositing-2_5d.md`).
- **LED wall:** the wall is the ambient light and the reflections, but it can't make a hard parallel sun. Add a real fixture for the sun, flag spill off the wall and match colour with broad-spectrum fixtures (`virtual-production.md`).

---

## 4. Signature recipes (summary; full plots in `genre-plots.md`)

| Recipe | Key | Fill | Separation | Ratio | Colour |
|---|---|---|---|---|---|
| News anchor (3 cameras) | large soft panel, 15-25° off the centre camera, 30-40° high | soft front fill near camera 1 | backlight ~1x, background −1 stop | 2:1 | 5,600K (or 3,200K) uniform, TLCI ≥ 90 |
| Talk show | soft front keys per position, cross-keyed | ambient soft grid | strong backlights, coloured cyc/LED background | 2:1-3:1 | neutral faces, saturated background |
| Doc interview (A/B cams) | 4x4 or 1.2 m octa, short side, 45-60°, 1.2-1.8 m away | negative fill (black floppy) on the camera side | kicker on the shadow side, practical in background | 3:1-4:1 | key neutral, practical warm (+½ CTO) |
| Drama dialogue | motivated by window/practical, short-side on each single | bounce only | edge from the practical side | 4:1-8:1 | scene-dependent |
| Noir | hard, high, from the side or top, through a cookie or blinds | none | hard rim, smoke/haze | 8:1-16:1 | cool ambient, single warm practical |
| Product hero | overhead soft box + strip lights at 120-160° | white cards | gradient background | 2:1-4:1 | 5,600K, high-CRI/TLCI |

---

## 5. Carrying a plot into UE5 and compositing (summary)

- **Units.** Point/Spot/Rect lights use **candela** (1,000 cd = 1,000 lux at 1 m). Directional lights use **lux**. Sky Light uses **cd/m²**. Exposure is in **EV100**. Convert a real fixture with I(cd) = E(lux) × d²(m²). Example: an ARRI 1K Fresnel on flood gives 2,028 lux at 3 m ≈ **18,250 cd**.
- **Exposure.** Lock it. Either set Metering Mode to Manual with physical camera exposure (ISO / shutter / aperture on the Cine Camera), or set Auto Exposure Min EV100 = Max EV100. Incident EV100 ≈ log2(E_lux / 2.5): 600 lux ≈ EV 7.9, 100,000 lux sun ≈ EV 15.3.
- **Softness = Source Width/Height** (RectLight) or **Source Radius** (Spot/Point). Size them to the real frame (4x4 ft = 122 cm). Barn Door Angle/Length cuts spill.
- **Character-only light = Lighting Channel 1** on both the light and the character, with channel 0 off on the light. This works for direct light on opaque materials only; bounce still leaks through Lumen.
- **Fill lights: Specular Scale ≈ 0** so they don't create a second catchlight. The key keeps its specular.
- **Lumen** for interactive work and **path tracer** as the ground-truth reference. Validate ratios in the path tracer before final.
- **Compositing:** match the plate's key azimuth/elevation and colour, add light wrap (background bleeding onto the subject's edges), add a contact shadow (a dark core and a soft penumbra), and match black level and grain.

Full recipes are in `unreal-mapping.md` and `compositing-2_5d.md`.

---

## 6. QC checklist (run on every camera angle and every mark)

**Motivation and story**
- [ ] Every visible light direction has a believable source, or the genre allows "studio" light.
- [ ] The key direction and colour stay consistent across the coverage (singles, reverses, wide) for the same scene and time.

**Ratio and shape**
- [ ] Measured key:fill matches the genre target (2.1) within about ⅓ stop.
- [ ] The key is on the short side, unless the genre is news/beauty/comedy-flat.
- [ ] The nose shadow doesn't cross the cheek line into the lip (except deliberate split/noir), on **every** camera.
- [ ] There are no double nose shadows. If there are, remove one source or diffuse/merge them.

**Separation**
- [ ] The subject separates from the background by ≥ 1 method (2.2); hair and shoulders don't merge with dark sets.
- [ ] Background level is in range; there's no key spill on the back wall and no talent shadow on the set (news: talent ≥ 1-2 m from the set).

**Eyes and skin**
- [ ] One catchlight per eye, in the upper quadrant. No doubles from fill. Glasses glare is gone.
- [ ] Skin is on target (2.4). There's texture on deep skin, no clipped forehead or nose highlights, and shine is controlled (powder or a wider source).
- [ ] TLCI ≥ 90 on the keys, no green/magenta shift between cameras, and the same CCT and tint on matching fixtures.

**Colour**
- [ ] White balance is chosen; warm/cool departures are intentional and consistent.
- [ ] Practicals and windows sit in range (practicals +1 to +2.5 stops, windows +2 to +4 stops), on dimmers or ND.

**Technical**
- [ ] Broadcast: luma 0-100%, levels match across all cameras (vectorscope skin line), no flicker at the shooting frame rate and shutter (check LED PWM, HMI ballast, monitors).
- [ ] No lens flares from back/rim lights unless intended. Flag at ≥ 30° elevation or use a matte box.
- [ ] Monitor/LED wall in frame: moiré checked at the shooting focus distance; scan rate synced to the shutter.

**CG / composite**
- [ ] Exposure is locked (EV100). The grey card material (BaseColor 0.18) reads consistently across shots.
- [ ] The CG key matches the plate (azimuth ±10°, elevation ±10°, colour within about ¼ CTO/CTB).
- [ ] Contact shadows, light wrap, black levels, grain and reflection of the subject on glossy floors are all present.
- [ ] The path tracer reference matches the Lumen frame for the ratio within about ½ stop.

---

## 7. What not to do (common failures)

- Using the "three-point lighting" template on every shot. Real DPs start from motivation and *subtract*; three-point is a teaching diagram.
- Frontal fill to "see everything". It flattens faces and kills the short-side shape. Use a bounce or negative fill instead.
- Lighting the background with the key. You lose control of both.
- Raising exposure to "fix" deep skin. It greys the blacks and looks chalky. Light the skin itself and control shine.
- Mixing LED fixtures from different manufacturers without matching tint. The skin goes green or magenta on cuts.
- Treating UE light intensity as "brightness sliders" with auto exposure on. Lock the exposure first, then light with real numbers.
- In composites, keeping the CG key the "nice" direction instead of the plate's direction. The audience reads the mismatch instantly.
