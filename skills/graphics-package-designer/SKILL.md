---
name: graphics-package-designer
description: >
  MANDATORY before putting any text or graphic device on screen in a video made in code: captions,
  hook text, date, place and name labels, notes, lower thirds, title and end cards, wordmarks, quote
  cards, period documents (newspapers, letters, telegrams), comic devices (stamps, inserts, split
  screens) and thumbnails. It designs a show's graphics package as one system: role → style, with
  at most 2 type families, 6–8 named styles, a locked size scale, safe areas for 16:9 and 9:16, one
  motion signature per role, and colour roles. It forces the work out of the template/AI-overlay
  trap: pills and badges everywhere, drop shadows, glassmorphism, emoji, a different style per
  element, gradient text, text over busy action, the same scale-pop on everything, bouncing caption
  words, narration echoed on screen, and parchment-cliché documents. `PACKAGE.json` and a per-video
  `TEXT-TRACK.json` must pass `pkg_lint.py`. Use it whenever captions, titles, labels, cards,
  documents or thumbnails are made or critiqued, or when someone says the UI or overlays look
  templated, AI, cluttered or in the way.
---

# Graphics package designer: one system, every word has a role

## Why this exists

The tech test's first overlays (pill notes, a "PATCHED" stamp, a clipboard over the action) read as
"AI" to the user. Fixing them one at a time didn't work: there was no system. Professional
packages (BBC, Pentagram's *Cheer*, Elastic's colour-coded credits) bind every text element to a
**role**, and the role decides font, size, colour, position and motion. The research, with Netflix and
BBC caption specs, the EBU safe areas, eye-tracking studies, period type history and thumbnail data,
is in `references/package-research.md`.

**Rule of authority:** no text reaches the screen without a role in `PACKAGE.json`, and no video ships
without `TEXT-TRACK.json` passing `pkg_lint.py`.

## The package (write PACKAGE.json once per show)

- **Families:** ≤ 2. A display or period face for titles, quotes and the wordmark; a workhorse sans for
  captions, labels, notes and lower thirds. Period documents are in-world props and use period faces
  outside this cap.
- **Scale:** 5–6 sizes at a 1.25–1.333 ratio. **Styles:** ≤ 8, with exactly one per role.
- **Roles and default motion** (in, hold, out):

  | Role | In | Hold | Out | Notes |
  |---|---|---|---|---|
  | caption | cut or 2-frame fade | per characters-per-second | cut | No per-word scaling |
  | hook | 6–10 f | legible by frame 12 | 6 f | ≤ 7 words, alone in frame |
  | label | 8–12 f (leader draws, then text wipes) | max(1.5 s, 0.3 s × words + 0.5 s) | 6–8 f | One at a time |
  | note | 10–14 f | max(2 s, chars/15) | 8 f | Reads as typed or handwritten, never a pop |
  | lower3 | 10–15 f, a beat after speech starts | 3–6 s | 8–12 f | |
  | title / end card | 18–36 f | 2–4 s | 12–24 f | |
  | quote | 12–20 f | words/3 + 1 s | 12 f | Source line with or after the quote, never before |
  | stamp | 3–4 f slam, one overshoot, 1-f shake | — | — | The only role allowed overshoot; ≤ 1 per minute |

  Every out is faster than its in (0.6–0.75×).
- **Colour roles:** ink, paper, accent (≤ 10% of the text area per frame), alert (stamps only). No
  gradient text.
- **Safe areas:**
  - 16:9: graphics x 96–1824, y 54–1026; captions in the central 75% (x 240–1680).
  - 9:16: text inside x 90–990, y 270–1250, clear of the right-rail buttons and the bottom UI.
- **Captions:**
  - 16:9: ≤ 42 characters per line (target 37); 9:16: ≤ 24.
  - ≤ 2 lines; ≤ 17 characters per second (hard limit 20); duration 0.83–7 s.
  - Contrast ≥ 4.5:1 against the worst-case local background (target 7:1).
  - Cover every spoken word, holding each chunk until the next.
  - Ship a `.vtt` sidecar.
- **Restraint per frame:**
  - ≤ 3 text elements (captions count), ≤ 2 labels;
  - ≤ 1 thing animating its entry;
  - no text over the subject's face or the busiest part of the frame;
  - the shot's text zone is reserved in the layout (motion-designer / background-designer).

## Banned defaults
| # | Banned | Replace with |
|---|---|---|
| T1 | Pills or badges behind every label | Plain type on a quiet area; a plate only for captions over unknown backgrounds |
| T2 | Drop shadow + stroke + glow stacks; glassmorphism; gradient text | One shadow model per show (usually none); a single soft scrim if needed |
| T3 | Emoji or stock icons | Icons drawn in the show's line weight, or none |
| T4 | A different font, colour or radius per element | Role → style, from PACKAGE.json only |
| T5 | The same scale-pop entrance on everything; bouncing caption words | One motion verb per role (cut, wipe, draw, type); overshoot only on stamps |
| T6 | Text echoing the narration | Labels and notes add a number, name, date or source; ≤ 50% shared words with the voice-over within ±2 s (captions excepted) |
| T7 | Parchment-and-script "old document" clichés | Period-true documents: column grids, rules, mastheads, period faces dated before the depicted year, letterpress irregularity, real paper tones. Quotes marked `real` (with a source) or `illustrative` (labelled). |
| T8 | Text anywhere | Inside the safe areas and the reserved text zone, never on the subject's face |
| T9 | Thumbnails with full sentences | ≤ 5 words (target 1–3); passes the 160×90 test; nothing in the bottom-right 20%×25% (the timestamp) |

## Gates
1. **G0: Package.** Write PACKAGE.json (template), with role specimens rendered at 1080p and on a phone
   (`package-specimen.png`). The user approves it once per show.
2. **G1: Text track.** For each video, write TEXT-TRACK.json: every on-screen text element with its
   role, text, in and out times, box, size, local background contrast, and the voice-over words around
   it. Captions come from the caption tool (`.vtt`).
3. **G2: Lint.** Run `scripts/pkg_lint.py PACKAGE.json TEXT-TRACK.json`. It must PASS.
4. **G3: Frames.** Render one hold frame per text element and check contrast with the
   motion-designer's `frame_tests.py`. Phone-size check at 390 px wide.
5. **G4: Documents and thumbnails.** Period documents: run the era check on faces and technology; mark
   each quote `real` or `illustrative`. Thumbnails: the 160×90 test, plus a grey-scale contrast ≥ 3:1
   between subject and background.

## Related skills
- `motion-designer` (shot text zones, overlay discipline)
- `typography-and-layout` (type craft)
- `auto-subtitles`, `embedded-captions`, `elevenlabs-speech-to-text` (caption timing)
- `infographic-designer` (labels inside charts)
- `map-designer` (map labels)
- `illustrate` (the wordmark)
