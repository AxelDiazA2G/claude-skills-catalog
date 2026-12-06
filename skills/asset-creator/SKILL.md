---
name: asset-creator
description: >
  Design and build animation-ready assets in code (hand-authored vector: SVG, or fframes `svgr`,
  canvas or HTML): characters with model sheets (silhouette exploration, turnaround,
  expressions, hand and mouth banks, colour model) and rig-ready parts with pivots; props; and
  environments as a consistent kit (skies, clouds, trees, water, mountains, rocks, architecture
  with human-scale detail), all checked at the size they appear on screen. Use this whenever a
  video, explainer or game needs characters, props or backgrounds drawn in code, or when the
  user says the character looks poor, stick-figure, clip-art or generic, or that the
  backgrounds or surroundings look careless, flat, empty or "AI", even if they don't say
  "asset". Builds what the motion-designer's ASSET-LIST asks for, follows its LOOK-SPEC and
  WORLD-RULES, and hands rig-ready parts to the animator skill.
---

# Asset creator: characters, props and worlds that look designed

Careless code assets have recognisable tells:

- stick limbs and mitten hands;
- one outline weight everywhere;
- a circle head with dot eyes;
- a gradient sky with three-ellipse clouds;
- triangle trees;
- a flat water rectangle;
- an engineering structure with nothing at human scale.

Each has a documented professional fix, and this skill applies them. The research behind every rule,
with sources and numbers:

- `references/character-research.md` (characters);
- `references/environment-research.md` (worlds).

Read the relevant section before you design, not after.

## Where this sits in the crew

- **Input:** the motion-designer's `ASSET-LIST.md` (what, which shots, on-screen sizes, states, moving
  parts), plus `LOOK-SPEC.md` and `WORLD-RULES.md` (palette, light, line tiers, shape families, detail
  gradient).
  - If those don't exist, write a minimal version first. Building assets without a look lock is the
    "designing along the timeline" failure.
- **Output:**
  - asset code;
  - a **model sheet** per character;
  - a **kit sheet** per environment;
  - a **rig manifest** for the animator (parts, pivots, parents, angle limits, swap sets).
- **Not here:** timing and acting. Build the poses and swaps the animator needs; the animator performs
  them.

## Workflow (every asset)

1. **Brief and research.**
   - Write down who or what the asset is, the period, and its function in the story.
   - Collect references: primary first (archive photos, museum objects, period art), then secondary.
   - Pull 3–5 readable signals per character (costume, prop, silhouette feature) and drop the rest.
   - For history pieces, consider taking the shape language from the period's own art, as Cartoon Saloon
     took Kells spirals, Pictish marks and woodblock prints.
2. **Silhouettes first.**
   - Draw 15–30 tiny black silhouettes on one sheet (the script does the layout).
   - Narrow to 3–5.
   - "If the overall shape is not appealing, the details inside it can't save it" (Duolingo's Duo
     redesign).
3. **Construct on a line of action.** C, S or I first, then masses, using big/medium/small shapes in
   roughly 1 : 1.6 : 2.6 steps. Avoid "the ladder" (evenly spaced, equal sizes). Set straights against
   curves. Give every joint a different tilt.
4. **Develop 3 concepts** that are structurally different, not recolours. Put them on one sheet at
   final use sizes.
5. **Decide** (motion-designer or user), then build the full model pack and rig parts.
6. **Run the anatomy craft pass** (below), then **inspect at use size** with the four tests, plus 4×
   junction crops. Fix the single worst failure each pass. Three passes at most: a pass that changes
   nothing means the concept is wrong.
7. **Hand off:** the model sheet PNG, the asset code, and `RIG.json` (see the animator skill for the
   schema).

`scripts/sheet.py` lays out SVG figures into an HTML contact sheet. It covers concept grids, model
sheets, silhouettes, greyscale and use sizes on a sky swatch, and renders it with headless Chrome.
Render through the target renderer too (fframes `frame`) before hand-off, because browsers and resvg
or Skia differ on edge cases.

## Characters

> **STOP: character design is not done here.** Every character (designed, redesigned, or added to a
> cast) first goes through the `character-designer` skill: gates G0–G6 (brief, stock check, shape
> language, hook, silhouettes, three concepts that differ in kind, a side-by-side review with
> `char_lint.py` passing and SELF-AUDIT.md filled). This skill picks up only at G7, after the user
> has chosen a concept. It then builds the model pack, rig cuts and swap banks below. Showing a
> character concept that hasn't passed character-designer is a process failure, whatever its polish.

