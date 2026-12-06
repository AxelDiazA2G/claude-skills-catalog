---
name: cinematic-camera
description: Make code-rendered video look shot on a real camera rather than animated. Covers physical virtual cameras (focal length, 36 mm filmback, field of view, parallax from depth layers), real camera moves with numbers (dolly, truck, pedestal, crane, arc, push-in, handheld), depth of field from the circle-of-confusion formula and rack focus, 180° shutter motion blur from sub-frames, and the finishing chain (grade/LUT, halation, vignette, grain, encode). Renderer-neutral: fframes, HyperFrames/HTML seek(t), Three.js, or post-processing Unreal/AI footage with ffmpeg. Use whenever a video should feel cinematic, filmic, "real camera", "shot on film", or when the user complains output looks like flat motion graphics. Pair with cinematic-director for shot lists and with color-grade for measured LUTs.
---

# Cinematic camera

Motion graphics move *things*. Cinema moves *the camera* through a space with depth, through a lens with a focal length, focus and shutter. Then it grades the image. If a shot has no depth, no lens and no shutter, it will read as animation however polished it is.

Reference implementation (fframes, brand-neutral, renders two brands from one template):
`~/A2G-Growth/studio/templates/how-to-cinematic/fframes/src/camera.rs` (camera math) and `lib.rs` (three shots). Finishing: `~/A2G-Growth/studio/tools/finish.py` works on any renderer's output.

## 1. Build a space, not a layout

- Put every element at a **depth z in metres**: background plate, midground, the subject, foreground particles or haze, and in-world type. Use at least 3 depth bands.
- Project through a pinhole lens. With focal length `f` (mm), filmback width `S` (36 mm for full frame; Super 35 is 24.89 mm) and output width `Wpx`:
  - `k = f / S × Wpx`
  - screen position: `x_px = Wpx/2 + (X − camX) · k / (Z − camZ)`
  - size: `px_per_m = k / (Z − camZ)`
- Horizontal field of view: `FOV = 2·atan(S / 2f)`. That gives 24 mm ≈ 74°, 35 mm ≈ 54°, 50 mm ≈ 40°, 85 mm ≈ 24°.
- Moving the camera then produces **parallax for free**: near layers move more than far ones. A uniform scale of a flat image (Ken Burns, "zoom") has no parallax and reads as fake. Use it only as a deliberate zoom-lens move, and say so.

## 2. Choose the lens for the shot's purpose

| Shot | Lens | Stop | Why |
| --- | --- | --- | --- |
| Establishing / environment | 24–35 mm | f/2.8–5.6 | Wide view, depth reads, gentle distortion |
| Medium / presenter walk-and-talk | 35–50 mm | f/2–2.8 | Natural perspective |
| Talking head, emotional close-up | 85–100 mm | f/1.4–2 | Compressed background, shallow focus isolates the face |
| Insert / product detail | 50–100 mm macro | f/2.8–4 | Texture without distortion |
| End card / title in space | 50 mm | f/2.8 | Neutral, readable |

Hold one lens per shot. A focal-length change mid-shot is a zoom, a different (and rarer) move.

## 3. Depth of field and rack focus

- Thin-lens blur disc for an object at distance `d` when focused at `s` (all in mm):
  `c = f²/N · |d − s| / (d · (s − f))`, then in pixels `c_px = c / S × Wpx`.
  A Gaussian with `σ ≈ c_px / 2.8` matches it visually; cap σ (≈48 px at 1080p) for cost.
- Hyperfocal distance `H = f²/(N·c₀) + f` (c₀ = 0.03 mm full frame). Focus at H and everything from H/2 to ∞ is sharp. Use this for deep-focus wides.
- Focus distance is **from the lens**: when the camera dollies, keep re-computing `s = Zsubject − camZ` or the subject drifts out of focus.
- Rack focus: move `s` between two subjects over **0.8–1.5 s** with ease-in-out, usually starting 0.3–0.5 s after the motivating beat (a line, a reveal). Blur both the departing and arriving planes with the same formula; don't just fade blur on one layer.
- Particles and haze: group them in depth bands and give each band one blur value. It's cheap and reads right.

## 4. Camera moves, with real numbers

Durations assume 24 fps delivery. Always ease in and out (a quintic smootherstep is a good default). Real grips accelerate and decelerate; linear moves look robotic.

