---
name: launch-film
description: Make a studio-grade 2D launch film (product launch video, app promo, feature reveal, keynote-style reel) entirely in code. One film.html with a pure seek(t) is captured frame by frame with Playwright and encoded with ffmpeg. The film has real downloaded sound effects and royalty-free music, every event lands on the beat grid, and it checks its own frames before you watch. Use when the user asks for a launch video, promo film, product reveal, "Apple keynote style" or "Dribbble style" motion, a video made from a reference video, or the "$15k launch video" workflow, even without the word "video". Don't use it for live-action ads, AI-generated footage or narrated explainers.
---

# Launch film: a motion design studio in code

No After Effects and no editor. Opus writes one HTML file whose `seek(t)` draws any frame. Playwright screenshots
every frame (8 subframes each for motion blur), and ffmpeg turns them into an MP4 with a mixed, loudness-normalised
soundtrack. Everything is code, so any note ("that fade looks cheap", "hit the zoom on the drop") becomes a targeted edit.

Studio kit, in this skill: `studio/`. Copy it into the project, then run `npm ci`.
- `make.sh`: stages setup, stills, audio, preview, final and check
- `lib/motion.js`: closed-form springs, eased keys, a log-zoom camera and typing rhythm
- `scripts/`: the render, stills, beat, SFX, mix, cue, pop-scan and reference-sheet tools
- `film.html`: the 2-second test film

Read `references/craft.md` before you write the film: it holds the rules that make this look expensive, and the gotchas.
`references/prompts.md` has three proven film briefs (chat-to-order, liquid-glass photo, one-shape UI morph) to remix.

## Workflow

**0. Ground the copy.** If the project has a product-truth document (for example `docs/PRODUCT.md`), read its
vocabulary and forbidden-claims sections before writing on-screen text. The film's claims must be true: no invented
features, ratings, store availability or dates. Mark demo data as illustrative when the product rules require it.

**1. Steal the structure.** If the user has a reference video, run `scripts/refsheet.sh reference.mp4`. It makes
contact sheets at 2 fps. Read them and break the video into beats: what happens on each beat, how each scene turns
into the next, the camera moves, colours and type. Then write the same structure for the user's product. With no
reference, pitch 3 ideas and let the user pick one. Default look, unless the brand says otherwise:
*2D only. A warm white background, black UI, one accent colour and one clean font (the brand's, or Geist or Inter).
No 3D, no dark mode, no glows, no particles. Think Apple keynote, not video-game trailer.* Left to itself Claude
drifts to dark 3D, which does not read premium.

**2. Set up the studio.** Copy `studio/` into the project, for example `promotional-assets/ads/<film>/`, and run
`./make.sh setup`. Then `./make.sh stills` on the starter film proves the pipeline: a black circle springs into a pill.
Fonts go in `fonts/` as local woff2 files. Brand assets go in `assets/`.

**3. Get the assets. All free, and all real.**
- Music: [Mixkit free stock music](https://mixkit.co/free-stock-music). Scrape a listing page; the JSON-LD there has
  each track's name, genre, artist and `assets.mixkit.co/music/<id>/<id>.mp3` URL. Download 10–30 candidates, then run
  `python3 scripts/beats.py *.mp3 --rank 120`. Pick a track whose drop comes after a real build: look at the per-beat
  energy before the drop in the JSON, not just the size of the rise. A "drop" at 4 s is only the intro starting.
- SFX: [Mixkit free sound effects](https://mixkit.co/free-sound-effects) (`/typing/`, `/whoosh/`, `/pop/`,
  `/notification/`, `/click/`, `/transition/`, `/paper/` …). Full files are at
  `assets.mixkit.co/active_storage/sfx/<id>/<id>.wav`; when the .wav is missing, `-preview.mp3` works. Save one per event
  kind into `audio/sfx/`, then run `python3 scripts/sfx.py measure audio/sfx` to get each file's peak and onset.
  For keystrokes, use `sfx.py split typing.wav audio/sfx/key 14` to cut single hits out of a typing recording.
- Use the brand's own UI sounds when it has them (tap, done, sonic logo). Never synthesize sounds: generated
  bleeps sound cheap.
- Check the licence page before publishing: https://mixkit.co/license/.

**4. Show the beat map and 4 stills before building the whole film.** Lay the film out in beats (`B(n) = n * spb`,
from `beats.py`). Put the song's drop on the film's biggest moment, and start the song on a downbeat
(`offset = drop - D * spb`). Write the beat map as a table (beat → what happens → sound), then build just enough of
`seek(t)` to render 4 key stills (`./make.sh stills --times …`). Show both to the user before writing the rest.

**5. Build the film** (`film.html`). The contract with the studio:
- `window.FILM = { W, H, DUR, FPS, spb, t0, keys: [{t, label}], audio() }`. `keys` are the named moments `stills`
  renders by default. `audio()` returns `{ music: {file, offset, gain_db, fade_out}, sfx_dir, cues: [{t, sfx|file, gain_db, anchor, pan}] }`.
  Cues come from the same beat map as the picture, so sound and picture can never drift apart.
- `window.seek(t)` sets every style from `t` alone. `window.READY` is a promise that resolves once fonts and images
  have loaded and layout has been measured.
- Iterate with `./make.sh stills` (seconds per sheet, with a caption on every still). Read the sheet, fix, and repeat.

**6. Preview, notes, final.**
- `./make.sh preview`: 960 px, 30 fps, no blur, full mix. It takes about 40 s for a 19 s film. Send it (SendUserFile) and take notes the way a director gives them.
- Before you send anything, run `./make.sh check out/preview.mp4`. It flags single-frame pops and jumps. A jump is
  fine only when it is a flood's last corner; otherwise fix it.
- Start `./make.sh final` (W×H, 60 fps, 8 subframes over a 180° shutter, crf 16, bt709) only after the user approves the
  preview. Then run the pop scan again and send `out/<folder>.mp4`.
- Usually 2 or 3 rounds of notes.

## What makes it look expensive (the non-negotiables)
1. Nothing fades in. Things change shape: a button grows into the next page, a period becomes a button.
2. No cuts. Every scene is made out of the one before it: shared elements, floods, pans that carry an object.
3. Something happens on every beat.
4. Things land with a tiny bounce, like real objects (closed-form springs, a small overshoot at most).
5. The camera does one move at a time, and never zooms out then in back to back.
6. Every click, pop and whoosh has a real sound, placed by its measured peak.
7. The film checks its own work (stills, pop scan) before anyone watches it.

## Example build
`MyAScore/promotional-assets/ads/launch-film/` is the Said & Done launch film (19 s, 1920×1080). A chat message becomes
the headline "A message is not a record."; its period becomes the "+ New record" pill, then a record card, and the
card's Send button floods the frame blue on the drop. "Said." flips to "Done.", then the lock-up. Its README has the
beat map. Read it as a worked example of every rule above.
