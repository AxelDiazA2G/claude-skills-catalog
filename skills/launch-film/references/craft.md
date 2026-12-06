# Craft: rules, recipes and gotchas

Read this before writing `film.html`. Every item was paid for in a real render.

## Time and determinism
- `seek(t)` is a pure function of `t`. It uses no CSS transitions or animations, no timers, no `Math.random` and no
  state carried from the previous frame. The renderer seeks in any order: parallel chunks, and 8 subframes per frame.
- Measure static layout (text widths, glyph boxes, bubble sizes) once, inside `READY`, after `document.fonts.load(...)`
  for every weight and size you use. Preload emoji too: `document.fonts.load('17px "Apple Color Emoji"', '👍')`.
- Declare every variable before the first `seek()` runs, or a `const` in the temporal dead zone throws on frame 0.
- The film loads from `file://`, so `fetch()` of a local JSON is blocked. Bake numbers such as `spb` and the drop into
  constants, with a comment naming the file they came from.
- Use local woff2 fonts (`fonts/fonts.css`). A Google Fonts link can time out mid-render and swap the font on a
  subset of frames.

## Motion (lib/motion.js)
- `spring(t - t0, k, d)`: closed-form step response. Presets in `S`: `ui` (presses), `card`, `type` (heavy, no
  visible overshoot), `soft`, `pop` (a visible bounce; use it sparingly).
- A value with several targets is `track(t, [[t0, v0], [t1, v1], …])`: one spring per change, summed. It stays pure.
- `stretch(t, stops)`: the leading edge rides a stiffer spring than the trailing edge, for tab indicators and toggle knobs.
- Camera: `camera(t, [[t, zoom, x, y, ease], …])` interpolates zoom in log space. `camCSS` makes the transform for one
  world container. `toScreen` / `toWorld` convert between the two spaces.
- `typeTimes(text, t0, t1, seed)` gives a keystroke rhythm: jittered, slower after spaces and punctuation. Type onto
  **fixed lines** (`\n`) and never let the camera chase a wrapping cursor.

## Shape changes, not fades
- **Mask rise:** wrap each word as `<span class="mw"><span class="wi">word</span></span>` (`.mw` has
  `overflow:hidden; display:inline-block; padding-bottom:.16em; margin-bottom:-.16em` so descenders survive). Move
  `.wi` from `translateY(112%)` to 0 on a spring. To leave, keep going up (-112%) or drop back down (+112%).
  - Gotcha: an `overflow:hidden` inline parent does **not** clip an absolutely positioned child. Make the `.mw`
    span itself the absolutely positioned box.
