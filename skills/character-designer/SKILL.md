---
name: character-designer
description: >
  MANDATORY before drawing any character, mascot, presenter, creature or person in code (SVG,
  fframes, canvas, HTML, Three.js), and before showing any character concept to a user. It forces
  the work out of the "stock vector" trap, where code-built characters default to a front-facing
  A-pose, a job costume as the identity, saturated primaries, a circle face with centred eyes,
  blush and freckles, shading bands on every limb, a heavy outline on every inner line and capsule
  limbs hung on a rig. It runs hard gates in order: hook first, a stock check against image
  search, period or setting shape language, shapes before rig, a designed face per character,
  flat colour with a detail budget, a muted palette with one accent, a 3/4 attitude pose, and
  pushed proportions. A lint script must pass, and a self-audit must be printed before any concept
  is shown. Use it whenever a character is designed, redesigned, critiqued or added to a cast, or
  when someone says a character looks generic, stock, clip-art, "AI", puppet-like, templated, or
  that all the concepts look the same. Works under asset-creator, which must hand all character
  work to this skill.
---

# Character designer: no stock characters, ever

## Why this skill exists (read this, it's the whole point)

On 2026-10-21 three "different" painter concepts were drawn carefully, through 3 passes, with
model-sheet checks and 4× close-ups. They still failed. Next to real cartoons (Gravity Falls, Hilda,
Samurai Jack, Over the Garden Wall) and an image search for "cartoon painter overalls vector", they
were indistinguishable from the stock results. The same failure was also visible across the three
concepts, which were one body with three hats. See `references/why-stock-example.png`.

The failure was not effort or polish. It was **process order and defaults**:

- the costume was designed, not the person;
- the body was assembled from rig capsules;
- every surface was "rendered";
- the same face template was reused.

Careful work on a stock template produces a careful stock character. This skill makes the
non-stock decisions happen **first** and makes them **checkable**, so they can't be skipped.

**Rule of authority:** the gates below are not suggestions. A character that hasn't passed a gate
does not proceed to the next one, is not shown to the user as a concept, and is not handed to the
animator. If time is short, cut the number of concepts, never a gate.

## The banned defaults (if you see any of these in your work, stop and redesign)

| # | Banned default | Why it reads as stock | Replace with |
|---|---|---|---|
| B1 | Front-facing, symmetric A-pose as the main design view | Stock and clip-art poses; no attitude | A 3/4 view in an attitude pose with a clear line of action |
| B2 | The job costume as the identity ("painter = overalls + cap + brush") | Every stock result for the job looks like this | A person-defining hook. The costume supports it, never replaces it. |
| B3 | Circle head, two oval eyes centred, nose bump, U-smile, blush dots, freckles | The universal vector-face template | A face designed per character from the placement chart (`references/faces.md`) |
| B4 | Shadow crescent plus highlight band on every limb or part | The Freepik/stock render finish | Flat colour. At most one designed shadow shape per mass, none on limbs. |
| B5 | Saturated primaries (pure blue denim, hot pink, pure red) on the body | Toy and stock palettes | A muted, harmonious palette from references, plus exactly one accent |
| B6 | A heavy outline on every inner line (sticker look) | Clip-art | One thin consistent line (about 0.3–0.5% of figure height), or no line with value separation |
| B7 | Capsule/tube limbs hung on joints as the design | Puppet look; reveals the rig | Designed silhouette shapes first, then cut into parts |
| B8 | Even ladder of sizes (head ≈ torso ≈ legs, all medium) | No hierarchy, nothing to remember | One dominant shape and big/medium/small contrast, with one proportion pushed ≥ 30% |
| B9 | Detail sprinkled everywhere (laces, buckles, freckles, spatter, pencils, stitching) | Busy and generic; noise instead of identity | A detail budget of ≤ 5 identity details, clustered where the eye goes |
| B10 | Concepts that differ only in hat, colour or head size | One concept, many costumes | Concepts that differ in hook, shape language and face |
| B11 | Reusing one face or body template across a cast | A cast of clones | Each character gets its own shapes, face chart and proportions |

## The gates (in order; each produces a file; each has a pass test)