**Avoid the stock template.** A code-built character falls by default into the stock-vector look:

- front-facing A-pose;
- saturated primary colours;
- a job costume as the identity;
- a circle face with centred eyes, blush and freckles;
- a highlight and shadow band on every limb;
- a heavy outline on every inner part;
- capsule limbs hung on a rig.

That look reads as clip art even when it is carefully made. Before building:

1. **Hook first.** In one sentence, name the single big graphic idea a viewer would draw from memory
   (Hilda: blue hair mass plus red block boots; Dipper: cap over a big head on a small body; Aku: a
   flame-and-trunk silhouette). There must be one big shape that dominates, not a ladder of medium
   shapes.
2. **The stock check.** Image-search "cartoon <subject> character" and look at the results. If your
   design could sit among them, it fails. Design a *person*, not a *job*.
3. **Take the shape language from real art of the period or setting**, not from vector defaults. For
   example:
   - for 1930s–40s America: WPA posters, Fleischer cartoons, Charley Harper;
   - Cartoon Saloon took Kells and Pictish art.
4. **Design shapes first, then cut parts.**
   - Draw the silhouette as designed paths (freehand-style curves, straights against curves).
   - Then split it into rig parts with circular joints hidden under costume.
   - Never assemble a character from capsules and call that the design.
5. **Flat colour by default.**
   - At most one designed shadow shape per mass, and no highlight bands on limbs.
   - A detail budget of at most 5 identity details.
   - Anatomy's "many small precise parts" applies to machines, props and structures, **not** to
     characters. For characters, simplify "as if you had to hand-draw every frame."
6. **Design the face per character** with a feature-placement chart (eye spacing, cluster height, eye
   size versus head). Never reuse a face template across a cast or across concepts.
7. **Muted, harmonious palette** from the period or setting references, plus one accent.
8. **Lead with a 3/4 view in an attitude pose.** The front view comes with the turnaround.
9. **Push one proportion at least 30% past realistic.**
10. **Line:** one thin consistent line (about 0.4% of figure height) or none. Not a heavy outline on
    every inner part.

Concepts must differ in **hook, shape language and face**. Three hats on one body is one concept.

**Proportions by style:**

| Style | Head-heights tall |
|---|---|
| Chibi | 2–3 |
| Cute | about 3 |
| Kids | 3–4 |
| Explainer / TV adult | 4–6 |
| Realistic | about 7–7.5 |
| Heroic | 8+ |

Wider gets bigger as the figure gets taller. Explainer heads are large so faces read on phones.

**Shape language:**

- **circle:** friendly, soft;
- **square:** stable, dependable;
- **triangle:** energy, danger.

Pick one dominant shape and one secondary.

**The model pack** (deliver all of it for any character that acts):

- **Turnaround:** front, 3/4, profile and back, with horizontal guides at eye, shoulder, hip, knee and
  foot. Show one bent limb against one straight one.
- **Expressions (10 for a speaking character):**
  - neutral or listening;
  - joy, sadness, anger, fear, surprise, disgust;
  - thinking or skeptical;
  - determined;
  - blink.

  Show each in front and 3/4. Design each expression individually (TED-Ed practice).
- **Hand bank (12 per hand, front and palm views):**
  - relaxed, open or presenting, fist, point;
  - grip on a cylinder, pinch, flat or waving, thumbs-up;
  - counting, holding a prop, resting on a surface, palm-up "explain".

  Use 4 fingers by Western convention (3 reads as non-human). Fingers wrap around props instead of
  making a fist. Hands at about 1.1× scale read with presence.
- **Mouth bank:**
  - the Preston Blair 10 plus rest (AI, E, O, U, etc, L, WQ, MBP, FV, rest);
  - or Rhubarb's A–F plus G, H, X (map: A=MBP, B=etc, C=E, D=AI, E=O, F=U, G=FV, H=L, X=rest);
  - smile and frown variants of the 4 most common shapes;
  - a separate jaw.
- **Eyes:** 3 layers per eye (white, pupil, lid). The lid cuts the pupil when it closes. Lower outer
  corners read alive; almond eyes read dead.
