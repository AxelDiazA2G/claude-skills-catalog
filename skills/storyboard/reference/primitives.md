# Sketch primitives

Everything in `scripts/sblib.py` draws into a 320 by 180 viewBox. Strokes are 1.8 units, round
capped, in the document's heading color. A turbulence filter on the whole frame adds the wobble.
Coordinates are the top-left of a thing unless noted. Text sizes are in viewBox units; 7 is the
smallest that survives print at three columns, 6 is fine inside `minis`.

## Text and marks

| Call | Draws |
| --- | --- |
| `txt(x, y, s, size=10, anchor='start', cls='txt', weight='normal')` | Plain text. `anchor` middle or end, `cls='mono'` for monospace, `weight='bold'` |
| `caption(s, y=168, size=10)` | On-screen text: dark bar, light text, centered. Default sits along the bottom. Use `y=30` for a title at the top |
| `tag(s, x=6, y=14)` | Boxed corner label: RE-ENACTMENT, ORIGINAL CAPTURE, `Aug 28`. `y=176` for bottom-left |
| `bubble(x, y, w, h, s, size=8, tail='bl')` | Speech bubble. Split lines with `\|`. `tail` bl, br, or None |
| `xmark(x, y, s=8)` / `check(x, y, s=8)` | Red X, green check, centered |
| `arrow(x1, y1, x2, y2)` | Line with an arrowhead at the end |
| `sound(x, y, n=3, d=1, s=1.0)` | Sound arcs radiating right (`d=1`) or left (`d=-1`) |
| `rf(x1, y1, x2, y2, amp=4, n=8)` | Zigzag radio link between two antenna tips |
| `cable(pts)` | Smooth cable through `[start, ctrl, end, ctrl, end, ...]` |
| `led(x, y, color, r=3.5, rays=True)` | Indicator dot, `color` `'red'` or `'yel'` |

## Objects

| Call | Draws | Size at scale 1 |
| --- | --- | --- |
| `radio(x, y, s=1.0, color=None, rays=True)` | Handheld radio with antenna, grille, PTT bump, knob. `color` lights the LED | 30 by 60, antenna 22 above |
| `hand_radio(x, y, s=1.0, color='red', thumb=True)` | A hand gripping a radio, thumb on the PTT | radio plus a palm to the right |
| `person(x, y, h=60, arms='down', hat=False, harness=False)` | Stick figure, feet at (x, y). `arms`: `down`, `radio` (hand to mouth), `hip` (reaching for a pocket), `work` (both forward) | h tall |
| `garage(x, y, w=150, h=70, pitch=0.5)` | Gable-end building, bottom-left at (x, y). Returns `(svg, ridge_point)` so a person can stand on the ridge | w by h plus the gable |
| `roof_side(x, y, w=200, drop=60)` | A roof slope in profile down to a gutter lip | |
| `ladder(x, y, h=80, lean=14, rungs=6)` | Ladder with feet at (x, y) | 12 wide |
| `laptop(x, y, w=50)` | Open laptop, bottom-left of the base at (x, y) | w wide, 0.6w tall |
| `phone(x, y, w=18, h=32, face_down=False, lit=False)` | A phone. `face_down` shades it, `lit` stacks red notification rows | |
| `terminal(x, y, w, h, lines, size=7, title=None)` | Terminal or code window: title bar, dots, monospace lines | |
| `cloud(x, y, s=1.0)` | A cloud (the API, the internet) | 62 by 36 |
| `usb_plug(x, y, s=1.0)` | Fat interface plug with two radio pins and a USB-C socket | 34 by 22 |
| `desk(text=None, radios=True, h=120)` | Person to camera behind a desk edge, optional radios and laptop, optional bubble | full frame |
| `table(x, y, cols, rows, colw=None, size=8, highlight=None)` | Ruled table with a header row, `highlight` shades one row | 24 per row |
| `minis(quads)` | Four labeled mini frames in a 2 by 2. `quads` is `[(label, svg), ...]`, each drawn in a 154 by 84 box | full frame |

## Composition notes

- **Layer order is draw order.** `body` fills with the page background, so draw the building
  before the person standing in front of it and the bubble after everything it should cover.
- **Full-frame composites go in the beats module**, not in `sblib`. A pipeline diagram, a
  specific kitchen, a product's UI: write them as functions next to the beats that use them so
  the same scene stays identical across panels.
- **A speech bubble holds the first few words**, never the whole line. The line lives in the
  `audio` field under the panel.
- **Screens are terminals.** A web page is a `body` rect with a title in `mono` and a couple of
  bubbles or `fill` blocks. Do not draw browser chrome.
- **Montage and gag runs use `minis`.** Four is the limit; a fifth beat gets its own panel.
- **Numbers in frames match the script.** A bubble that says nine when the script says twelve is a
  storyboard bug, and it is the kind a reviewer catches on paper and then distrusts everything else.
- **Bottom 12 units are for `caption` and `tag` only.** Text below y 172 clips in the printed frame.
- Set a rendered frame to 1920 by 1080 (`frames.py`) and a size 7 label becomes 42 px. That is why
  the frames double as animatic and slide art with no extra work.

## Adding a primitive

Add to `sblib.py` only when a third project needs the shape. Keep the signature shape
`(x, y, ...size..., ...state...)`, return a string, draw with the shared classes (`body`, `fill`,
`thin`, `x`, `ok`, `led-red`, `led-yel`), and add a row above. Project-specific shapes stay in the
project's beats module.
