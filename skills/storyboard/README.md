# storyboard

A Claude Code skill that turns a video script into a printable storyboard, a set of
1920x1080 frames, and a narrated animatic. The frames are crude line sketches on purpose.
A stick figure holding a radio says what is in the shot faster than a rendered mock, and it
never gets mistaken for the finished thing.

Built while planning a three-cut video for a walkie talkie voice agent. The worked example
in `reference/` is that project: 35 panels, three cuts, one hardware shot reused by all of
them.

## What you get

1. **A beats module.** One Python file per project. Each beat is a timecode, a title, a
   sketch composed from a small primitive library, and three lines of text: the shot, the
   audio, the on-screen text.
2. **A printed grid.** Six panels to a landscape page, cover page with an index, one
   section per cut. Opens in a browser, prints to letter landscape.
3. **Frames.** One PNG per panel at 1920x1080 with a label bar, exported through headless
   Chrome. They double as slide art.
4. **An animatic.** A narration JSON maps each panel to its spoken lines and a voice. The
   script reads each line with a Deepgram Flux voice, holds the panel for as long as its
   lines run, burns in the current line as a subtitle, and writes an mp4 with an SRT and a
   timing file beside it.

## Install

```bash
git clone https://github.com/samgutentag/storyboard-skill ~/Developer/storyboard-skill
ln -s ~/Developer/storyboard-skill ~/.claude/skills/storyboard
```

Claude Code picks the skill up from `~/.claude/skills/`. Trigger it with "storyboard
this", "make a storyboard grid", "animatic", or `/storyboard`.

Requirements, by step:

| Step | Needs |
| --- | --- |
| Grid | Python 3.9+ |
| Frames | Google Chrome (or set `CHROME` to another Chromium binary) |
| Animatic | `ffmpeg` on PATH, [`uv`](https://docs.astral.sh/uv/) for Pillow, a Deepgram API key |

The key is read from `DEEPGRAM_API_KEY`, then `DEEPGRAM_ENV_FILE`, then the nearest `.env`
above the working directory. It is never printed.

## Use it by hand

```bash
S=~/.claude/skills/storyboard/scripts

# 1. write beats.py (start from reference/example-beats.py)
# 2. the printed grid
python3 $S/render.py tools/storyboard_beats.py --out docs/storyboard.html

# 3. frames
python3 $S/frames.py tools/storyboard_beats.py --outdir out/frames

# 4. animatic (see reference/example-narration.json for the shape)
uv run --with pillow --python 3.12 $S/animatic.py out/cut-a.json --frames out/frames --out out/cut-a.mp4
uv run --with pillow --python 3.12 $S/animatic.py out/cut-a.json --frames out/frames --out out/cut-a.mp4 --estimate
```

`render.py` wraps the grid in `template/print-ready-html-doc.html`, a plain print-ready
document template with a light and dark toggle. Pass `--template` to use your own; it needs
a `<title>` tag, `CONTENT START` and `CONTENT END` comment markers, and the
`Document-specific styles may be ADDED below this line` comment in its style block.

## The beats module

```python
import os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/storyboard/scripts'))
from sblib import *

TITLE = 'my video: storyboards'
LEDE = 'One sentence about what this is.'

A = []
A.append(beat('0:00', 'Cold open',
    hand_radio(120, 45, 1.3, 'red') + bubble(190, 30, 118, 34, 'First words|of the line', 8),
    'Tight on the handheld. Thumb on PTT.',
    'RADIO Sam: the question.',
    'none'))

CUTS = [('A', 'The technical demo', 'working title . 6:00 . YouTube 16:9', A)]
```

The canvas is 320 by 180. `reference/primitives.md` is the catalog. Project-specific
scenes (a particular building, a product's UI) go in the beats module as functions, not in
the library, so the library stays small and the scenes stay identical across panels.

## Files

```
SKILL.md                      what Claude reads: the workflow and the rules
scripts/sblib.py              primitives, beat(), the page renderer, the frame page
scripts/render.py             beats -> printed grid
scripts/frames.py             beats -> 1920x1080 PNGs
scripts/animatic.py           frames + narration JSON -> mp4, srt, timing json
reference/primitives.md       the catalog with signatures and composition notes
reference/example-beats.py    three cuts of one project, the worked example
reference/example-narration.json
template/print-ready-html-doc.html
```

## Things learned the hard way

- Print it headless before handing it over. Chrome's print layout collapsed the grid to two
  columns once, and a dark-mode viewer printed dark until the print block re-asserted light.
- ffmpeg resolves concat-list paths relative to the list file, not the working directory.
- A spoken line longer than three subtitle rows gets truncated on screen unless you page it.
- The animatic runs shorter than the real edit. Synthesis is faster than presenting to
  camera. Treat its runtime as a floor.

## License

MIT. See `LICENSE`.