- **Colour model:**
  - per region: base, shadow and highlight hex, line colour, eye white;
  - shadow = base shifted toward the ambient hue, 15–25% darker, never grey or black;
  - highlight = 10–15% lighter, warm toward the key light;
  - two tones (base and shadow) read cleanest at small size.
- **Pose sheet:** 6–10 attitude poses (idle, gesture, walk, react, signature), each with its own line of
  action and no twinning.
- **Size line-up** against the rest of the cast, and **do/don't** pairs for this design's likeliest
  errors.

**Line weights** follow three tiers: silhouette heaviest (and heavier at the bottom of masses), then
subdivisions, then details tapering to points. The default ratio is outer 1.0 : inner 0.6 : detail
0.35, in **screen px at final resolution**, so lines don't fatten or vanish when a figure scales. The
alternative is no outlines at all, with fills separated by value; then the greyscale test is mandatory.

**Minimum feature sizes in a 1080 px-wide delivery** (derived from phone acuity; treat as floors):

- eye dot ≥ 12 px;
- eye-to-brow gap ≥ 8 px;
- talking mouth ≥ 30 px wide;
- any interior detail meant to be seen ≥ 8 px (smaller is texture);
- outer stroke ≥ 4 px;
- a head that must act ≥ 8% of frame height.

## Rig-ready construction (what the animator needs from you)

- **Every moving part is its own element with a named pivot.** A part can only move if it's separate;
  a fused path moves as one.
