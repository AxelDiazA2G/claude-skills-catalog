---
name: motion-designer
description: >
  Direct an animated video the way a motion-design studio does before anything is drawn:
  brief, beat sheet, animatic at real timing, colour script, 2–3 style frames, a locked look
  spec and world-rules file, a shot list with composition and camera, and handoffs to the
  asset-creator (what to build, at what size) and the animator (what each beat must act).
  Use this whenever someone wants an explainer, short, ad, title or story video made in code
  (fframes, HyperFrames/HTML, canvas, SVG), or says the visuals look generic, careless,
  "AI-made", cluttered or unplanned, or asks to plan, art-direct, storyboard, style-frame or
  pre-produce a video, even if they never say "motion designer". Works with the asset-creator
  and animator skills: this one decides what the film looks like and when things happen; they
  build and perform it.
---

# Motion designer: direct the film before anyone draws

Studios that make good explainers all work in the same order, and the order is the point.
Giant Ant said their work improved the day they stopped "designing as they moved through the
timeline". That habit is exactly what produces careless AI visuals: every asset drawn the moment a
scene needs it, at whatever quality fits the deadline, with no frame ever judged against a locked
look. This skill puts the order back.

## Who does what (three skills, one crew)

| Role | Owns | Hands off |
|---|---|---|
| **motion-designer** (this) | Story beats, timing, the look, composition, camera, transitions, overlays and captions, pacing, final QC | `ASSET-LIST.md` to asset-creator, `ACTING-NOTES.md` to animator |
| **asset-creator** | Characters, props and environments built as rig-ready vector code, with model sheets and use-size QA | Asset files, model sheets and the rig manifest back to this skill |
| **animator** | Acting, posing, timing, overlap, lip sync and idles of the built assets in each shot | Animated shots back to this skill |

The motion designer is the director and art director. Don't draw finished assets here; don't animate
characters here. Block them, judge them, send precise notes.

## The pipeline and its gates

Each stage produces a file in `preprod/` and ends with a gate. Don't start a stage until the gate
before it passes; the user (or the reviewer panel the user asked for) approves the gates marked ★.

| # | Stage | Output | Gate (a test, not a feeling) |
|---|---|---|---|
| 1 | **Brief + research** | `BRIEF.md`: single message, audience, platform and aspect, length, tone, references with links, period/visual sources | One-sentence message agreed ★ |
| 2 | **Script + voice** | Locked script; recorded VO. The VO is the timing master. | `BEATS.md`: every line has a visual intent beside it |
| 3 | **Animatic in code** | Grey shapes and flat placeholders at real timing over the VO; camera moves blocked; render a strip | **Duration lock** ★: every shot has a length; nothing designed yet |
| 4 | **Colour script** | One 160×90 thumbnail per beat, flat shapes, 3–4 colours each, read as one strip | Temperature and saturation change with the story; 1–3 climax beats are the highest-contrast panels |
| 5 | **Style frames** | 2–3 full-fidelity stills in the real renderer (opening, midpoint, end card, or one per distinct visual section) | **Look lock** ★: frames pass the four tests below; `LOOK-SPEC.md` and `WORLD-RULES.md` written from them |
| 6 | **Design boards** | One board per shot or key beat at style-frame fidelity, using blocked or placeholder assets | Every board matches the look lock; composition and caption keep-outs work |
| 6d | **Graphics package** | Once per show: `graphics-package-designer` PACKAGE.json (roles, ≤ 2 families, safe areas, motion per role); per video, TEXT-TRACK.json | `pkg_lint.py` PASS ★ (package approved once per show) |
| 6e | **Maps and explainer graphics** | Every map beat through `map-designer` (MAP.json); every chart, counter, timeline, diagram or cutaway through `infographic-designer` (GRAPHIC.json) | `map_lint.py` and `info_lint.py` PASS |
| 6f | **FX plan** | Every effect through `fx-animator` (FX.json: path of action, life cycle, scene light and wind) | `fx_lint.py` PASS |
| 6c | **Background design** | Every environment goes through `background-designer` (place research, stock check, value thumbnails, layout, colour key, kit, style frame) | `bg_lint.py` PASS and SELF-AUDIT.md with zero FAILs on each style frame ★ |
| 6b | **Character design** | Every character goes through `character-designer` (hook, stock check, period shape language, designed face, flat colour, lint, self-audit) before any concept is shown | `char_lint.py` PASS and SELF-AUDIT.md with zero FAILs on the chosen concept ★ |
| 7 | **Asset handoff** | `ASSET-LIST.md` → asset-creator | Every on-screen thing listed with its shots, use size and states. Assets come back only after asset-creator's **anatomy craft pass** (anatomy's craft rules in the shot's own camera, never isometric): 1× and 4× sheets read and clean ★ |
| 8 | **Acting handoff** | `ACTING-NOTES.md` → animator | Every character beat has an intent sentence and key poses |
| 9 | **Assembly** | Camera, transitions, overlays, captions, sound placement | Pacing and keep-outs measured |
| 10 | **QC + review** | Self-QA, then the panel confirms against the locked spec | Checklist below is green |