| Move | What changes | Typical amount | Duration |
| --- | --- | --- | --- |
| Push-in / dolly in | camZ toward subject | 0.3–1.0 m (wide), 0.15–0.4 m (85 mm) | whole shot, 4–8 s |
| Truck | camX lateral | 0.1–0.4 m; combine with a dolly for depth | whole shot |
| Pedestal / crane rise | camY | 0.2–0.6 m | 3–6 s |
| Arc | camX + yaw around subject | 5–15° of orbit | 4–8 s |
| Pullback reveal | camZ away | 0.5–2 m | 4–6 s |
| Handheld | low-frequency drift | 4–6 mm x, 3–4 mm y, ±0.2° roll | always on, at 0.3–0.7 strength |

- Combine at most two compatible moves (dolly + truck, push + handheld). A dutch tilt or roll is an exception, not decoration.
- **Handheld is low-frequency.** Sum 2–3 sines with incommensurate frequencies (≈0.5–3.5 Hz) so it never repeats and never jitters frame to frame. Random per-frame noise reads as camera shake from a bad stabiliser. Impact shake is a decaying sine (x/y frequency ratio ≈ 1.31) plus a little noise: `offset = max·trauma²·noise(t)`.
- One idea per shot. Cut rather than chaining moves. Shot length: establishing 3–6 s, dialogue line 3–7 s, reaction 2–5 s.
- Cuts land on whole delivery frames (and, with motion blur, on whole sub-frame groups).

## 5. Shutter and motion blur

- 180° shutter = exposure of half the frame interval (1/48 s at 24 fps). Motion blur is what makes movement feel photographed.
- Renderer-neutral method: **render at N× the delivery fps and average the open-shutter sub-frames.** With N=4 at 24 fps, that's a 96 fps render where each output frame averages its first 2 sub-frames. `finish.py --subframes 4` does this with ffmpeg `tmix` + `select`, and never averages across a cut.
- Choose N by the fastest motion: still or slow means 1–2; under ~20 px/frame means 4; faster means ceil(px/5) up to ~16. Text-heavy shots may need 2× spatial supersampling to stay crisp.
- Never blur across a hard cut. Never add directional blur filters to fake it.

## 6. Finishing chain (order matters)

Apply after rendering, to the whole frame, in this order. `finish.py` implements all of it.

1. **Motion blur** (sub-frame average).
2. **Grade.** A look recipe (`studio/looks/grades/*.json`: eq / colorbalance / curves) and/or a `.cube` LUT via `lut3d=interp=tetrahedral`. Use `color-grade` to measure and fit correction LUTs on real footage before applying a creative look. Use spectral_film_lut (pip `spectral_film_lut`) to author film-stock LUTs offline from Kodak/Fuji data.
3. **Halation.** Isolate highlights (curves threshold ≈0.7), blur (σ≈18 at 1080p), tint warm-red, then screen back at 0.15–0.3 opacity. This is film's red glow around bright edges.
4. **Vignette.** `vignette=angle≈0.35–0.5`, subtle.
5. **Grain.** Fine temporal grain, `noise=alls=5–8:allf=t` at 1080p. Above ~12 it reads as noise. Grain goes last so the grade doesn't smear it.
6. **Encode.** H.264 high `-tune film`, CRF 16–19, BT.709 tags, `+faststart`. Render masters near-lossless (CRF ≤12 or ProRes) so finishing starts clean.

Black and white: desaturate, then use an S-curve with lifted blacks (`curves=master='0/0.03 0.25/0.2 0.75/0.82 1/0.97'`). Grade B&W for contrast and tone separation, not just zero saturation.

## 7. Footage in the space (Unreal, AI clips, camera footage)

- Key green-screen renders in the renderer: a chroma shader with soft edges (smoothstep on g − max(r, b)) and spill suppression (clamp g to max(r, b)), output premultiplied. In fframes: `Shader::sksl`, then `.image("uSrc", &clip.into_image()).float2("uSrcSize", w, h)`.
- Place the keyed subject at its real distance (a presenter at 2–3 m on 85 mm), and put the plate far behind (8–12 m) so it falls into bokeh naturally.
- Use a 1080p proxy of 4K footage for 1080p delivery. Decoding 4K per sub-frame is wasted work.
- For close-ups that need realism, run the rendered shot through a video-to-video model and then **re-grade and re-grain** it, so it matches the other shots.

## 8. Check before delivering

- Render stills at the start, middle and end of each shot, plus one contact sheet. Check: does the parallax read? Is the focus on the subject? Is any type cropped? Do the edges of keyed footage hold up?
- Watch at least one full pass at delivery fps. Motion blur and handheld can only be judged in motion.
- Common "fake" tells to remove:
  - uniform zoom on a flat image
  - linear camera moves
  - per-frame jitter used as handheld
  - blur applied to everything equally
  - grain stuck to the frame (static) or far too strong
  - text that ignores the camera while everything else moves (decide on purpose whether text sits in the world or in a fixed overlay)