- **Parts are drawn complete and overlapping**, not traced as they look in the model ("a common mistake
  is to trace the part just as it appears", Toon Boom).
- **Joint ends are circles centred on the pivot**, with radius ≥ the limb's half-width there. The
  child's circle sits under the parent's, or over it for elbows seen from the front. Hide seams under
  sleeves, cuffs, collars, belts and boot tops wherever the costume allows.
- **Limbs have mass and taper.** Wide at shoulder and thigh, narrowing to wrist and ankle, with one
  straighter side against one curved side (shin against calf). Never a constant-width stroke unless the
  style is deliberately rubber-hose.
- **Hands, mouths, eyes and head views are swap sets** (drawing substitution), not deformed geometry.
  Fingers are not separate bones.
- **Hierarchy and layer order (back to front):**
  1. far arm (upper → fore → hand);
  2. far leg;
  3. pelvis and torso;
  4. near leg;
  5. back hair;
  6. neck and head;
  7. face (ears, nose, mouth, eye white → pupil → lid, brows);
  8. front hair and cap;
  9. near arm;
  10. the prop in the near hand.

  Mirror the order on a flip.
- **Angle limits** for each joint go into `RIG.json` (for example, knee 0–135°, elbow 0–150°, never
  hyper-extended), and the feet get IK targets.
- **Test extreme poses** on the model sheet (full crouch, arms overhead, reach across the body) before
  hand-off. Breaks show up there, not in neutral.

## The anatomy craft pass (mandatory, every asset; without anatomy's camera)

Every asset goes through the `anatomy` skill's craft discipline. For **characters**, the pass checks
construction quality only: clean joints, lines that resolve, correct depth order, volume and contact.
It does *not* license adding detail. Characters follow the flat, hook-first rules above; dense
precise detail belongs on props, machines and structures. Read its `SKILL.md` "Craft rules"
and `references/craft.md` §1–5 before building.

**What you don't take from anatomy:**

- the isometric projection;
- the framed "Fig n" card;
- interactivity;
- WebGL.

Assets live in the **shot's own camera**: the perspective, side or front view the motion-designer's
shot list sets. Anatomy contributes how things are *made*, not where the camera sits.

1. **Read the real thing; truth first.** Collect real dimensions and construction from references,
   then build it the way it is really built.
   - A bridge has plate girders with stiffeners and rivet lines, cable bands, hangers with clamps,
     curbs, sidewalks, a railing with posts, lamp standards and expansion joints.
   - A painter's overalls have bib, straps, buckles, pocket, seams, rolled cuffs and spatter.
   - A pail has a rim, a wire bail with ears, and a drip.
2. **A parts list before geometry.**
   - Hero props and structures in a close shot: 40–80 parts.
   - A character: 30+ parts (costume pieces, fasteners, seams, accessories), plus its swap banks.
   - Every part sits on another part. Nothing floats.
3. **Solids, not wireframes.** Every part is filled and painted in true depth order (sort by real
   depth; split anything that wraps another part into a back half and a front half). Things in front
   hide things behind. No see-through edges.
4. **Tone hierarchy.**
   - Base and ground are low, structure is mid, the subject is high.
   - **Exactly one lit accent** per frame: the part the viewer should watch.
   - Each part gets four tones (lit face, side, shadow, edge or bevel highlight), derived from the
     scene light object.
5. **Small, precise detail; never noise.**
   - Bevels on edges.
   - Grooves inset from edges.
   - Fasteners (rivets, screws, buttons) as dots with a ring.
   - Seams that wrap corners.
   - Every detail belongs to a part.
6. **Lines resolve.**
   - Every line ends on something: an edge, another line or a terminal dot.
   - A texture (rivet row, seam, rib, plank line, wave band) ends on a real edge or fades out. It never
     stops mid-surface.
   - Curved surfaces shade smoothly, never in a tone staircase.
7. **Volume.**
   - Real thickness on every slab, rail and girder.
   - Contact shadows where things touch the ground.
   - A soft halo or occlusion under lifted things.
8. **Two looks.**
   - At **1×** the asset reads as one clear thing.
   - At **4×** every region still has something true to find. A bare face or an empty corner is
     unfinished work, not calm.
   - Detail density still follows the focal gradient: background assets are simpler, but they are
     never careless.
9. **Verify like a critic.**
   - Render 4× crops of every junction: joint, cuff, buckle, cable band, girder seam, lamp arm, the
     place where water meets a pier.
   - Read every PNG.
   - Fix lines that end in the air, parts that sink into each other, and tone staircases.

The pass is part of the asset gate: no asset goes to the animator or into a shot until its 1× and 4×
sheets are read and clean.

## Environments: build a kit, not pictures

> **STOP: environment design is not done here.** Every background, set or environment first goes
> through the `background-designer` skill: gates G0–G7 (place research, stock check, art direction,
> value thumbnails, layout, colour key, kit, style frame with `bg_lint.py` PASS and SELF-AUDIT.md).
> The recipes below are the kit-building reference that skill points to. They are not a shortcut
> around its gates.

**The kit contract:**

1. **Colours are tokens.** Assets take `plane` and `light` and derive their colours. No hex values are
   baked into an asset.
2. **One global light object per scene** (`azimuth`, `elevation`, key colour, fill colour, haze
   colour). Lit edges, cast shadows, cloud lit sides and water glints all derive from it. Never write
   "highlight on the left" inside an asset.
3. **One stroke policy per depth plane** (for example, outlines on the action plane, none beyond).
4. **A fixed angle and radius vocabulary**, and size tiers of 1 : 0.5 : 0.2.
5. **Seeded variation:** height, lean and lobe count vary ±10–25% per instance, so neighbours never
   twin.
6. **World units** (metres or feet), placed by depth, so scale and parallax come out right.
7. **A kit contact sheet** with every asset on every plane, used as a QA gate.

**Depth planes** (default 5):

| Plane | What lives there | Parallax factor (action plane = 1, factor = d₀/d) |
|---|---|---|
| FG overlay | Dark, low-detail framing silhouettes | 1.4–2.0 |
| Action plane | The subject: highest contrast and detail | 1.0 |
| Midground | The setting | 0.5–0.7 |
| Far BG | Hazed ridges or a mountain | 0.15–0.3 |
| Sky | Gradient and clouds as their own layers | 0–0.05 |

A rotating pan gives no parallax; trucking does. Watch evenly spaced verticals (cables, posts, lamps)
for strobing in pans. Stagger them, or check the pan speed against the spacing.

**Atmospheric perspective** is exponential: mix each plane toward the horizon-sky colour by
`t = 1 − e^(−βd)`. Darks lighten fastest. Defaults:

| Plane | Mix toward horizon-sky | Saturation (% of foreground) |
|---|---|---|
| Action | 0–10% | 100% |
| Midground | 25–40% | about 85% |
| Far ridge | 55–70% | about 60% |
| Distant mountain | 75–88% | about 40%, falling to 25% |

Mountain bases are paler than their peaks. Distant blues are greyed, not saturated.

**Value by plane angle (Carlson):** sky lightest, then flat ground or water, then slopes, then uprights
(trees) darkest. It holds best under overcast. The subject owns the frame's extreme values; the
background's own value range stays under about 60% of the subject's.

**Nature recipes** (details and sources in `environment-research.md` §3):

- **Trees:**
  - conifers are 5–9 drooping, asymmetric tiers with a narrow, often bent spire;
  - 1–3 sky holes in the upper half;
  - 3 values (shadow mass, mid tier tops, lit tops on the light side only);
  - forest walls merge into one dark mass with a serrated top and spires varying ±30%, not rows of
    separate trees;
  - broadleaf trees are clumped crowns with sky holes and leaves as clusters of tone;
  - never triangles.
- **Clouds:**
  - lobed tops and **flat bases** on one receding plane;
  - lit top, mid sides, darkest base;
  - more broken contours on the lit side;
  - smaller, flatter and closer together toward the horizon;
  - cool grey or purple-grey shadows;
  - a mix of hard and soft edges;
  - match the cloud type to the weather (an overcast deck is stratus bands with ragged dark undersides,
    not fair-weather cumulus).
- **Water:**
  - darker than the sky;
  - lighter far than near;
  - 3–5 horizontal bands that thin toward the horizon;
  - reflections on verticals dropped from each point, sliced by wave bands;
  - glints only at the sun's azimuth;
  - foam only where something disturbs the water (piers, shore, crests);
  - current slicks as long smooth streaks.
- **Mountains:**
  - the ridge line is the main shape, asymmetric, with one dominant peak;
  - snow is a ragged shape following the gullies, not a cap;
  - two tones, a lit plane and a shadow plane, split at the ridges;
  - the base fades into haze.
- **Rocks:** angular, with a lit top plane, a side plane and a contact shadow; in clusters of 3–5 at
  mixed sizes; a wet dark band at the waterline.

**Human-scale cues:** structures read as models unless known-size objects are present.

| Cue | True size |
|---|---|
| Curb | 6–8 in |
| Railing | 3–3.5 ft |
| Lamp standard | 25–30 ft |
| 1930s car | 16 ft long |
| Person | about 5.75 ft, eyes on the horizon at standing camera height |

Repeat them along the depth axis; their shrinking spacing gives scale for free.

**Detail density** peaks within about 15% of frame width of the focal point and falls to about 25% of
that at the edges. Rows of fine detail (rivets, posts, cables) thin out or merge into a tone with
distance. Put detail where the light falls (Earle).

**Texture:** one family per film, stable over time, with its amplitude below the value step between
planes.

## The four tests (every asset, every sheet)

1. **Silhouette:** solid black on white. Identity and pose read; limbs are clear of the body where the
   gesture lives.
2. **Greyscale:** skin, hair, clothing and background separate by value, not only hue. At 100 px wide
   the face still reads.
3. **Use size:** render at the smallest and largest on-screen sizes from the asset list. Check the
   feature-size floors above.
4. **In context:** place the asset in an approved style frame. It shares the frame's abstraction level
   (simplification parity), light direction and line tiers.

Run `motion-designer/scripts/frame_tests.py` on the in-context frame for value groups and focal
contrast.

## Anti-patterns → fixes (quick table)

| Tell | Fix |
|---|---|
| Stick or constant-width limbs | Tapered masses, a straight side against a curved side, sleeve and cuff overlaps |
| Mitten or blob hands | Hand bank, 4 fingers plus thumb, wrapped grips |
| One outline weight | Three tiers in screen px, or no outlines with value separation |
| Symmetric pose | Contrapposto; every joint a different angle; head tilt |
| Details before silhouette | Silhouettes first, tested in black |
| Gradient sky plus ellipse clouds | Sky ramp and cloud layers in perspective with flat bases and three tones |
| Triangle trees | Tiered, drooping, asymmetric conifers merged into walls; clumped broadleaf trees |
| Flat water | Bands, sliced reflections, glints at the sun only, foam at disturbances |
| Same contrast at every depth | Exponential haze per plane |
| Even spacing ("the ladder"), twinning | Seeded variation; big/medium/small |
| Empty structure | Curbs, railings, lamps, cars and people at true size |
| Light from different directions | One global light object |

## Related skills

- `motion-designer` (directs; supplies the asset list and look lock)
- `animator` (performs the rig)
- `anatomy` (isometric explainer figures; its craft rules apply to props and machines: many small,
  precise parts; four-tone shading; correct painter's order)
- `illustrate` (logos and marks)
- `set-design` and `lighting-design` (real-world staging and light)
- `fframes-video` and `hyperframes` (renderers)