Work in `assets/<character>/`. The templates are in `templates/`.

### G0: Brief and evidence
**File:** `BRIEF.md` (template: `templates/BRIEF.md`).

**What it covers:**
- who the character is as a *person* (want, fear, one contradiction), not their job;
- their role in each shot, with the largest and smallest on-screen size;
- period and setting;
- 3–5 readable signals.

**References.** Collect at least 8, in three groups:
- at least 3 from **real cartoons** with a comparable role or tone;
- at least 3 from **period or setting art** (for the shape language);
- at least 2 from **real photos** of the costume or job.

Give links or screenshots, and for each one a line on what to take from it.

**Pass test:** the brief describes the person in one sentence without naming their job.

### G1: The stock check (do this before designing)
**File:** `STOCK-CHECK.md` plus a screenshot (`stock.png`).

**What to do:**
1. Image-search `cartoon <subject> character` and `<subject> vector illustration` (built-in browser,
   Bing Images works).
2. Screenshot the results grid.
3. Write the 5 most common traits (pose, palette, costume, face, finish). Those are now **banned
   for this character**, on top of B1–B11.

**Pass test:** the 5 banned traits are written down, specific to this subject.

### G2: Shape language from real art
**File:** `SHAPE-LANGUAGE.md` plus a reference sheet.