Templates for every file: `references/templates.md`. The research behind each stage, with sources
and numbers: `references/studio-research.md`. Read the matching section before each stage. Don't
work from memory; the numbers matter.

**Scale your effort to the job, but never skip an order step.** A 30 s short still needs a beat
sheet, a two-frame look lock and an asset list; it may need only a 9-panel colour script.

## The four frame tests (run on every style frame and design board)

Run `scripts/frame_tests.py <frame.png> [--focus x,y,w,h]`. It writes a greyscale copy, a 160 px
thumbnail and a value-group report, and checks contrast at the focal box edge.

1. **Squint / thumbnail:** at 160 px wide, can you name the focal subject in about 1 s?
2. **Greyscale:** at most 5 value groups; the subject sits in a different group from what is directly
   behind it; edge contrast at least 3:1 (WCAG 1.4.11 formula).
3. **Silhouette:** characters and key props filled solid black still read their pose and identity.
4. **Focal:** the highest contrast and the accent colour both touch the focal subject, and nothing else
   beats them.

If a frame fails, fix the values before touching colour. Colour can't rescue a muddy value structure.

## Look spec and world rules (write once, check everything against them)

From the approved style frames, write two short files.

- **`LOOK-SPEC.md`:**
  - palette (5–8 named hexes plus one accent, with roles);
  - value groups and which layer lives in each;
  - one key light direction, with a coloured shadow (never grey or black);
  - line treatment (none, one weight, or named tiers in px at final resolution);
  - texture (one treatment, fixed opacity and scale);
  - type (families, sizes, case).
- **`WORLD-RULES.md`:**
  - the shape family per faction or object class;
  - the corner-radius rule;
  - the detail-density gradient (detail clusters where the eye goes; big quiet shapes elsewhere);
  - simplification parity (characters, props and environments share one level of abstraction, the
    lesson of Cartoon Saloon redrawing Kells characters to match the backgrounds);
  - build rules (separate named parts, pivots, live type).

The asset-creator and animator both read these files. When an asset or shot drifts, cite the rule it
broke.

## Composition, staging and camera

- **One idea per shot, staged for the camera.** Every background line leads to the subject. The subject
  has negative space around it. No tangents between the subject and the scenery.
- **One main action per shot, and the shot length fits the action:** a head turn or a reach takes about
  2–3 s; crossing a room 5 s. Don't cram five actions into one shot.
- **Real camera behaviour:**
  - world-locked cameras with a focal length;
  - moves that ease in and out;
  - parallax from depth planes.
  - Use the `cinematic-camera` and `camera-operation` skills for lenses and moves.
  - Never rotate or scale a flat picture and call it a camera move.
- **Safe areas:**
  - 16:9: 5% action-safe margin.
  - 9:16 for TikTok, Reels and Shorts: content inside x 60–940, y 220–1520 at 1080×1920. Keep clear of
    the right-rail buttons.
- **Explanations get their own screen.** A dense explanation (graph, diagram, map) is a destination the
  camera *navigates to* with a quick spring transition. It is not a panel parked on top of the action.
  Overlays laid over the subject are the main reason a UI feels "in the way".

## Transitions and navigation

Prefer motivated transitions:

- a match cut on shape or motion;
- a push-in into the next scene's subject;
- a whip on the direction of action;
- a page or panel flying from the point of interest.

Default timings:

| Transition | Duration and easing |
|---|---|
| Camera push or pull between scenes | 0.45–0.7 s, spring (mass 1, stiffness 160–200, damping 20–26) or ease-in-out cubic |
| Panel or page fly-in from a point | 0.4–0.55 s spring, rotating a few degrees and settling |
| Hard cut | On a beat or on action; never mid-word unless it's a joke |
| Exit before the next entrance | Exits are faster than entrances (about 60–70% of the time) |

Implement springs with the renderer's own spring or timeline (fframes `AnimationRuntime` or
`timeline!`; HyperFrames/GSAP) rather than hand-rolled curves, so timing stays consistent.

## Overlays, notes and captions

