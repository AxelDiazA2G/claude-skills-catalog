---
name: infographic-designer
description: >
  MANDATORY before drawing any explanatory graphic inside a video made in code: counters,
  odometers, clocks, charts, live traces, rulers for scale, timelines, Isotype rows, diagrams,
  loops and flows, blueprints, cross-sections, cutaways, exploded views. It forces graphics out of
  the stock-infographic trap: gradient or 3D bars, pies, icons everywhere, legends, rainbow series,
  truncated baselines, too many numbers, glossy UI dashboards inside a period story, bouncy
  pop-ins, narration typed on screen, and charts parked over the action. Every graphic gets a
  one-idea spec (`GRAPHIC.json`) with honest axes, one highlight, direct labels, units, hold times
  and voice-over sync. `info_lint.py` must pass, and the graphic must live in the film's world
  (a diegetic surface or a navigated destination, drawn in the show's style and period). Use it
  whenever a video needs to show numbers, change over time, scale, how something works, or a
  sequence of events, or when someone says the charts look generic, cluttered, "PowerPoint", AI or
  out of place.
---

# Infographic designer: one idea, honest, in the world

## Why this exists

The Tacoma test's first clipboard covered the bridge. Its labels repeated the narration, and the user
said the UI was "in the way". The fix that worked (a wave page reached by a spring navigation, one
coral trace, direct labels, the time compression stated on the axis) is now a rule. The
research behind every number is in `references/infographic-research.md`; it covers Tufte, Mayer, Heer &
Robertson, the Economist/FT/EU chart guides, Isotype, the 1915 Joint Committee rules and the drafting
standards.

**Rule of authority:** a graphic without a passing `GRAPHIC.json` and `info_lint.py` does not go into a
shot.

## Banned defaults

| # | Banned | Replace with |
|---|---|---|
| I1 | A chart parked over the action as a UI panel | A diegetic surface in the scene (a ledger, drafting sheet, poster, gauge, ticker tape, notebook), or a destination the camera navigates to and leaves |
| I2 | More than one idea per graphic ("and" in the takeaway) | One takeaway sentence, then split the rest into the next beat |
| I3 | Legends | Direct labels at the end of each line or on each bar |
| I4 | Rainbow series | One accent series plus grey context (≤ 4 context series) |
| I5 | Gradient, bevel, glossy or 3D marks; pies and donuts | Flat fills from the scene palette; 2D bars from zero; Isotype rows |
| I6 | Scaled icons (a bigger coin means more money) | The same-size icon repeated (Isotype); cut the last icon at the fraction |
| I7 | Truncated bar baselines; a lie factor outside 0.95–1.05 | Zero baselines; a break glyph for lines when 0 is far away |
| I8 | Too many numbers | One hero number (≥ 120 px cap height at 1080p); the rest grey or cut |
| I9 | On-screen text repeating the narration | A keyword or the number only (Mayer's redundancy principle) |
| I10 | Bouncy pops, spins, particles, idle bobbing during holds | Draw-on, stamp or count, with ease-out. **Zero decorative motion while data is read.** |
| I11 | No units, no source, no time-compression note | A unit on every number or axis; a source line when it's a claim; a visible rate or year counter when time is compressed |
| I12 | Period anachronism (glow, drop shadow, glassmorphism, rounded-card UI, neon, donuts) in a historical setting | Period surfaces and conventions: ruled ledgers, single-stroke Gothic drafting letters, cyanotype or ink on linen, Isotype |
| I13 | Cutaways without conventions | 45° hatching on cut faces (adjacent parts opposite), phantom lines for absent parts, ghosted context at 20–35% |

## Gates

1. **G0: The idea.**
   - Write one takeaway sentence (no "and") and the narration line it supports.
   - Choose the **form** from the data:

     | Data | Form |
     |---|---|
     | Change over time | Line |
     | Comparing amounts | Bars from zero |
     | Counting | Isotype |
     | Part of a mechanism | Cutaway |
     | Sequence | Timeline |
     | Causal loop | Loop diagram |
     | Scale | Ruler next to a known object |
2. **G1: The surface.**
   - Pick where it lives: a diegetic object in the scene, or a navigated page (with its in and out
     transition, ≤ 0.55 s spring).
   - Match the show's look (simplification parity) and the period.
3. **G2: The spec.**
   - Fill `GRAPHIC.json` (template in `templates/`): data, series, highlight, labels with sizes,
     baseline, units, hold, voice-over keyword times, palette and surface.
   - Run `scripts/info_lint.py GRAPHIC.json`. It must PASS.
4. **G3: The build order.**
   - Axes or frame → data (drawn on, in reading order) → annotation of the key moment → hold.
   - Data transitions 0.5–1.2 s; change one attribute at a time; leave a trail when values move.
   - Counters use tabular digits with a fixed bounding box: count up in ≤ 3 s, then hold ≥ 1 s.
5. **G4: Sync.** Each mark lands within −3/+2 frames of its keyword in the voice-over. Use word
   timestamps, the energy envelope, or Rhubarb cues.
6. **G5: Review.** Render the hold frame, then check four things:
   - the motion-designer's `frame_tests.py`: the subject (the highlight) has the top contrast and the
     accent;
   - a squint test at 160 px;
   - REVIEW beside one reference from the research (Isotype, Economist, a 1940s drafting sheet);
   - the self-audit (I1–I13).

## info_lint.py checks (from the research's L1–L25)

- **Text and number size:**
  - text line height ≥ 40 px (FAIL under 32);
  - hero number ≥ 120 px cap height.
- **Series and labels:**
  - series ≤ 5;
  - exactly 1 highlight;
  - labels ≤ 6;
  - ticks ≤ 6 per axis;
  - 0 legends.
- **Honest axes:**
  - bars use a 0 baseline;
  - lines include 0 or a break glyph (Datawrapper's 50% rule);
  - lie factor between 0.95 and 1.05;
  - no area-scaled icons;
  - units present;
  - a time-compression note when time is compressed.
- **Timing:**
  - hold ≥ max(1.5 s, characters/15) + 0.5 s per comparison;
  - transitions 0.5–1.2 s;
  - each voice-over sync within −3/+2 frames;
  - count-up ≤ 3 s with a final hold ≥ 1 s.
- **Redundancy:** the on-screen text shares < 50% of its words with the voice-over.
- **Palette parity:** every colour comes from the look spec; no gradients on data marks.
- **Period flags (when `period` is set):** glow, drop shadow, rounded card, neon or donut are
  anachronisms.
- **One idea:** the takeaway contains no " and ".

Thresholds are starting points from the research. Tighten them per show; never loosen them to pass.

## Related skills
- `motion-designer` (navigation, look spec)
- `graphics-package-designer` (type roles, labels)
- `background-designer` (the surface's setting)
- `anatomy` (isometric machine figures; its craft rules for cutaway parts)
- `dataviz` and `animated-chart` (web and social charts, not in-world video)
- `fx-animator`