**What to decide:** pick the source art for the shape language from the period or setting
(`references/shape-languages.md` lists sources). Then write:
- the dominant shape family and the secondary one;
- 3 shape rules taken from the source (e.g. WPA posters: "flat masses, no interior modelling,
  silhouettes cut against a light ground, muted earth palette, hands and tools enlarged");
- the line rule;
- the corner rule.

**Pass test:** a stranger could tell which source the rules came from.

### G3: The hook
**File:** `HOOK.md`.

**What to write:**
- One sentence naming the single big graphic idea a viewer would draw from memory. Examples:
  - Hilda: blue hair mass plus red block boots;
  - Dipper: cap over a big head on a small body;
  - Aku: a flame-and-trunk silhouette.
- Name the dominant shape (≥ 35% of the silhouette area, or the top read at 64 px) and the
  proportion pushed ≥ 30% beyond realistic.

**Pass test (eyes-closed test):** reading only HOOK.md, could someone draw a recognisable
thumbnail? If the hook is a garment ("overalls"), it fails B2.

### G4: Silhouettes (shapes first, no rig)
**File:** `silhouettes.png` with ≥ 20 thumbnails.

**What to draw:**
- Draw them as **designed paths**: free curves, straights against curves.
- **Not** as capsules between joints, and no rig yet.
- Vary the hook execution, the mass distribution and the line of action.

**Pass tests:**
- At 64 px tall, at least 5 are clearly different characters, not the same body.
- `scripts/char_lint.py --silhouette` reports a dominance score ≥ 0.35 and a ladder score ≥ 0.25 on
  the picks (see Lint).

### G5: Three concepts that differ in kind
**Files:** `concepts.png` (3 concepts × [3/4 attitude pose, silhouette, greyscale, smallest use
size, largest use size]) plus `FACE-CHART.md` per concept.

**What each concept needs:**
- its own hook execution;
- its own shape language emphasis;
- its own face (placement chart: eye spacing as a fraction of head width, feature-cluster height,
  eye size, eye type, brow type, nose type, mouth type, jaw shape; see `references/faces.md`);
- flat colour (B4);
- a muted palette with one accent (`references/palettes.md`);
- a thin line or no line (B6);
- a detail budget of ≤ 5 (list them).

**Pass tests:**
- Lint passes on every concept SVG.
- The face charts differ by ≥ 2 categorical fields (eye type, brow type, nose type, mouth type,
  jaw) **and** ≥ 15% on eye spacing or cluster height between every pair of concepts.
- At least 2 of the concepts are in a 3/4 view.

### G6: Side-by-side review (before showing the user)
**File:** `REVIEW.png` (concepts next to 3 real-cartoon references **and** the stock grid from G1)
plus `SELF-AUDIT.md`.

**What to do:** fill `templates/SELF-AUDIT.md` honestly. Every B-item and every G1 banned trait
gets a line: PASS or FAIL, with evidence.

**Pass test:** zero FAILs, and the honest answer to "could this concept sit inside the stock grid?"
is no.

**Only now** are concepts shown to the user, together with REVIEW.png and the audit summary.

### G7: Model pack (after the user picks)
Hand over to `asset-creator` for:
- the turnaround (3/4 first, then front, side and back);
- 10 expressions designed from the face chart;
- the hand bank;
- the mouth bank;
- the colour model;
- rig cutting, with circular joints hidden under the costume.

Re-run lint and the stock check on the final model sheet.

## Extensions (forced when they apply): `references/extensions.md`
- **A real person (caricature):** gates CA1–CA3. These cover likeness from 8–15 photos, a push of
  +25–40% on one relationship, and the ethics and legal check: no protected-trait mockery, unmistakably
  cartoon, no voice clones, even-handed across parties.
- **Crowds or armies:** gates CR1–CR3. These cover a base kit with head and torso variation, seeded
  instancing with no neighbour twins, LOD tiers down to a silhouette band, and rank-wise marching.
- **Animals:** they go through G1–G6 too, plus species identifiable from the silhouette.
- **A recurring character across eras:** the identity lock (face, proportions, one accent colour in the
  same zone, a silhouette hook), 3–5 era signals checked against primary costume sources, and the
  cliché tests.

## Lint (forced, automatable)

`scripts/char_lint.py concept.svg [--json concept.json] [--fig-height-px N] [--silhouette]` renders
the SVG with headless Chrome and checks:

| Check | Fails when |
|---|---|
| **Fill palette** | More than 12 distinct fill colours, or more than 2 high-saturation fills (HSV S > 0.75 and V > 0.6). The accent counts as 1. |
| **Shading bands** | Any hue appears in more than 3 lightness variants (the per-limb shadow-plus-highlight finish, B4) |
| **Line weight** | The median outline stroke is above 0.6% of figure height (B6) |
| **Symmetry** | The silhouette mask is ≥ 0.92 identical to its mirror (front-facing A-pose, B1). Warns at ≥ 0.85. |
| **Dominance** | The largest single filled region (merged by colour) is under 20% of the figure area. Warns under 30%. |
| **Ladder** | The vertical width profile is too even: the coefficient of variation of row widths is under 0.25 (B8) |
| **Detail budget** | More than 25 small shapes (< 0.15% of the figure area each) (B9) |
| **Face template** | With `--json`, a face chart that matches another concept's chart within tolerance (B3, B10, B11) |

Exit code 1 on any FAIL. Paste the report into SELF-AUDIT.md. The thresholds are starting points
from the 2026-10-21 failure; tighten them per project, never loosen them to pass a design.

## How to present concepts to the user (required format)

1. **Silhouette sheet** (G4): one line on the direction picked and why.
2. **Concept sheet** (G5): for each concept, its hook sentence, shape-language source, face chart
   summary, and detail budget list.
3. **REVIEW.png** (G6): the concepts beside real cartoons and the stock grid, with an honest
   one-paragraph verdict.
4. **The self-audit summary**, then your recommendation and its trade-off.

Never present a concept without REVIEW.png. The user judges against real cartoons, and so must you.

## When a user says "they all look the same" or "it looks stock"

Don't polish. Return to G1–G3. Most often the hook is missing or is a garment (B2), and the face is
a template (B3). Show the side-by-side first, name the causes from the table, then redesign from
the hook.

## Related skills

- `asset-creator` (model pack, rigging cuts, environments; it must route character design here)
- `motion-designer` (style frames, look spec, simplification parity)
- `animator` (performs the rig)
- `anatomy` (its dense-detail rules apply to props and machines, not characters)
- `critique` (scoring renders)

References in `references/`:
- `case-studies.md` (what each reference show does, and what to take);
- `faces.md` (the face-design system and charts);
- `palettes.md` (muted palettes and the accent rule);
- `shape-languages.md` (period and setting art sources);
- `failure-catalog.md` (every failure with its detection and fix);
- `character-research.md` (sourced research).
