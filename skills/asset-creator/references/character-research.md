# Character design for 2D / vector animation — grounded practice

Research for a skill that stops an AI from drawing stick-figure clip-art characters.
Compiled 2026-10-21 from web sources.

**Labels:**
- **[S]** means documented: the source states it directly (studio docs, the studio's own blog, a named practitioner, or a standard textbook).
- **[H]** means an industry heuristic: widely taught, but either the source is secondary (a tutorial or student blog) or the claim is my own synthesis or derivation. Derivations are marked "(derived)".

Where no source gives a number, this file says so instead of inventing one.

---

## 0. The one-paragraph version (for the skill header)

A professional character is built from **a line of action first**. Rounded masses go on that line. Then come contrasting **big / medium / small** shapes, with **straights set against curves**. A **dominant shape type** carries the personality.

The design is proven by a **black-silhouette test** and a **grayscale value test** at small size. It ships with a **turnaround**, an **expression sheet**, a **hand sheet**, a **mouth chart** and a **colour model** (base + shadow + highlight per region, with hex codes).

For rigging, it is broken into **complete, overlapping parts with round joints**. Fingers stay on one hand drawing, and there is a bank of hand and mouth swaps.

Stick limbs, single-weight outlines, mirrored poses, tangents and evenly spread detail are the tell-tale failures. Each one has a named fix (§6).

---

## 1. Process

### 1.1 Brief and research
- **[S]** At TED-Ed, the director supplies the script and brief. The designer imagines each character as a person, often by relating them to people they know. Research is called *"the most important part as it lays the foundation of the design."* The team built Pinterest boards (for example, Charley Harper's bird illustrations) and studied video of each bird's movement and mannerisms. — TED-Ed blog, "Character design 101" (2018): https://ed.ted.com/blog/2018/02/28/character-design-101-how-to-infuse-a-drawing-with-personality
- **[S]** At TED-Ed, *the motion and animation method set the design limits from the start.* The birds had to be "made of simple shapes, yet showcase the unique patterns each bird has." — same source.
- **[S]** Cartoon Saloon starts from period and indigenous visual sources:
  - *The Secret of Kells*: the Book of Kells was "the basis of the shape language," including the spirals that formed Brendan's cape. — IndieWire: https://www.indiewire.com/influencers/wolfwalkers-tomm-moore-ross-stewart/
  - *Wolfwalkers*: Art Nouveau and Pictish markings for the wolf characters. — Variety: https://variety.com/2020/film/spotlight/wolfwalkers-tomm-moore-1234768028/
  - *Song of the Sea*: pre-Pictish rock drawings. — Variety review: https://variety.com/2014/film/festivals/film-review-song-of-the-sea-1201310423/
  - **Takeaway for period costume:** the art style of the period (vase painting, manuscripts, woodblock) can supply the shape language, not just the costume details.
- **[S]** At Duolingo, character research also covers *world-building*. One character (Vikram) was "much less understood by audiences and even our art team," so the intern designed his apartment to define him. — https://blog.duolingo.com/designing-new-characters-internship
- **[H]** Period costume reference: gather primary sources first (museum objects, period art), then secondary sources (reconstructions). Simplify to **3–5 readable costume signals** per character (for example: chiton drape + himation colour + sandal straps + hair band). Drop the rest. (Synthesis. No source gives a count.)

### 1.2 Thumbnails and silhouette exploration — how many
- **[H]** Typically **15–30 quick silhouettes**, narrowed to **3–5** for development. Draw them on one sheet at the same scale so you can compare them. — VSquad: https://vsquad.art/blog/articles/character-concept-art-a-step-by-step-process-for-3d-games/
- **[H]** Thumbnails should be small enough to fit "dozens" on a page, at about **≤1 minute each**. — 99designs: https://99designs.com/blog/art-illustration/character-design/
- **[H]** Work in stages:
  1. Block outer silhouettes.
  2. "Dress" them with interior shapes while narrowing the options.
  3. Refine.
  — Cristina Teaching Art: https://www.cristinateachingart.com/silhouette-principle-how-to-make-your-art-clear-and-appealing/
- **[S]** In Duolingo's "Reshaping Duo," the silhouette came first: *"if the overall shape is not appealing, then the details within that shape can't compliment it successfully."*
  - The team explored many shapes before choosing one. Only then was the owl given movement and a slight ¾ turn ("his best angle").
  - Iteration took **months**, with progress shared with the whole team **daily**. Feedback either sent the work back to sketches or forward to a revised vector draft.
  - Source: https://blog.duolingo.com/reshaping-duo/

### 1.3 Shape language
- **[H]** The near-universal teaching:
  - **Circle** = friendly, safe, soft, young (Mickey, Baymax, Kirby).
  - **Square** = stable, dependable, stubborn (Carl in *Up*; mentors and protectors with blocky torsos).
  - **Triangle** = energy, danger, cunning, speed (Scar vs round Mufasa; Tom vs round Jerry).
  - One **dominant** shape sets the first read and a **secondary** shape adds depth. You can break the rules on purpose (for example, a round villain).
  - Sources: CGWire https://blog.cg-wire.com/character-shape-language/ ; 3dsense https://3dsense.net/blogs/shape-language-in-character-design-communicating-through-geometry
- **[S]** Wikipedia says Carl Fredricksen is "only three heads high." The "square = past, circle = future" rule for *Up* appears only on fan wikis and is unverified. Don't cite it as Pixar doctrine. — https://en.wikipedia.org/wiki/Carl_Fredricksen
- **[S]** Cartoon Saloon (*Wolfwalkers*) used shape language at the level of the whole world: "straight lines and confined world of the city" against "free-flowing organic" forest, with characters given "really opposite shapes." — Animation Magazine: https://www.animationmagazine.net/2020/06/annecy-tomm-moore-reveals-inspirations-behind-cartoon-saloons-wolfwalkers/ ; Variety (above).
- **[S]** Duolingo: *"Duolingo characters are constructed of simple geometric building blocks."* New silhouettes are combinations of those blocks, kept "interesting, but not too wild." — internship post (above).

### 1.4 Proportions and head counts by style
| Style | Heads tall | Label | Source |
|---|---|---|---|
| Chibi / super-cute | 2–3 | [H] | https://skyryedesign.com/art/cartoon-body-proportions/ ; anime age charts |
| Preston Blair "cute" character | ~3 (cute bear) | [S] | Blair, *Cartoon Animation*, ch. 2–3 (Walter Foster, ISBN 9781633228900) |
| Kids in cartoons | 3–4 | [H] | animationguides.com https://www.animationguides.com/different-ages-characters-design/ |
| TV comedy / cartoon adult | 5–6 (under 5 reads cute or young) | [H] | animation course guide (Studocu) ; Blair's "pugnacious" bear is 5–6 heads [S] |
| Explainer / flat corporate | usually 4–6, with large heads for face readability | [H] (derived from the above + mobile readability §4) | — |
| Realistic adult | ~7–7.5 | [H] | https://gridmakerpro.com/grids/artist-guides/figure-proportion/ |
| Idealised / heroic | 8–9 | [H] | same |

- **[S]** Preston Blair:
  - The cute type has baby proportions: a large head on an oval body, a high forehead and a small mouth, eye and chin area.
  - The heavy type has a small head, a big chest and heavy limbs.
  - Construction order:
    1. Line of action.
    2. Rounded masses for head and body.
    3. Perspective (centre) lines.
    4. Limbs and features anchored to those lines.
    5. Hinge details on, then clean up.
  - Source: *Cartoon Animation*, ch. 2 "Cartoon Construction" and ch. 4 "Line of Action." Summary: https://www.bookey.app/book/cartoon-animation
- **[H]** The more heads tall a figure is, the wider it must be to stay balanced. — https://www.deviantart.com/simongannon/art/Explanation-Heads-High-328136638

### 1.5 Appeal principles
- **Simplicity [S]:** Tartakovsky's design is described as "powerful, straightforward shapes" and silhouette-first. The quote "Everything is a simple shape…" is attributed to him on student blogs and is **unverified** [H]. Samurai Jack characters have **no outlines**, flat colour, and extreme poses that change quickly. — Fandom: https://animation.fandom.com/wiki/Samurai_Jack ; Animation Obsessive: https://animationobsessive.substack.com/p/how-they-painted-samurai-jack
- **Big / medium / small [S]:** Stephen Silver favours golden-ratio sizing because it gives "small, medium and large" components. He coined **"avoiding the ladder"** for identical spacing in design. — https://www.goldennumber.net/golden-ratio-cartoon-character-design/
  - **[H] (derived):** the ratio of about 1 : 1.6 : 2.6 between adjacent shape sizes comes from φ.
- **Straights against curves [S]:** Walt Stanchfield (Disney drawing classes) has a chapter "Straight against Curve," and his handout #22 lists "straights and curves" as a drawing principle. — https://benzilla.com/uploads/StanchfieldBook.pdf ; http://www.animationmeat.com/pdf/misc/waltstanchfield/22ws_dwng_principles.pdf
  - Mattesi's *FORCE*: use "the asymmetry of straight and curved lines to clarify the direction of force." — https://books.google.com/books/about/Force.html?id=I3dBftRVMU4C
  - Example: a bony, straight shin against a fleshy, curved calf.
- **Asymmetry / alternating tilts [S]:** give every joint a different angle, and tilt the shoulders, hips and head against each other. These are "often kept too straight." — Animator Island: https://www.animatorisland.com/perfect-posing-2-appealing-and-readable/
- **Rhythm [S]:** Mattesi defines rhythm as "when one directional FORCE applies itself to another to create a seamless relationship to obtain balance." He learned the S-curve at Disney Feature Animation. — http://forceddesign.blogspot.com/2010/12/animation-s-curve.html
- **Line of action [S]:** Blair draws it first, before any mass. Animator Island says it "describes an overall flow of energy." Typical forms are C, S or a straight "I" [H].
- **Squash side / stretch side [H]:** one side of the figure squashes while the other stretches. — "Character Design Basics" deck: https://docs.google.com/presentation/d/1rMGGfCnzKVB_K5uBap49fz-PNvEwwEZAaIXR73VQL_4/htmlpresent

---

## 2. Deliverables (the model pack) and standards

**[S]** The point of a model sheet is to stop artists drawing "off-model." On *Zootopia*, 5 animation supervisors used model sheets to keep **~70 animators** consistent. — Wikipedia, "Model sheet": https://en.wikipedia.org/wiki/Model_sheet ; Hollywood in Toto: https://www.hollywoodintoto.com/disney-animator-kira-lehtomaki-zootopia-interview/

**[S]** Disney model sheets come in several types: rough concept; anatomical study; rough construction; detail sheets (hair, eyes, spots); rough dialogue (mouth shapes); clean-up construction ("volume as well as structure even for the most cartoony", for example the Genie); and turnaround. — Character Design Notes, "Model Sheets 101": http://characterdesignnotes.blogspot.com/2010/12/model-sheets-101.html

### 2.1 Turnaround
- **[S]** Four views are typical (front, back, side, ¾). Some productions go up to six (Hercules). — Model Sheets 101.
- **[S]** Method:
  1. Draw the front with final proportions.
  2. Trace a flipped back view from it.
  3. Rule horizontal lines across matching points to place the side and ¾ views.
  — same source.
- **[S]** Show one bent arm against one straighter arm, and one bent leg against one straight leg, so other artists see how limbs behave. — same source.
- **[H]** The full set is front, ¾ front, profile, ¾ back and back, with **horizontal guide lines** at eye, shoulder, hip, knee and foot. — https://elparquedelosdibujos.com/en/animation/learning-animation/model-sheets-character-design/
- **[S]** For a cut-out rig, one rigger working on *Boss Baby*-style rigs kept smooth transitions only between front and ¾ front, then **popped** from ¾ to side, hiding the pop with an arc. Another designs the **¾ view first** and builds front and side from it. For dramatic dialogue he needs **5°–75°** and **110°–175°** of turn. — Moho forum: https://lostmarble.net/forum/viewtopic.php?t=35085

### 2.2 Expression sheet — minimum set
- **[H]** **5–8 states** is standard: neutral, happy, sad, angry, surprised, scared, disgusted, thoughtful. — elparquedelosdibujos (above); ezcharacter: https://ezcharacter.com/character-reference-sheets
- **[S]** TED-Ed: for the most expressive character, "each expression must be designed individually in the design phase so it can be used during animation." — TED-Ed blog.
- **[H]** **Recommended minimum for an acting (speaking) character: 10.** These are neutral or listening, Ekman's six basic emotions (joy, sadness, anger, fear, surprise, disgust), plus **thinking or skeptical**, **determined**, and **blink / eyes-closed**. Show each in front and ¾. (Synthesis. Ekman's six basic emotions are a well-known research base. Add **contempt** for comedy.)

### 2.3 Hand sheet
- **[S]** Four-finger hands are the Western convention.
  - Disney credited the missing finger across ~45,000 drawings per short with saving "millions." Walt said five fingers would make Mickey's hand look "like a bunch of bananas."
  - Three fingers read as non-human (aliens, turtles).
  - Anime almost always uses five.
  - Sources: AV Club https://www.avclub.com/here-s-why-cartoon-characters-only-have-4-fingers-1798259730 ; ScreenRant https://screenrant.com/cartoon-characters-four-fingers-hands-animation-reason/
- **[S]** Toon Boom says fingers are usually *not* separated in a cut-out rig. The whole hand is **one layer holding a bank of hand drawings**, which is "easier to work with and looks less mechanical." — https://docs.toonboom.com/help/harmony-25/essentials/rigging/about-character-breakdown.html
- **[S]** Pixar animator Eddy Okba says hands carry attitude:
  - Wrap hands around objects rather than making fists.
  - Hands scaled to about **1.1×** read with more presence.
  - Source: CG Channel https://www.cgchannel.com/2022/03/10-subtle-mistakes-to-avoid-in-character-animation/
- **[H]** No source gives a count for the hand bank. **Recommended minimum: 12 poses per hand, in front and back (palm) views:**
  - relaxed, open/presenting, fist, point, grip (cylinder), pinch, wave/flat, thumbs-up, counting 1–2–3, holding a prop, resting on surface, gesturing (palm-up "explain").
  - Mirror for the other hand only if the design is symmetric.
  - (Synthesis from typical commercial Harmony rigs. For example, the "Sonnie" rig ships "additional eyes, mouth and hand substitutions": https://drawnsean.gumroad.com/l/sonnie)

### 2.4 Pose sheet ("attitude poses")
- **[S]** The final-line model sheet includes "attitude poses and action poses." The rough model sheet shows poses that reveal personality. — Model Sheets 101.
- **[H]** Draw 6–10 poses: idle/listening, talking-gesture, walking, running or action, a signature character pose, reacting, sitting. Each needs its own line of action and no twinning.

### 2.5 Colour model
- **[S]** Anime production colour sheets give each region **three colours: highlight, normal (base), shadow**, with text labels. Painters bucket-fill line art from the sheet. — arXiv 2410.19424: https://arxiv.org/html/2410.19424v1
- **[H]** Each swatch gets light, mid and dark variants and is labelled with a name and HEX/RGB/Pantone. Add notes on when each applies (bright light vs shadow). — CGWire: https://blog.cg-wire.com/character-sheet-animation/
- **[H]** A two-tone approach (base + one shadow) "reads clearly, paints quickly and is less likely to flicker." Plan a shadow *family*, not ad-hoc darkening. — DigiCel: https://digicel.net/animation-color-workflow-guide/
- **[H]** Palette roles are dominant, support, accent, dark anchor and light anchor. Tint highlights toward the scene light rather than flat white. — https://toontone.page/blog/how-to-choose-a-color-palette-for-a-character
- **[H] (derived):** shadow tones are usually shifted **cooler/toward the ambient hue and down ~15–25% in lightness**, not just mixed with black. Highlights go **up ~10–15% in lightness**, warmer toward the key light. Give exact hexes for base, shadow, highlight, line colour and eye white per region.

### 2.6 Size comparison / line-up
- **[H]** All cast members stand side by side against the same ground line, often next to a 6 ft human reference. — elparquedelosdibujos ; ezcharacter (above).
- **[S]** Disney's "rough model sheet with height reference" marks the head count on the turnaround. — Model Sheets 101.

### 2.7 Do / don't notes
- **[S]** Classic studio sheets mark "off-model" errors. For example, Hanna-Barbera used "thick outer lines and thinner inner lines" as a house rule. — RetroSupply: https://www.retrosupply.co/blogs/tutorials/1960s-cartoon-tutorial
- **[H]** A good do/don't panel shows 4–8 pairs of a correct and an incorrect drawing, covering the errors most likely for *this* design. Typical pairs: eye spacing, head-to-body ratio, where the ear sits on the centre line, the "cheat" for features in profile, hand finger count, and line weight.

---

## 3. Designing for rigging (cut-out / vector)

### 3.1 Toon Boom Harmony
- **[S]** Breakdown means cutting parts (hands, arms…) from the model into separate layers, then fixing joints and setting pivots. Analyse first: will the hair be 1, 2 or 3 sections? Is the hand separate from the sleeve? — Harmony 25 docs (above).
- **[S]** Parts **"must be properly overlapping and complete. A common mistake is to trace the part just as it appears on the model."** — same.
- **[S]** **Eyes:** use 3 layers per eye: eyeball, pupil, eyelid. The eyelid blinks and *cuts the pupil* near the edge. — same.
- **[S]** **Mouth and jaw:** separate the jaw from the head. You can split the mouth shape, teeth, tongue and interior. — same.
- **[S]** **Hierarchy:** hand is the child of forearm, which is the child of upper arm. — https://docs.toonboom.com/help/harmony-22/essentials/getting-started/character-building.html
- **[S]** **Logos and letters** on clothing go on separate layers so the puppet can be flipped. — Harmony 25 docs.
- **[S]** **Head turns:** angle views live in peg groups. A turn swaps groups (hiding them by scaling) with eases, keyed on 2s. — Toon Boom Learn, "Head Turn Animation": https://learn.toonboom.com/modules/head-turn-animation
- **[S]** **Drawing substitution:** a new drawing is added to an existing layer (Alt+Shift+R / ⌥⇧R). — https://helpcentre.toonboom.com/hc/en-ca/articles/41014001536275
- **[H]** Mouth swaps are commonly built per view (front, quarter-front, profile), with flip swaps for asymmetric elements. — PTO V02 rig: https://mattwattsart.gumroad.com/l/PTO_V02

### 3.2 After Effects: Duik and Rubberhose
- **[S]** Duik: bones are placed at the joints and art layers are linked to the bones. — https://duik.org/guide/Angela/guide/rigging.html
- **[H]** Joints must be "rounded and as close to perfectly circular as possible" and must overlap the connecting limb part. Put a guide layer of circles at the joints to place anchor points. Name layers the way Duik expects. Import as "Composition – Retain Layer Sizes." — Skillshare (Duik Bassel); whatmakeart: https://whatmakeart.wordpress.com/2020/03/08/full-character-rigging-in-after-effects-with-duik/ ; Pixel Bakery: https://pixelbakery.com/recipes/character-rigging
- **[S]** Rubberhose:
  - A limb is a stroked path between a Start controller (shoulder or hip) and an End controller (wrist or ankle).
  - Set **Hose Length** (the pixel distance at which it pulls straight), Bend Radius, Bend Direction and **AutoFlop**.
  - RubberRig, for your own artwork, needs at least **3 layers** (upper → lower → hand).
  - Source: https://battleaxe.co/rubberhose/docs/controls ; https://help.battleaxe.co/rubberhose3/build.html
- **[H]** "Perfectly circular overlaps at the joints give clean bends." — School of Motion: https://schoolofmotion.com/blog/duik-vs-rubberhose
- **Design implication [H]:** Rubberhose limbs are strokes, so they are **constant width or simply tapered**. That is exactly the "stick limb" look unless you deliberately add width, taper, a sleeve or cuff overlap, and separately drawn hands and feet. Use Rubberhose for a deliberate rubber-hose style, and segmented FK limbs (with drawn mass) otherwise.

### 3.3 Joint overlaps — practical rule set
- **[S/H]** Draw each segment **complete** past the joint. Toon Boom [S] says not to trace the visible part only.
- **[H]** End segments in a **circle centred on the pivot**, with a radius equal to the half-width of the limb at the joint. The child segment's circle sits underneath the parent's (or above it, for elbows seen from the front), so any rotation shows only a circular edge.
- **[H]** Hide seams under sleeves, cuffs, belts and collars wherever the costume allows. Period costume gives these for free (chiton folds, wristbands, sandal straps).

### 3.4 Layer order (typical, back to front) [H]
far arm (upper, fore, hand) → far leg → torso/pelvis → near leg → hair-back → neck → head → face plate (ears, nose, mouth, eyes: white, pupil, lid, brows) → hair-front → near arm → props in the near hand.

Swap the far and near layers on a flip. Toon Boom's flip-friendly logo layers [S] follow the same idea.

### 3.5 Mouths — how many
- **[S]** The **Preston Blair** set is **10 shapes**: AI, O, E, U, etc (C D G K N R S Th Y Z), L, WQ, MBP, FV. Papagayo adds **rest**, making 11. — Papagayo source: https://github.com/aziagiles/papagayo/blob/master/phonemes_preston_blair.py ; https://www.garycmartin.com/mouth_shapes.html
- **[S]** Rhubarb Lip Sync uses **6 basic + up to 3 extended = 6–9** shapes (A–F plus G, H, X). — https://github.com/DanielSWolf/rhubarb-lip-sync
- **[H]** Production norm is **8–12 visemes** covering 40+ English phonemes. — lunabloom: https://blog.lunabloomai.com/mouth-shapes-for-lip-sync/
- **[S]** Duolingo designed **20+ mouths per character** for its 10 World Characters, each "following their unique personalities." They run as a separate Rive state machine from the body. — https://blog.duolingo.com/world-character-visemes
- **[S]** Pixar's Okba: reduce mouth-width variation between phonemes in fast dialogue to avoid flicker. Offsetting lip sync **2 frames early** is his preference. — CG Channel.
- **Recommendation [H]:** 10 Blair shapes + rest = **11 per view**, for front and ¾ (profile optional, with its own switch). Add an **emotion variant** (smile-version and frown-version) of the 4 most common shapes for acting characters. That gives about 19–22 mouths, which matches Duolingo's 20+.

---

## 4. Readability at small size

- **[H]** **Silhouette test:**
  - Fill the character solid black and step back about 3 ft, or squint. You should still recognise who it is and tell them apart from the cast.
  - Pose silhouettes must read too: push limbs out from the body, away from crowded areas (Animator Island [S]).
  - Sources: renderedgestudio https://renderedgestudio.com/color-theory-for-character-design/ ; illuspress https://illuspress.com/how-to-design-a-character-thats-memorable/
- **[H]** **Value test:**
  - Convert to grayscale. If it turns muddy, "your colors are compensating for weak design." Saturation differences do not replace value differences.
  - Squint: the face must survive.
  - Shrink to **100 px wide** — it should still read.
  - Source: illuspress / the-pixel.art https://the-pixel.art/articles/pixel-art-character-design/
- **[H]** Mobile: over 60% of views are on mobile, so use high-contrast visuals that read at a glance and avoid relying on small details. — https://www.noboringdesign.com/blog/explainer-video-design ; https://www.venturevideos.com/insight/optimizing-explainer-videos-for-mobile-viewing
- **[S]** Four fingers also "look cleaner" on small or low-resolution screens. — ScreenRant.
- **Minimum feature sizes on a phone [H] (derived — no source gives these):**
  - A 1080×1920 vertical frame shown on a phone about 6.5 cm wide gives roughly **16–17 px per mm** of screen.
  - At a 30–40 cm viewing distance, 1 arc-minute of acuity is about 0.1 mm, or about 2 px. Comfortable recognition of shapes needs roughly 5–10× that.
  - Working floor for 1080-wide delivery:
    - **Pupil/eye dot ≥ 12 px** in diameter.
    - **Gap between eye and brow ≥ 8 px**.
    - **Mouth ≥ 30 px** wide in a talking close-up.
    - **Any interior detail you want seen ≥ 8 px**. Anything smaller is texture.
    - **Outer stroke ≥ 4 px**.
    - **Head ≥ 8% of frame height** in a medium shot if the expression must read.
  - Check by rendering a frame at **360 px wide** (a feed thumbnail). Eyes, mouth direction and hand pose must still read.

### Line-weight hierarchy
- **[S]** John Kricfalusi uses three tiers:
  1. **Heaviest** on the overall silhouette, slightly heavier at the bottom of masses (jaw, feet) for weight.
  2. **Middle** on subdivisions (clothes, hair mass, colour separations).
  3. **Thinnest** on details (wrinkles, folds), thick in the middle and tapering to a point at open ends.
  - Source: http://johnkstuff.blogspot.com/2008/11/inking-advanced-pt-1-logical-line.html
- **[S]** James Gurney: outer contour heaviest, then plane breaks, then surface detail finest. — http://gurneyjourney.blogspot.com/2008/09/line-weight-hierarchy.html
- **[H]** "Outside heavier than inside; nearer is heavier." — https://comistitch.com/glossary/line-weight/
- **[S]** Hanna-Barbera used thick outer and thinner inner lines with tapered ends. — RetroSupply.
- **Ratios [H] (derived):** no animation source states one. The ISO 128 pen series steps by √2 (≈1.4×), so an outer:inner ratio of **1.4:1 to 2:1** sits within one to two pen steps, and details at about 0.5× the inner line.
  - Working default: **outer 1.0, inner 0.6, detail 0.35**, with tapered ends on inner and detail lines.
  - The alternative is **no outlines** (Tartakovsky / Samurai Jack [S]). In that case, value contrast between fills does the separating, so the value test becomes mandatory.

---

## 5. Examples worth studying

| Studio / work | What it does well | Label + source |
|---|---|---|
| **Kurzgesagt** | Flat vector style, rounded shapes, vibrant colour. Birds and animals stand in for people (avoiding "strangely proportioned people"). About 200 Illustrator panels per video, 2–3 illustrators over 8–12 weeks, mostly drawn from scratch despite a library. Every character is rigged in After Effects. | [S] Kurzgesagt, "How to Make a Kurzgesagt Video in 1200 Hours" (summary: https://www.lingq.com/en/learn-english-online/courses/689474/how-to-make-a-kurzgesagt-video-in-120-4887128/) ; https://kurzgesagt.org/what-we-do ; [H] HN comment https://news.ycombinator.com/item?id=25806886. No published character spec was found. |
| **TED-Ed** | Each lesson is designed for its own animation method. Characters are built from simple shapes yet keep identifying patterns. Every lesson gets a style guide, expression sheet and turnaround. Visual metaphor carries the explanation. | [S] https://ed.ted.com/blog/2018/02/28/character-design-101-how-to-infuse-a-drawing-with-personality ; https://ed.ted.com/blog/2016/07/13/animation-basics-101 |
| **Duolingo** | Documented redesign: silhouette first, months of daily-reviewed iterations, colour and species locked. The 2019 redesign (Greg Hartman): "more intentional with all his shapes… think of Duo more as a character and less as a logo," with expressions and poses tested so the design could last 10+ years. Cast built from geometric blocks. 20+ mouths per character in Rive. | [S] https://blog.duolingo.com/reshaping-duo/ ; https://advertisingweek.com/the-surprising-reason-why-the-duolingo-owl-is-green/ ; https://blog.duolingo.com/world-character-visemes ; https://developer.apple.com/news/?id=jhkvppla |
| **Headspace** (Anna Charity, from 2011) | Characters used to "break down the barriers of a tough subject," removing "mysticism and cliched imagery." Tone of voice and humour matter more than a fixed style. Influences are Monty Python animation and Seymour Chwast. Animade animated several pieces. | [S] https://creativelivesinprogress.com/articles/anna-charity ; https://creativeladycollective.com/interviews/2018/6/3/anna-charity ; https://www.fastcompany.com/90238586/how-headspace-rebranded-meditation (403 to fetch; title confirmed) |
| **Cartoon Saloon** | Shape language comes from period art (Book of Kells spirals, woodblock prints, Pictish marks, Art Nouveau). Opposing shape systems for opposing worlds (town straight and blocky vs forest organic). Characters stay simple ("google-eyed, bobble-headed") against detailed painted backgrounds. **Most relevant model for a history channel.** | [S] IndieWire, Variety, Animation Magazine (links in §1.1/§1.3) |
| **Genndy Tartakovsky** (Samurai Jack, Primal, Hotel Transylvania) | Silhouette-first, simple bold shapes, no outlines, flat colour, extreme poses with fast transitions. Backgrounds are treated as "a character." | [S] Animation Obsessive https://animationobsessive.substack.com/p/how-they-painted-samurai-jack ; Fandom ; [H] student analyses (blogs.ulster.ac.uk) |
| **Disney / Pixar model packets** | A range of sheet types (rough construction by Glen Keane for *Tangled*; clean-up construction showing volume; dialogue sheets; height-referenced turnarounds). Model sheets keep about 70 animators on model (*Zootopia*). Pixar's science site: design starts with sketches + maquettes. | [S] Model Sheets 101 ; Hollywood in Toto ; https://sciencebehindpixar.org/pipeline/modeling . No official Disney do/don't packet is publicly hosted. Use *Art of* books. |

---

## 6. Common amateur failures and the professional fix

| Failure | Why it fails | Pro fix | Label / source |
|---|---|---|---|
| **Stick / noodle limbs** (constant-width lines) | No mass, no structure. "Noodle limbs with no structure" is a top-5 gesture mistake. | Give limbs **volume and taper**: wide at shoulder, deltoid and thigh, narrowing to wrist and ankle. Use a straight side against a curved side (shin vs calf). Overlap a sleeve or cuff. In CG, bend tube limbs slightly to suggest muscle, but don't overdo it ("noodling"). | [H] https://gilliangestures.gumroad.com/l/top5mistakes ; [S] Okba/CG Channel ; [S] Stanchfield |
| **Tube limbs** (rigid cylinders) | Mechanical, poor silhouette. | Slight curves on upper arm, forearm and thigh suggesting triceps, radius/ulna and quads. | [S] CG Channel (Okba, Pixar) |
| **Mitten / blob hands, or fists everywhere** | Hands carry attitude, and blobs say nothing. | A hand sheet with 4 fingers and a clear thumb. Wrap fingers around props instead of fists. Hands about 1.1× scale for presence. | [S] CG Channel ; ScreenRant |
| **Symmetric "twinning" poses** | "Nothing screams beginner louder" than matching arms, parallel legs and a centred head. | Contrapposto: the opposite arm leads the forward leg, and the shoulder drops on the side the figure leans toward. Alternate tilts at every joint. Turn the figure off-axis. Also avoid twinned *timing*. | [S] School of Motion https://schoolofmotion.com/blog/new-to-2d-character-animation-here-are-the-most-common-mistakes-and-how-to-avoid-them ; Animation Mentor https://www.animationmentor.com/blog/twinning-and-why-you-should-usually-avoid-it/ ; Animator Island |
| **Tangents** | Lines that touch without crossing kill depth and make limb ownership unclear (a hand "punching" the face). | Separate the shapes or overlap them clearly. Separate by value or colour. Only fix tangents that hold on screen. | [S] http://www.animationtipsandtricks.com/2009/03/what-does-it-mean-to-avoid-tangents-in.html ; https://artofsoulburn.com/art_lessons/composition_tangents/composition_tangents.htm |
| **Evenly spaced detail / "the ladder"** | Same-size, evenly spaced elements look mechanical. | Big / medium / small with golden-ratio-ish steps. Cluster detail at the face and hands (focal points) and leave rest areas. | [S] Stephen Silver via goldennumber.net |
| **All outlines one weight** | Flat, and the silhouette doesn't pop. | Three-tier hierarchy (silhouette > subdivisions > details), heavier at the bottom, tapered ends. Or go outline-free with value separation. | [S] John K ; Gurney ; Hanna-Barbera |
| **No line of action** (stiff, vertical spine) | Static, no energy. | Draw the C/S/I line first and hang masses on it. Rib cage and pelvis tilt against each other. | [S] Blair ; Mattesi |
| **Details before silhouette** | Detail can't rescue a weak shape. | Silhouette first, test it in black, then interior shapes. | [S] Duolingo "Reshaping Duo" |
| **Weak value structure** | Colour hides a design that reads muddy at small size. | Grayscale test. Use separate *values* for skin, hair and clothing. | [H] illuspress |
| **Parts traced as seen** (gaps when rotated) | Joints break at bends. | Complete, overlapping parts with circular joint ends centred on the pivots. | [S] Toon Boom ; [H] Duik/School of Motion |
| **Rigidly parented hair and clothes** | Looks "made of solid plastic." | Separate controls, offset a few frames, settle bounces. | [S] School of Motion |
| **Almond eyes / mid-line blinks / wide mouth flicker** | Read as dead or flickery. | Lower the outer eye corners. Blink below the mid-line. Limit mouth-width variation. | [S] CG Channel |
| **Generic "corporate flat" people** | Disliked as "soulless," with "strangely proportioned people." | Specific personality via shape language and research. Consider non-human stand-ins (Kurzgesagt birds) or a period-specific shape language (Cartoon Saloon). | [H] HN thread https://news.ycombinator.com/item?id=25806886 |

---

## 7. Gaps (no reliable source found)
- No published outer:inner line-weight ratio from an animation studio. The ratio above is derived from ISO pen steps.
- No documented count of hand poses per rig. The count of 12 above is a recommendation.
- No official minimum feature size for phones. The values in §4 are derived from screen density and visual acuity.
- No first-party Kurzgesagt character-design spec, and no official Disney do/don't packet online.
- The "square = past / circle = future" rule for *Up* is unverified (fan wiki only).
- The Tartakovsky "everything is a simple shape" quote is unsourced.