- **Text that swaps inside a morphing shape** (a button's label, or chip text going Send → Sent → Accepted) needs its
  own mask and its own timing, or the old and new words overlap.
- **Shared elements:** at the swap frame the new element must be pixel-identical to the old one. That includes press
  state: a Send button released at 0.95 scale hands off a 0.95-scale pill, not a 1.0 one.
- **Growth from an object:** a composer card can grow into the phone (animate a `clip-path: inset(... round r)` from
  the card's rect to the screen's rect, and grow the bezel from 0 to 12 px). A period can grow into a pill that grows into a
  card header while the card body unfolds beneath it.
- **Floods:** a shape that grows until it covers the frame, then later contracts into the next object.
  - Size it to *just* clear the farthest corner. For a pill (stadium) that means a height a little over H, and a width of
    about W + H. Overscaling far past the frame makes it cover in 2 or 3 frames.
  - Take about 0.35 s to cover. An out-sine curve over 0.45 s covered 1920×1080 in 0.34 s with no frame changing more
    than 8% of the pixels; in-out-cubic covered in 0.1 s visible and read as a flash. Simulate the coverage per frame
    before rendering (see "Flood check" below).
  - Put the next scene *inside* the flood layer (clipped by the same shape), so the flood reveals it as its edge passes.
  - Set z-index on every layer, or the card floats over the flood.
- **A button growing into the page** stays a pill until it reaches the edges, and carries its own label.

## Camera
- One move per scene, on eased keys. Don't zoom out then in back to back: after a pull-back, hold the zoom through
  the pans and let the next push start from there.
- Frame for legibility at the target size. A 390-wide phone at 1× in a 1920 frame leaves chat text unreadable. At
  1.4×, crop the phone top with the frame edge; launch films do this all the time.
- Keep long pans short: land the next scene just outside the frame, not 2,000 px away. Keep the travelling object
  **screen-anchored** (position it in screen space and lerp it to the centre) while the world pans under it. Add a
  streak proportional to camera speed, capped at about 170 px, and let motion blur do the rest.
- Never put `will-change` on anything the camera scales, or the text goes blurry. Without it, Chrome re-rasterises at
  the final scale.

## Chat UIs
- The message list rides on the composer: its bottom sits at `inputTop - 12`, so the thread moves up when the input
  grows to two lines. Otherwise the close-up clip catches the last bubble's edge.
- Fill the screen with a few earlier messages already on screen. An empty upper half reads as a mock-up, and history
  can set up facts the story needs later (dates, names).
- The typed text becomes the sent bubble through an ink ripple from the send button (a clip `circle()` growing over the
  input). Then the bubble lifts off, and the empty composer is revealed underneath.

## Sound
- One real SFX per event, placed by its **measured peak** (`anchor: 'peak'`, the default). Use `onset` for sounds that
  have a long lead-in, such as a sonic logo or chord stingers, whose start should meet the picture.
- A sting or sonic logo from another source clashes with the music's key. Cut the music dead on the lock-up downbeat
  (a 150 ms fade) and let the sonic logo ring alone.
- `mix.py` sums in float and loudness-normalises to -14 LUFS / -1 dBTP in two passes. Check the per-section RMS: the drop
  should come in about 5–6 dB over the build.
- Mixkit keystroke recordings: `sfx.py split` keeps the cleanest isolated hits. Round-robin them with `sfx: 'key*'`.

## Rendering
- `render.mjs` splits the film into frame-aligned chunks rendered by separate Chrome instances (`--workers`, default 4),
  then joins them losslessly. Each output frame averages `SUB` samples spread over `shutter` × the frame interval,
  centred on the frame time, through ffmpeg `tmix` + `select`.
  - 4 subframes leave ghost copies on fast moves, and 8 still stepped on a 4,100 px/s pan (8 distinct copies of
    white-on-black text). Test the fastest second at final settings first (`render.mjs --from a --to b`) and crop it at
    full resolution. Slowing that pan to about 3,000 px/s and rendering at `SUB=12` made it a smooth smear.
- Output is tagged bt709 (`scale=out_color_matrix=bt709`), so brand colours survive the conversion to YUV.
- Speed on a 10-core M-series Mac: the preview (960 px, 30 fps, 1 subframe) renders a 19 s film in about 30 s. At final
  settings, one Chrome renders 1 s of 1080p60 in about 17 s at 8 subframes and 30 s at 12; `--workers 4` splits the film.
- Homebrew ffmpeg can be broken by a missing dylib. The studio uses `ffmpeg-static` from `node_modules`, and `FFMPEG`
  overrides it.
- `python -m http.server` can't range-seek video. Load footage as a blob URL from `file://` and await `seeked` in `seek`.

## Checks before anyone watches
- `./make.sh stills` after every change. Read the captioned sheet like a director.
- Extract a strip around every fast moment:
  `ffmpeg -ss 11.9 -t 0.6 -i out/preview.mp4 -vf "fps=30,scale=240:-2,tile=6x3" -frames:v 1 strip.png`.
- `./make.sh check <video>`: a **pop** is a frame that differs from both neighbours while they match each other; a
  **jump** is a frame-difference spike 3× its neighbours. Pass `--ignore t1,t2` only for intended events.

## Flood check (paste into python3)
```python
import numpy as np
ys, xs = np.mgrid[0:1080:8, 0:1920:8]
def cov(cx, cy, w, h):                       # fraction of the frame inside a stadium
    r = h / 2; hx = max(0, w / 2 - r); dx = np.maximum(np.abs(xs - cx) - hx, 0); dy = np.abs(ys - cy)
    return np.mean(dx * dx + dy * dy <= r * r)
# step your curve at 1/60 s: print the max coverage change per frame and the time to 100%
```