- **Captions are always on** for social video:
  - 1–3 word chunks, one line, centred;
  - every spoken word covered, with each cue held until the next starts;
  - inside the safe area and above the platform UI;
  - nothing else may overlap the caption box;
  - stressed words in the accent colour;
  - ship a `.vtt` sidecar for YouTube, and tell the user to turn platform auto-captions off.
- **Notes and labels:**
  - at most one on screen at a time;
  - small;
  - never repeating the narration (they add a number, a name or a date);
  - placed in the quiet zones the board planned.
- **Type sizes at 1080 px:** captions 56–72 px; notes 44–54 px; labels at least 24 px.

## Audio is part of the design

- The voice sits on top. Normalise each line on its own, then duck every bed and effect under the voice,
  not only the music.
- Measure voice against the rest over the spoken spans, including a phone-speaker simulation (mono,
  300 Hz–8 kHz). Aim for 15 dB or more.
- Delivery: −14 LUFS integrated, true peak ≤ −1 dBTP.
- A whispered or mumbled line is a failure even if it is "in character". The user must understand every
  word on a phone speaker.

## Handoffs

- **`ASSET-LIST.md`** (to asset-creator). Each row covers one asset:
  - id and class (character, prop, environment, overlay);
  - the shots it appears in;
  - its **largest and smallest on-screen size in px**;
  - the views and angles needed;
  - its states (expressions, poses, wing positions, damage);
  - parts that must move, with their pivots;
  - its depth plane;
  - priority (hero, secondary, background).

  Sizes matter most: a 130 px figure and a 920 px figure need different detail.
- **`ACTING-NOTES.md`** (to animator). For each character beat:
  - the shot and time range;
  - the line being said;
  - an **intent sentence** (what the character wants or feels, and what changes);
  - 2–4 key poses described by line of action and silhouette;
  - contacts that must stay planted;
  - the eye direction.

## Review: plan with reviewers, build once

Run the reviewer panel (viewer, animation director, retention strategist, subject expert, AI-slop
skeptic) as a **pre-mortem on the plan**: "it's built exactly like this and the user hates it; why?"
Then fold in the fixes, lock, build once, self-QA against the measurable checklist, and have the panel
only *confirm* the build. A build → review → fix loop finds the same problems late and repeatedly.

## Final QC checklist

- [ ] Beat sheet, animatic lock, colour script, style frames, look spec and world rules exist, and were
      made in that order.
- [ ] Every style frame and board passes the four frame tests (script output saved).
- [ ] Every shot has one main action and a length that fits it. Camera moves ease; no pops (no
      single-frame velocity jump over about 3× the move's mean).
- [ ] Captions cover 100% of speech; no overlap with any other element; inside the safe areas.
- [ ] At most one note on screen; no on-screen text repeats the narration (captions excepted).
- [ ] Explanations are reached by navigation, not parked over the action.
- [ ] Voice is at least 15 dB over the rest (full band and phone simulation); every line is intelligible.
- [ ] Assets and shots match `LOOK-SPEC.md` and `WORLD-RULES.md`; any deviation is written down with
      its reason.
- [ ] The loop seam (if the piece loops) matches shade, idle clocks and physics phase, not only the
      camera.

## Related skills

- **The designer crew (all forced, each with a lint):** `character-designer`, `background-designer`, `map-designer`, `infographic-designer`, `graphics-package-designer`, `fx-animator`.

- `asset-creator` (build), `animator` (perform)
- `cinematic-camera`, `camera-operation`, `cinematic-director` (camera and shot language)
- `lighting-design`, `set-design` (stage and light)
- `fframes-video` and `hyperframes` (renderers)
- `critique` (scoring a render)
- `anatomy` (isometric explainer figures)

## One world (added 2026-10-22 after the Tacoma v14 "things look disconnected" failure)

Defect checklists passed v14 while the film still felt like four places. Every film must also pass these:
- **One world, one thread.** One continuous place and one through-line. The ending rhymes with the opening.
- **Screen direction.** Fix the axis and keep the camera on one side; the subject's direction of travel never
  flips.
- **Every seam gets a transition.** At each cut the eye lands within about 15% of the frame width of where it
  was looking before the cut. Motion carries across the cut.
- **Shared motifs.** Recurring elements are defined once in code, so they look identical in every scene.
- **Holds.** The camera is locked off for at least 60% of each caption's read time; moves happen between
  phrases.
- **Fresh-viewer jury.** A reviewer with no project context watches the full video once and scores it with
  `references/fresh-viewer-rubric.md` (adapted from mg-styles-15 `rubric.md`, MIT).
