# 2D rigged character animation: professional practice (research for an "animator" skill)

Researched 2026-10-21. Purpose: give a code-driven puppet (SVG parts, joint transforms, rendered frame by frame) the craft of TV, explainer and motion-graphics animators so it *acts* rather than wiggles.

**Labels**
- **[S]** = documented: stated in official docs, a named practitioner's tutorial or book, or a measurement study. The URL is given.
- **[H]** = industry heuristic: common practice, my synthesis, or a conversion from a source figure into frames. Treat it as a default, not a law.
- All frame counts are at **24 fps** unless noted (1 frame ≈ 41.7 ms).

**Limits of the evidence.** Public, primary write-ups of character pipelines at Cartoon Saloon, Titmouse, Buck, Giant Ant and Oddfellows are thin. What could be verified is in §0. Everything else comes from tool documentation (Toon Boom, Moho, Battle Axe, Duik, Adobe), teaching sources (Animation Mentor, School of Motion, Brian Lemay, Larry's Toon Institute, Animator Island), and measurement literature (blink, startle, breathing, gesture).

---

## 0. Studio practice (what is actually on record)

| Studio | What's documented | Label |
|---|---|---|
| **Kurzgesagt** | Illustrated scenes are taken apart into hundreds or thousands of parts and animated in After Effects. Characters are rigged, and "apart from a few time-saving plugins, every moving thing is moved by hand." 2–3 animators spend about 8–10 weeks per video. They use Duik Bassel. Their Skillshare course rigs with RubberHose 2 and animates at **60 fps**. | [S] [LingQ transcript of "How to Make a Kurzgesagt Video in 1200 Hours"](https://www.lingq.com/en/learn-english-online/courses/689474/how-to-make-a-kurzgesagt-video-in-120-4887128/), [Kurzgesagt TikTok](https://www.tiktok.com/@kurz_gesagt/video/7147011163916733701?lang=en), [Skillshare Pt 3](https://www.skillshare.com/en/classes/motion-graphics-with-kurzgesagt-part-3/140140401) |
| **Giant Ant** | Co-founder Jay Grandin: "Duik can only get you so far." The studio's answer was to "take motion graphics and bring in cel animation", which is now "every single project." | [S] [School of Motion podcast](https://schoolofmotion.com/blog/jay-grandin-podcast-podcast) |
| **Buck** | Approach is mixed per shot: "Some needed 3D, some pencil tests and some only needed a few keyframes". 3D is used as reference for cel, and hair dynamics as a base for squiggly lines. Credits split Cel Animation Lead, 2D/AE animators and a Rigging Supervisor. | [S] [Motionographer: Good Books interview](https://motionographer.com/2012/03/26/interview-buck-good-books-metamorphosis/), [Stash: Buck GitHub credits](https://www.stashmedia.tv/what-is-github-buck-and-a-duck-explain/) |
| **Cartoon Saloon** | Features are hand-drawn (Wolfwalkers needs at least 12 drawings per second of screen time). The TV series (Puffin Rock etc.) are reportedly made in Toon Boom. That claim comes only from fan wikis. | [S] for the features: [Frame.io](https://blog.frame.io/2021/05/03/made-in-frame-wolfwalkers/). [H]/weak for the TV claim: [TV Tropes](https://tvtropes.org/pmwiki/pmwiki.php/Creator/CartoonSaloon) |
| **Titmouse** | Known for Flash/Toon Boom work. Much series animation is outsourced (e.g. Big Mouth to Yeson/Yearim). No public rig-pipeline document was found. | weak: [TV Tropes](https://tvtropes.org/pmwiki/pmwiki.php/Creator/Titmouse) |
| **Oddfellows** | No primary process source found. | n/a |
| **Hybrid consensus (Chris Cray, Somesense, on Motionographer)** | 1) Build joints on circles. 2) Simplify the design "as if you had to hand-draw each frame." 3) The puppet pose is the linking key into and out of frame-by-frame work, which avoids a "glitching pop." 4) Use frame-by-frame for smears and morphs. 5) Use the rig for the subtle work and moving holds, where hand-drawn lines would boil. 6) "Put everything on 2s." Mixed frame rates are "jarringly inconsistent." 7) Nest frame-by-frame faces and hands inside the rig. | [S] [Motionographer](https://motionographer.com/2023/03/21/7-ways-to-mix-frame-by-frame-and-rigged-animation/) |
| **Hanna-Barbera (origin of limited TV practice)** | Heads go on a separate cel from bodies, with collars or ties hiding the seam. Mouths sit on their own top level inside a "muzzle". Frequent blinks make a held scene feel like it moves. | [S] [Bill Burnett essays](https://billburnett.wordpress.com/hanna-barbera-essays/), [HowStuffWorks](https://lifestyle.howstuffworks.com/family/activities/how-scooby-works3.htm), [Yowp](https://yowpyowp.blogspot.com/2018/06/the-hanna-barbera-tricks.html) |

**Takeaway for a code rig [H]:** the studios that look best (Giant Ant, Buck, Kurzgesagt) do *not* rely on the rig alone. They add hand-built keys, drawing swaps and smears on top. A code puppet needs drawing substitution (swappable hands, mouths, eyes and head views) and per-shot custom keys as first-class features, not just joint rotation.

---

## 1. Workflow

### 1.1 Acting choices from the dialogue and audio
- Ed Hooks: "Thinking tends to lead to conclusions, and emotion tends to lead to action." Other principles: "acting is doing, acting is also reacting"; a character "plays an action until something happens to make him play a different action"; "scenes begin in the middle". **[S]** [Adam Weaver summary of Hooks](http://adweaver.blogspot.com/2012/12/7-acting-principle-ed-hooks.html), [Hooks masterclass PDF](https://edhooks.com/wp-content/uploads/2022/01/Acting_For_Animators_Masterclass_-_Studios___game_companies_v3.pdf)
- Body before face: "body language is more important than facial expressions… Get the body first and then animate the face later." **[S]** (Hooks, via [Randolf Dimalanta notes](http://randolfdimalanta.blogspot.com/2007/05/acting-for-animators-by-ed-hooks.html))
- Blinks mark thought changes: "when you stop a thought, you BLINK." **[S]** (same source)
- Mark accents (stressed vowels) on the exposure sheet before animating, and don't accent every one ("excessive head bopping is distracting"). **[S]** [Brian Lemay, Lip Sync Book](https://www.brianlemay.com/Pages/animationschool/animation/lipsyncbook/lipsync.html)
- Gesture strokes land on stressed syllables and pitch peaks. Phases are preparation → (pre-stroke hold) → stroke → (post-stroke hold) → retraction, and only the stroke is obligatory. **[S]** [McNeill, Cambridge Encyclopedia](http://mcneilllab.uchicago.edu/pdfs/cambridge_encyclopedia.pdf), [Frontiers 2024](https://www.frontiersin.org/journals/communication/articles/10.3389/fcomm.2024.1287363/full)
- Each gesture should be "motivated by the character's intent, rather than just illustrating the dialogue." Plan the whole shot so it isn't "littered with gestures." **[S]** [Animation Mentor, hand gestures](https://www.animationmentor.com/blog/tutorial-how-to-animate-hand-gestures/), [Skwigly](https://www.skwigly.co.uk/acting-animation-character-animation-working-dialogue/)
- **Procedure [H]:**
  1. Listen 10+ times.
  2. Write the subtext (what the character *wants*) for each phrase.
  3. Mark 1–3 accents per sentence.
  4. Choose one main idea per phrase, which gives one key pose per phrase.
  5. Thumbnail it.

### 1.2 Thumbnails
- Thumbnails are small, fast sketches that test poses and staging before any rigging or keying. Judge them on four things: meaning, silhouette, line of action and contrapposto. **[S]** [Animation Mentor, appealing poses](https://www.animationmentor.com/blog/tutorial-building-appealing-character-poses-for-animation/)
- **[H] for code:** "thumbnail" = render 4–8 candidate key poses as single PNG stills in a contact sheet, before any timing.

### 1.3 Keys → breakdowns → in-betweens; blocking in stepped mode
- Stepped blocking proves the poses, beats and timing. "Whether or not the motion between them is smooth is completely irrelevant." Blocking in spline mode "will literally dilute the timing by 50%". A 24-frame hold reads as 24 frames only when stepped. **[S]** [Animation Mentor, stepped vs spline](https://www.animationmentor.com/blog/stepped-vs-spline-blocking-in-animation/)
- Stepped blocking lets the director see which timing choices were deliberate and which are computer interpolation. **[S]** (same)
- Breakdowns define arcs, overlap and follow-through. One tutorial adds them roughly every 5 frames while still stepped. Adding too many makes splining messy. **[S]** [Animation Mentor walk tutorial](https://www.animationmentor.com/blog/tutorial-animating-human-walk-cycle/), [AnimSchool blog](https://blog.animschool.edu/category/learn-3d-animation/)
- Harmony equivalent: **Stop-Motion keyframes** (red, no interpolation, Ctrl/⌘+L) for blocking, and **Motion keyframes** (interpolated, Ctrl/⌘+K) later. **[S]** [Harmony 22: stop-motion keyframes](https://docs.toonboom.com/help/harmony-22/premium/cut-out-animation/create-stop-motion-keyframe.html), [switching key types](https://docs.toonboom.com/help/harmony-21/premium/motion-path/switch-keyframe-type.html)
- In 2D the stepped pass is the **pose test**: "the equivalent of a stepped playblast." **[S]** [Animation Mentor](https://www.animationmentor.com/blog/stepped-vs-spline-blocking-in-animation/)

### 1.4 Spline and polish
- "The computer doesn't do a very good job at interpolating… the better the blocking… the better the splined version." **[S]** (AnimSchool, via search summary; [blog](https://blog.animschool.edu/category/learn-3d-animation/))
- Polish covers contacts, foot pivots, arm overlap, facial cues, fingers, and removing hitches in the centre-of-mass curve. **[S]** [Gregg Azzopardi overview](https://greggazzopardi.com/a-quick-overview-of-the-3d-animation-process/)
- Williams' master-class order for layering motion: hips → legs → arms → head, with "drapery always comes last." **[S]** [Dave Bailey's notes on Williams' master class](http://hebaelmawazini.blogspot.com/2011/06/richard-williams-animation-master-class.html)

### 1.5 What directors check at each pass [H, consolidated from the sources above]

| Pass | Check |
|---|---|
| Thumbnails | Does each pose say one clear idea? Does it read as a black silhouette? Is the line of action clear? Does it fit the line's subtext? |
| Stepped blocking | Do beats land on the accents? Are holds long enough (≥ 6 frames, §2)? Does staging read to camera? Are poses pushed? Is there any twinning? |
| Breakdowns | Are arcs right, not straight lines? Does overlap order follow successive breaking of joints? Does each anticipation point the right way? |
| Spline | Are there floaty eases, interpolation drift or "ghost" motion between holds? Does any limb pop or break? Does any foot slide? |
| Polish | Lip sync leading by 1–2 frames, blinks, eye darts, moving holds, secondary motion on hair/cloth/props, no dead frames. |

---

## 2. Timing and spacing

### 2.1 Ones vs twos
- On twos = 12 drawings per second, "the most common type… best for simple everyday motions". On ones is for fast or detailed action. Rates can be mixed within a shot, e.g. a character on twos over a pan on ones. **[S]** [iD Tech](https://www.idtech.com/blog/what-does-animating-on-ones-twos-and-threes-mean), [Wikipedia: Inbetweening](https://en.wikipedia.org/wiki/Inbetweening)
- US TV animation is usually on twos. Talking-head scenes can go to 4s, 5s or more, with only the mouth moving. **[S]** [Anime News Network lexicon](https://www.animenewsnetwork.com/encyclopedia/lexicon.php?id=61)
- "Dialog is usually a mixture of ones and twos." **[S]** [Larry's Toon Institute: Timing](https://www.awn.com/tooninstitute/lessonplan/timing.htm)
- Cut-out tweens play on ones by default. One practitioner says to put tweened rig animation on 2s for a hand-made feel and keep the rate consistent. **[S]** [Motionographer](https://motionographer.com/2023/03/21/7-ways-to-mix-frame-by-frame-and-rigged-animation/)
- The counter-view: for clean vector puppets, stepping to twos gains "nothing" aesthetically. **[S, single opinion]** [Adobe forum](https://community.adobe.com/t5/animate-discussions/how-to-change-to-twos-while-keeping-the-nondestructive-editing-state-of-the-tween/m-p/10531913/highlight/true)
- Kurzgesagt-style motion graphics run on ones at 60 fps. **[S]** (Skillshare, above)
- **Rule for the skill [H]:** pick one style per film.
  - **"Mograph-smooth":** ones, at 24/30/60.
  - **"TV-cartoon":** character on twos (sample the rig at `floor(f/2)*2`). Switch to ones for fast actions (takes, smears, whip-pans) and for camera moves, so the camera never steps.
  - Never let a *slow* move run on twos. It strobes. Slow drifts and moving holds stay on ones. **[H]**

### 2.2 Holds
- "Usually 6 frames is considered the shortest amount of screen time for a hold or a moving hold to register." Holds come at the *end* of an action. **[S]** [Larry's Toon Institute](https://www.awn.com/tooninstitute/lessonplan/timing.htm)
- Limited animation: "actions are usually quick and held for longer periods" during dialogue. **[S]** [Wikipedia: Limited animation](https://en.wikipedia.org/wiki/Limited_animation)

### 2.3 Frame counts for common actions (24 fps)

| Action | Frames | Label / source |
|---|---|---|
| **Take** (start → anticipation → accent → settle) | Anticipation 4 f (≈90% ease in) → accent 7 f (linear) → settle 7 f (≈70% ease in). Total ≈ 18 f plus a hold. | [S] [School of Motion, Morgan Williams](https://schoolofmotion.com/blog/how-to-animate-character-takes) |
| **Warner-style take** | Anticipation 6 f → *pop* to accent in 1 f → settle 7 f. Variant: an "anticipation to the anticipation" of about 12 f first. | [S] same |
| **Double take** | Anticipation 4 f. Two head-turn poses 3 f apart. Accent at 9 f. Settle 7 f. | [S] same |
| **Blink, regular** | Close 2 f, closed 1 f, open 3 f = **6 f** | [S] [Bloop Animation](https://www.bloopanimation.com/blinking-animation/) |
| Blink, fast / long | Fast: 2 + 3 = 5 f. Long: 3 + 2 + 4 = 9 f. Animation Apprentice cites about 8 f with 2 f closed and offset lids. | [S] Bloop; [Animation Apprentice](https://animationapprentice.blogspot.com/2018/03/why-animators-need-to-blink.html) |
| Snap blink | Open → closed → open, no in-betweens | [S] [Larry's Toon Institute](https://www.awn.com/tooninstitute/lessonplan/timing.htm) |
| **Eye dart** | Move in 1–2 f, then slow down, 2–3 f max per change of direction | [S] [Animator Island](https://www.animatorisland.com/eyes-qa-eyeball-inside-the-head-eye-motions/) |
| **Look / head turn** | About 8 f for the main turn (frames 12→20 in the example). Gaze changes mid-turn, often under a blink. Turns and blinks are often on 3s. | [S] Animator Island; [Animation Apprentice](https://animationapprentice.blogspot.com/2020/09/do-animated-characters-need-to-blink.html) |
| Eyes lead head | Eyes about 40 ms (1 f) first, head 120–200 ms (3–5 f) later | [S, procedural spec] [omuzaki issue](https://github.com/dazsel/omuzaki/issues/174) |
| **Flinch / startle** | Measured: blink 20–80 ms (**1–2 f**), head 60–120 ms (**2–3 f**), neck 75–121 ms, shoulders 100–121 ms (**3 f**), arms 125–195 ms (**3–5 f**), legs 145–395 ms (**4–10 f**). Lull 250–300 ms, then an optional second response at 400–450 ms (**~10–11 f**). | [S] measured: [Wikipedia: Startle response](https://en.wikipedia.org/wiki/Startle_response). Frames converted [H] |
| **Recoil** | Flinch peak at 3–5 f, hold 4–8 f, ease back over 8–12 f | [H] (built on the startle data + 6-frame hold rule) |
| **Reach** | Anticipation (shoulder or torso back) 3–6 f, reach 6–10 f with the wrist dragging, overshoot/settle 4–6 f | [H] |
| **Conversational gesture** | Head/body anticipation starts **4–6 f before the word** (2–3 drawings on twos). A slow drift into dialogue needs 3–8 f more. The stroke lands on the stressed syllable. | [S] [Lemay](https://www.brianlemay.com/Pages/animationschool/animation/lipsyncbook/lipsync.html); [McNeill](http://mcneilllab.uchicago.edu/pdfs/cambridge_encyclopedia.pdf) |
| Moving hold | 5–20 f, depending on the situation | [S] [rbossert](https://rbossert27.wixsite.com/mysite-2/post/the-moving-hold) |

### 2.4 Ease and spacing charts
- A timing chart places in-betweens between keys.
  - **Halves:** one in-between in the middle.
  - **Thirds:** two in-betweens, even pace.
  - **Favours:** in-betweens closer to one key, which makes an ease ("cushion").
  - Quarters and eighths give slower moves.
  - Do the halfway in-between first, then halve again toward a key for the slow-out. **[S]** [Parkland CSC186](https://csit.parkland.edu/~ddallas/csc186/Lecture/TimingCharts.html), [Lemay timing charts](https://www.brianlemay.com/Pages/animationschool/animation/lipsyncbook/timingcharts.html), [Cartooncraft](http://cartooncraft.blogspot.com/2006/11/understanding-timing-in-animation-part_05.html)
- "Odd rule": spacing increments in 1:3:5:7 ratios make a believable slow-in or slow-out. **[S]** [Garcia, Physics of Timing](http://www.algarcia.org/AnimationPhysics/Timing_Tutorial.pdf)
- After Effects influence values from School of Motion's take tutorial: ease out of a rest about 33%, into an anticipation about 90%, into a settle about 70%. Accents are linear (hard). **[S]** [SoM takes](https://schoolofmotion.com/blog/how-to-animate-character-takes)
- **[H] for code:** express eases as named spacing charts (`halves`, `thirds`, `favor_in(n)`, `favor_out(n)`, `odd_rule`) rather than generic cubic-bezier, so stepped/twos sampling lands on the intended drawings.

### 2.5 Moving holds in limited animation
- A moving hold animates between "two very similar positions" so a still character isn't "lifeless". **[S]** [Wikipedia: Twelve principles](https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation)
- The drift follows the direction of the last momentum. Keep it simple (directional plus rotational) and don't start drifting too early. Its parts are momentum, breathing, eye darts and head support. **[S]** [AnimSchool: Animating Nothing](https://blog.animschool.edu/2024/11/27/create-moving-holds-animating-nothing/)
- It must be "smaller than the preceding and following movements". Too much makes the character feel "weightless and floaty because they never really come to a settle." **[S]** (same, via summary)
- Leave moving holds to the rig, not to frame-by-frame, because hand-drawn lines boil at that scale. **[S]** [Motionographer](https://motionographer.com/2023/03/21/7-ways-to-mix-frame-by-frame-and-rigged-animation/)
- **[H] numbers:** drift ≤ 1–2% of body height, or ≤ 2–3° rotation, over 12–48 f. Ease out of the key pose, decelerating into the drift.

### 2.6 Squash and stretch amounts
- Volume stays constant (the flour-sack rule). In 2D, keep width × height constant; for an ellipse the area is π/4·w·h. **[S]** [Wikipedia: Twelve principles](https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation), [SpritePilot](https://spritepilot.com/blog/squash-and-stretch-sprites)
- Area tolerance: within about 10% (their squash frame is at 91% of the round area and still reads as the same ball). **[S]** [SpritePilot](https://spritepilot.com/blog/squash-and-stretch-sprites)
- A reference bouncing ball uses stretch 1.25, squash 1.5, and a valid range of 1–2. **[S]** [Josh Comeau](https://www.joshwcomeau.com/animation/squash-and-stretch/)
- Hard or heavy objects get less. In realistic scenes "feel it, don't see it." Extreme distortion lasts only 1–2 frames. **[S]** [Pixune](https://pixune.com/blog/squash-and-stretch/), [Sprite-AI](https://www.sprite-ai.art/guides/animation-principles)
- **[H] for character rigs:**
  - Body/torso: 3–8% in dialogue, 10–20% on takes and landings, 25%+ only on 1–2 frame accents.
  - Use `scaleY = s`, `scaleX = 1/s` about the contact point (feet), not the centre.
  - Limbs stretch via IK "max stretch" (Moho example: 150%) only on fast frames.

### 2.7 Smears, multiples and motion lines
- There are three types: elongated in-betweens, multiples (duplicates along the path) and motion lines. All three can be computed from per-vertex motion offsets. **[S]** [SIGGRAPH 2024 "SMEAR"](https://dl.acm.org/doi/fullHtml/10.1145/3641519.3657457)
- **Multiples suit puppet rigs** because they don't distort the model. Super Science Friends, a 2D puppet show, used them. **[S]** [EPFL graphsearch](https://graphsearch.epfl.ch/concept/69363911)
- Typically 2–5 semi-transparent duplicates. **[S, weak]** [Grokipedia](https://grokipedia.com/page/Smear_frame)
- Elongated smears suit fast single-path moves (punches, swings, turns). **[S]** [RebusFarm](https://rebusfarm.net/blog/smear-frames-in-animation-how-animators-create-fast-and-dynamic-motion)
- In After Effects, the Echo effect (Echo Time = length, Echo Count = number of copies) gives multiples on vector art. **[S]** [Motion Design School](https://motiondesign.school/blog/smears-with-echo-effect/)
- Motion lines ("hatching") are longer at the trailing side. **[S]** [Clip Studio](https://tips.clip-studio.com/en-us/articles/6170)
- **[H] for code:**
  - On any frame where a part moves more than about 1/4 of its own length, draw 2–4 multiples at 60/35/15% opacity along the sampled path, *or* stretch the part along its velocity vector.
  - Only on 1–2 frames, never across holds.

---

## 3. Posing

- **Line of action:** use C or S curves. Straight lines make stiff poses. **[S]** [Clip Studio](https://tips.clip-studio.com/en-us/articles/7847)
- **Silhouette test:** fill the character black and check for confused areas, overlapping limbs and missing negative space. **[S]** [Animworks](https://anim.works/silhouette-in-animation/)
- **Twinning:** symmetrical poses look "wooden" (Thomas & Johnston).
  - Fix: raise one arm a bit, rotate one wrist differently, splay one foot more. **[S]** [Animation Mentor: twinning](https://www.animationmentor.com/blog/twinning-and-why-you-should-usually-avoid-it/)
  - Tilt the head or body. "A tilt… automatically breaks symmetric poses." Give every joint a different angle. **[S]** [Animator Island](https://www.animatorisland.com/twinning-102-change-it-up/)
  - Timing twins too, e.g. both arms swinging together or a perfectly level head. **[S]** [School of Motion mistakes](https://schoolofmotion.com/blog/new-to-2d-character-animation-here-are-the-most-common-mistakes-and-how-to-avoid-them)
  - **[H] numbers:** offset paired limbs by 2–4 f; vary paired angles by ≥ 8–15°.
- **Contrapposto:** weight goes on one leg. The hip over that leg rises and the shoulder above it drops, so the hip and shoulder lines tilt *opposite* ways (same-way tilt = leaning). The waist-up framing should still show whether the character is standing or sitting. **[S]** [Animator Island physics pt 4](https://www.animatorisland.com/principles-of-animation-physics-part-4/), [Skyrye](https://skyryedesign.com/art/20-gesture-drawing-poses/)
  - **[H]:** hip line 4–8°, shoulder line 3–6° opposite.
- **Staging for camera:** poses may "only look good from this view." Cheat to the lens. **[S]** [UW CSE course handout](https://courses.cs.washington.edu/courses/cse490j/09wi/490j_assignment6/index.html)
  - **[H]:** keep hands off the face and torso silhouette when they carry the gesture.
  - Keep 3/4 views facing the side of frame the character is looking toward, so there's lead room.
- **Pushing poses:** "push the pose FURTHER than you think." Animation Mentor's trick is to scale an old shot's vertical translation up so the highs go higher and the lows lower. **[S]** [Animation Mentor: exaggeration](https://www.animationmentor.com/blog/exaggeration-the-12-basic-principles-of-animation/)
  - Keith Lango: "Push the pose, but honor the anatomy." The more realistic the design, the smaller the safe range. **[S]** [Keith Lango](http://keithlango.blogspot.com/2008/09/pushing-poses.html)
  - **No source gives a percentage.** **[H]:** push key-pose deltas 20–40% beyond reference for a cartoony design, 10–15% for a realistic one, and apply it to the deltas, not the absolute angles.
- **Weight and balance:** the vertical through the centre of gravity must fall inside the base of support, or the character tips. Arms held out shift the centre of gravity. The support nearer the centre of gravity bears proportionally more weight. **[S]** [CGWire physics](https://blog.cg-wire.com/physics-and-mechanics-principles-in-animation/), [Garcia, Physics for Animation Artists](https://www.researchgate.net/profile/Alejandro-Garcia-22/publication/220721852_Physics_for_Animation_Artists/links/5b3311b0aca2720785e9856e/Physics-for-Animation-Artists.pdf)
  - **[H] for a code rig:** compute a centre-of-gravity proxy (weighted part centroids) every frame. Assert it lies between the feet on held poses, unless the beat is "falling".

---

## 4. Cut-out rig specifics

### 4.1 Drawing substitution vs deformation
- **Harmony:** substitutions are cycled with `[` and `]` or picked in the Drawing Substitutions view. Cloned parts inherit new drawings. Rigs need a **master peg**. **[S]** [Toon Boom help: substitutions](https://helpcentre.toonboom.com/hc/en-ca/articles/41014001536275-How-do-I-add-a-substitution-drawing-while-animating-a-rig), [Harmony 21: rigging](https://docs.toonboom.com/help/harmony-21/essentials/getting-started/character-building.html)
- Bone deformers let a single drawing bend at the elbow "without having to worry about parts detaching, pivot points, or clipping outlines." With deformers, articulations don't need to overlap. **[S]** [Harmony 22: deformers](https://docs.toonboom.com/help/harmony-22/premium/getting-started/deformation.html), [Harmony 20: articulations](https://docs.toonboom.com/help/harmony-20/advanced/rigging/about-articulation.html)
- Production rigs mix the two: **substitutions for hands, eyes, feet and mouths; deformers for limbs and body.** **[S]** [Little Miss Hellraiser rig](https://bruks2d.gumroad.com/l/HellraiserRig), [Sonnie rig](https://drawnsean.gumroad.com/l/sonnie)
- Harmony **Attribute Controllers** add offsets on top of existing keys, i.e. additive layers. **[S]** (Toon Boom docs, via search)
- **Moho:**
  - Smart bones on forearm and shin drive elbow and knee corrections automatically.
  - Smart bones can drive switch layers.
  - Build mouths from one stacked rest vector plus smart-bone actions, so dialogue continues through a head turn. **[S]** [Lost Marble forum threads](https://lostmarble.net/forum/viewtopic.php?t=37281), [switch vs smart bones](https://lostmarble.net/forum/viewtopic.php?t=26128)
- **After Effects:**
  - Joysticks 'n Sliders interpolates between 5 key poses (origin, L, R, up, down) for head turns and faces. Switch Templates swap layers by joystick position. **[S]** [aaeplugins](https://aaeplugins.com/plugins/joysticks-n-sliders/)
  - Keyframe the controllers, never the shapes. **[S]** [School of Motion quick character](https://schoolofmotion.com/blog/quick-character-after-effects)

### 4.2 Joint overlap tricks and keeping limbs from breaking
- Draw joints as circles around the pivot so rotation never shows a gap. **[S]** [Motionographer](https://motionographer.com/2023/03/21/7-ways-to-mix-frame-by-frame-and-rigged-animation/), [Duik Bassel class](https://www.skillshare.com/en/classes/character-rigging-with-duik-bassel/1265117639)
- Missing joint-overlap art is the top beginner rig error. A pivot "even slightly off" reads wrong immediately. Too many bones means more breakage. Test extreme poses. **[S]** [Drawphics](https://drawphics.com/how-to-rig-a-2d-character/), [School of Motion](https://schoolofmotion.com/blog/new-to-2d-character-animation-here-are-the-most-common-mistakes-and-how-to-avoid-them)
- Harmony hides overlaps with the **matte port** (a single layer) or the **Cutter effect** (groups or effects). Inverting a cutter shows only the intersection. **[S]** [Harmony 21: masking and cutting](https://docs.toonboom.com/help/harmony-21/advanced/effects/about-masking-and-cutting.html)
- Moho: hide joint seams by animating line width to 0 on the overlap edge. **[S]** [Lost Marble forum](https://lostmarble.net/forum/viewtopic.php?t=35803)
- Moho angle constraints stop knees bending backward (shin min −10°, max 120° in the official tutorial). **[S]** [Moho Tutorial 3.2](https://www.lostmarble.com/moho/manual/tut03/02/index.html)
- **RubberHose** bends by length: when the controllers come closer than the hose length, it must bend.
  - Roundness 0% = sharp elbow, 100% = soft curve.
  - "Realism" at 100% is snappy IK; lower is springy. "Something between" is recommended.
  - Animating the bend direction fakes foreshortening as a limb turns. **[S]** [Battle Axe RH3 controls](https://help.battleaxe.co/rubberhose3/controls.html), [RH2 controls](https://help.battleaxe.co/rubberhose2/controls.html), [School of Motion RH2 review](https://schoolofmotion.com/blog/rubberhose-2-review)
- **[H] for SVG:**
  - Every child part's joint end is a circle of radius ≥ the limb half-width, centred on the pivot.
  - Clamp joint angles per bone.
  - Bendy limbs: a "hose" path whose control points come from the start/end distance vs a fixed length.

### 4.3 Head turns with swapped views
- Interpolate between front and 3/4, then switch the head-base drawing to fix ear lines. **[S]** (LOKI rig author tip, via [Toon Boom search results](https://helpcentre.toonboom.com/hc/en-ca/articles/41014001536275-How-do-I-add-a-substitution-drawing-while-animating-a-rig))
- Fake the 3/4 by sliding the face features halfway across the front head, then switch views fast. "What makes the animation look smooth is having the character *perform into the turn* rather than simply switching artwork." **[S]** [Lost Marble forum](https://lostmarble.net/forum/viewtopic.php?t=37840)
- Onion-skin ahead so the points nearly match at the switch frame. **[S]** (same forum set)
- Dip the head and blink during the turn. Characters should blink when they change eye direction. **[S]** [Animation Apprentice](https://animationapprentice.blogspot.com/2020/09/do-animated-characters-need-to-blink.html)
- **[H]:** put view swaps on a frame of fast motion, ideally with eyes closed or a smear. Lead with the eyes, then a 1–2 f squash/dip on the head as the view changes. Don't swap during a hold.

### 4.4 IK for planted feet
- Moho **Lock Bone**: the parents move so the locked bone stays still. Lock on contact and unlock just before lift-off. The lock is an animated parameter.
  - Key the chain on the lock frame and on the frame before unlock, otherwise the foot pops.
  - "Auto Assist in Bone Lock" (14.1+) adds that key. **[S]** [Moho Tutorial 3.2](https://www.lostmarble.com/moho/manual/tut03/02/index.html), [Lock Bone tips](https://lostmarble.net/forum/viewtopic.php?t=36769)
- Pros prefer **target bones** with an independent foot angle, so IK can't rotate the foot. **[S]** (same thread)
- Duik Ángela gives IK, controllers, auto-rig and Bézier IK for spines and tails. **[S]** [Duik guide](https://duik.org/guide/Angela/guide/rigging.html)
- **[H] for code:**
  - Feet are IK targets in world space. Animate the hips, solve two-bone IK for the legs.
  - Assert foot world position Δ < 0.5 px across every planted span.
  - Clamp the max leg extension so the knee never snaps straight.

### 4.5 Avoiding the floaty "puppet" look: overlap, drag, follow-through
- **Successive breaking of joints** (Art Babbitt, taught by Williams): parts further down the chain lag more. Shoulder → elbow → wrist → fingers. Applies to spine, hair, cloth and jowls. "Things don't come to a stop all at once" (Walt Disney). **[S]** [Animation Apprentice: Babbitt](https://animationapprentice.blogspot.com/2019/04/what-is-successive-breaking-of-joints.html), [Story Driven Arts](https://storydrivenarts.com/successive-breaking-of-joints/)
- Floatiness comes from no connection with the ground and a centre of mass that doesn't shift. Keying everything on the same frame "kills the subtle arcs and waves." **[S]** [School of Motion](https://schoolofmotion.com/blog/new-to-2d-character-animation-here-are-the-most-common-mistakes-and-how-to-avoid-them), [SquashNStretch](https://squashnstretch.net/quadruped-animation-mistakes/)
- Duik automations (spring, swing, wiggle) and FK overlap controllers exist. Giant Ant's view is that automation "can only get you so far". **[S]** [Duik GitHub](https://github.com/RxLaboratory/Duik), [Grandin](https://schoolofmotion.com/blog/jay-grandin-podcast-podcast)
- **[H] for code:**
  - **Offset:** each child joint follows its parent's angle delayed by 1–3 f, with an overshoot of 10–25% of the parent's last angular change, settling over 6–12 f (a damped spring: ζ ≈ 0.4–0.6 for hair and cloth, 0.7–0.9 for limbs).
  - **Never** put spring automation on the primary acting joints (head, chest, hips). Those must be keyed.

### 4.6 Secondary motion
- Secondary action should "support, not distract": a nod, a weight shift, eyes following the gesture, breathing. **[S]** [Educational Voice](https://educationalvoice.co.uk/animation-best-practices-2/)
- Limited animation keeps characters alive with hair moving in the wind, lip movements and blinks. **[S]** [Wikipedia: Limited animation](https://en.wikipedia.org/wiki/Limited_animation)
- Many animators forget to move the **jaw**, which makes dialogue look static. **[S]** [Lost Marble forum](https://lostmarble.net/forum/viewtopic.php?t=37840)

---

## 5. Lip sync

### 5.1 Mouth sets

| System | Shapes | Source |
|---|---|---|
| **Preston Blair** | **10**: AI, E, O, U, etc (C D G K N R S TH Y Z), L, WQ, MBP, FV, rest | [S] [Gary C. Martin](https://www.garycmartin.com/mouth_shapes.html), [ResearchGate figure](https://www.researchgate.net/figure/The-Preston-Blair-phoneme-series-Each-visual-representation-viseme-represents-one-or_fig1_215721080) |
| **Hanna-Barbera / "A–F"** | **6** basic: A closed (M B P); B slightly open, clenched teeth (K S T, EE); C open (EH AE); D wide (AA); E slightly rounded (AO ER); F puckered (UW OW W). Optional extras: G (F V), H (long L), X (rest). The H-B origin claim comes from the Rhubarb README, not a primary H-B document. | [S] [Rhubarb README](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/README.adoc) |
| Rhubarb ↔ Preston Blair mapping | A=MBP, B=etc, C=E, D=AI, E=O, F=U, G=FV, H=L, X=rest | [S] [Rhubarb GitHub](https://github.com/DanielSWolf/rhubarb-lip-sync) |
| **Adobe Animate auto lip-sync** | **12** visemes mapped to frames of one graphic symbol | [S] [Adobe help](https://helpx.adobe.com/animate/desktop/multimedia-and-video/symbol-instances.html) |
| Practitioner reductions | Some Moho animators merge sets down to 6 because 10 "looks too busy". Others use 13. | [S, forum] [Lost Marble](https://www.lostmarble.net/forum/viewtopic.php?t=34252) |

- Rhubarb uses C as the in-between from A/B to D, and E as the in-between from C/D to F. **[S]** [README](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/README.adoc)
- The same word changes shape with emotion (the six basic emotions). Test the expression-specific mouths. **[S]** [Lemay](https://www.brianlemay.com/Pages/animationschool/animation/lipsyncbook/lipsync.html)
- **[H]:** draw each mouth in 2–3 emotional variants (neutral, smile, frown), selected by an emotion channel × viseme. Add a separate **jaw** rotation that scales with vowel openness.

### 5.2 Timing the mouth ahead of the audio
- "NEVER HAVE THE DRAWING AFTER THE SOUND." **[S]** [Lemay](https://www.brianlemay.com/Pages/animationschool/animation/lipsyncbook/lipsync.html)
- Closed-mouth and puckered sounds (B M P F V, often C S, plus Ooh W Q) go on the same frame as the sound or 1 frame before. Other shapes can lead by 1–3 frames, depending on the actor. **[S]** (Lemay)
- Standard lead is **2 frames**. Heavily emphasised sounds lead by **6–8 frames**. **[S]** [Escape Studios](https://escapestudiosanimation.blogspot.com/2022/04/lipsync-two-frames-ahead-of-audio.html)
- Open the jaw 1–2 frames before the audio. Hold M/B/P for a couple of frames, then pop open. **[S]** [Pluralsight](https://www.pluralsight.com/resources/blog/software-development/proven-tips-animating-believable-lip-sync)
- Head and body lead the dialogue by 4–6 f. **[S]** (Lemay)

### 5.3 Holding vs flapping
- Don't draw every vowel and consonant, or the mouth will "flap all over the place." Each mouth shape needs **at least 2 frames** on screen. **[S]** [Lemay](https://www.brianlemay.com/Pages/animationschool/animation/lipsyncbook/lipsync.html)
- "Keep it simple, don't over-animate the mouth." **[S]** [Skwigly](https://www.skwigly.co.uk/acting-animation-character-animation-working-dialogue/)
- **[H] post-process for automated output:**
  1. Shift all cues −2 f.
  2. Merge any cue shorter than 2 f into its neighbour, keeping closed shapes (A/MBP) and dropping the weaker vowel.
  3. Ensure every M/B/P reaches a full close for ≥ 2 f.
  4. On holds over 12 f of open vowel, ease the jaw closed about 20%.
  5. Return to X/rest within 4–6 f of the end of a phrase.

### 5.4 Automated tools and their outputs
- **Rhubarb Lip Sync** (CLI):
  - Shapes: A–F plus optional G, H, X (`--extendedShapes`, default `GHX`).
  - Formats: `-f tsv|xml|json|dat`.
    - TSV: `seconds<TAB>shape`, first at 0.00, last = end of the recording with a closed mouth.
    - JSON: `{metadata:{soundFile,duration}, mouthCues:[{start,end,value}]}`.
    - Moho `dat`: `--datFrameRate`, default 24.
  - `-d dialog.txt` improves recognition (recommended). `-r pocketSphinx` (English) or `-r phonetic` (any language). **[S]** [README](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/README.adoc)
- **Papagayo / Papagayo-NG:**
  - Manual alignment: you type the words and drag them over the waveform.
  - Default set is Preston Blair (also Fleming & Dobbs). Sets are JSON in `phonemes/`.
  - Project file is `.pgo`. Export is a Moho switch `.dat`: first line `MohoSwitch1`, then `frame shapeName` lines.
  - The Moho switch layer must contain AI, E, etc, FV, L, MBP, O, rest, U, WQ. **[S]** [Papagayo-NG](https://github.com/steveway/papagayo-ng), [Papagayo tutorial](https://github.com/LostMoho/Papagayo/blob/master/installer/Papagayo/help/tutorial1.html), [Wikipedia](https://en.wikipedia.org/wiki/Papagayo_(software))
- OpenToonz and Tahoma2D take Preston Blair names. **[S]** [Rhubarb GitHub](https://github.com/DanielSWolf/rhubarb-lip-sync)

---

## 6. Reacting to an event (fear or surprise as the ground moves)

**Measured human order of a startle [S]** ([Wikipedia: Startle response](https://en.wikipedia.org/wiki/Startle_response); the latencies are summarised from EMG literature):
- The eyes close first (20–80 ms).
- Then the head goes forward and down (60–120 ms), the neck (75–121 ms), the shoulders jerk up (100–121 ms) and the arms flex in (125–195 ms).
- The legs come last (145–395 ms).
- The whole response is a "descending flexor wave" from the head to the knees. Its function is defensive: close the eyes, duck the head, pull the limbs in.
- After a 250–300 ms lull, a second response can come at 400–450 ms.

**Balance [S]**
- When a foot slides, the centre of gravity stays behind. Recovery means reaching or sticking limbs out. Real slips have asymmetric poses, arms thrown out on instinct, and panicked faces. **[S]** [Animation Mentor: slip and recovery](https://www.animationmentor.com/blog/tutorial-animate-character-slip-and-recovery/)
- Arms windmill *in the direction the trunk is tipping*. The swing is uneven, the arms drift in and out of step, and big swings cost balance. Hands reach out and go soft on contact. **[S, simulation study]** [Equilibria PR](https://github.com/Josh-Prints/Equilibria/pull/5)
- Holding arms out widens control of the centre of gravity. Reaching for a support widens the base of support. **[S]** [CGWire](https://blog.cg-wire.com/physics-and-mechanics-principles-in-animation/)

**Eyes lead [S]**
- Eyes lead the head and "only stick to something for a few frames during a motion." **[S]** [Animator Island](https://www.animatorisland.com/eyes-qa-eyeball-inside-the-head-eye-motions/)

**Recipe for "the ground lurches" [H, built from the above; frames at 24 fps]**

| Frames | Beat |
|---|---|
| 0 | Event: the ground moves (a camera shake starts here). |
| 1–2 | **Blink/squint** plus brows up. Pupils shrink if the rig supports it. |
| 2–3 | Head ducks forward and down 3–6°. Shoulders rise toward the ears (hunch) by 3–4 f. |
| 3–5 | Arms flex in toward the chest. The hips drop slightly, knees bend, base widens. |
| 4–10 | Feet stay planted (IK) while the hips are pushed by the ground. The centre of gravity leaves the base. |
| ~6–8 | **Eye dart** toward the danger or the ground (1–2 f move). The head follows 3–5 f later. Eyes go wide: a **take** accent with a brief stretch, fear version. |
| 8–20 | **Balance reaction.** The arm on the tipping side goes out and up. The other arm lags 2–4 f, never mirrored. Torso counter-leans. One foot may step out to re-establish the base. |
| 12–24 | **Hand reaches for support** (wall, table, other character). The eyes find the support target *before* the hand moves (eyes lead by 3–6 f). The fingers open on the way, then the hand goes soft and grips on contact with a 2–3 f squash. |
| 20–40 | **Settle.** A wobble or two with diminishing amplitude, each smaller and slower (about 60% of the previous amplitude, period stretching). |
| 40+ | Moving hold in a guarded pose: knees bent, weight low, a fast breath (see §7), with eye darts scanning every 12–30 f. |

- Surprise (a positive or neutral event) uses the same front end (blink, then take) but no defensive flexion. Its accent is up and open: stretch, brows up, arms up and out. **[H]**
- For a broader comedy read, use the School of Motion take timing (§2.3) as the skeleton. Insert the startle's head-duck at the anticipation pose and the balance flail after the accent. **[H]**

---

## 7. Idles and holds in explainers

### 7.1 Numbers from measurement

| Behaviour | Value | Source |
|---|---|---|
| Blink rate at rest | About 15–17/min (range 10–25). Concentrated or reading: about 10/min. A common rule: about 12/min. | [S] [PLOS ONE 2025](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0338262), [Sci Rep 2025](https://www.nature.com/articles/s41598-025-04839-y), [PMC high-speed study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4043155/) |
| Blink duration | 100–400 ms overall; fully closed about 58 ms; voluntary blink to 97% reopening 299 ms | [S] (same) |
| Breathing at rest | 12–20 breaths/min, i.e. a 3–5 s cycle | [S] [American Lung Association](https://www.lung.org/blog/respiratory-rate-vital-signs), [Wikipedia](https://en.wikipedia.org/wiki/Respiratory_rate) |

**[H] conversion for explainers:**
- A speaking or listening character: blink every 2–6 s, *irregularly* (jitter ±50%). Add an extra blink at every thought change, head turn or gaze change (Hooks; Animation Apprentice, above).
- Breathing: a 3.5–4.5 s cycle at rest, about 2 s when afraid. Chest/shoulder rise 1–2% of torso height. Inhale about 40% of the cycle, exhale about 60%.

### 7.2 Practice
- Idle cycles are usually 2–4 s. A long idle with weight shifts runs 8–12 s. A single looped idle "becomes noticeable within 90 seconds", so add randomised look-arounds and posture adjustments. **[S]** [MocapOnline idle guide](https://mocaponline.com/blogs/mocap-news/idle-animation-game-dev-guide), [MocapOnline loop](https://mocaponline.com/blogs/mocap-news/idle-animation-loop)
- Add a subtle lateral pelvis rock; without it characters look "rigidly frozen." Offset the two arms so breathing isn't robotic. **[S]** (same), [Steam guide](https://steamcommunity.com/sharedfiles/filedetails/?id=350030896)
- Explainers: "If everything is always moving, nothing feels important." **[S]** [Videorize](https://www.videorize.com/blog/how-to-animate-explainer-videos-well)
- Holds give the audience time to absorb information. **[S]** [RMCAD](https://www.rmcad.edu/blog/animating-emotions-capturing-subtle-expressions-and-body-language/)
- Too-small gestures don't register, so use fewer gestures, each with a clear pose. **[S]** [ExplainVisually](https://explainvisually.co/en/7-practical-animation-tips/)

### 7.3 Keeping a character alive for 10+ s under narration [H, built from the above]
Layer these as **additive, non-looping** channels, each with a different prime-ish period, so the combination never visibly repeats:

1. **Breath:** 3.7 s period ±10% jitter. Chest scale Y +1.5%, shoulders up 0.5–1 px per 100 px of height, head up a fraction, arms lag the chest by 3 f.
2. **Weight shift:** every 6–11 s (random). Move the hips 1–2% of height toward the new support leg over 18–30 f, with contrapposto re-tilting and the head lagging 4–6 f. Feet stay planted.
3. **Blinks:** as in §7.1, with roughly 1 in 6 a double blink.
4. **Eye darts:** every 1.5–4 s while "thinking". Each is 1–2 f with tiny 2–4 px saccades. The eyes return to the lens or the subject on narration accents.
5. **Head micro-drift:** ≤ 2° over 2–5 s, eased, with direction chosen at random.
6. **Gesture beats:** only on stressed words that matter, at most about 1 per sentence. Use a prep → stroke on the accent → post-stroke hold of 8–20 f → partial retraction to a *new* rest pose (don't snap back to the same idle pose).
7. **Stillness budget:** when the narration carries a key fact or on-screen text appears, damp all idle channels to 30–50% amplitude and suppress gestures, so the viewer reads the screen.

---

## 8. Common amateur failures in puppet animation, and fixes

| Failure | Why it happens | Fix | Label |
|---|---|---|---|
| **Everything moves at once / "wiggling"** | All controls keyed on the same frames; constant motion | Successive breaking of joints (§4.5); hold poses ≥ 6 f; motion only where meaning is | [S] Williams/Babbitt; [Larry's](https://www.awn.com/tooninstitute/lessonplan/timing.htm); [CG Channel](https://www.cgchannel.com/2022/03/10-subtle-mistakes-to-avoid-in-character-animation/) |
| **Floaty** | Spline interpolation between keys, no settle, centre of mass not shifting, no ground contact | Block stepped; add settles; planted IK feet; centre of gravity over the base; moving holds smaller than the moves around them | [S] Animation Mentor; [AnimSchool](https://blog.animschool.edu/2024/11/27/create-moving-holds-animating-nothing/); School of Motion |
| **Twinning** (mirrored limbs, same timing) | Copying poses or values between sides | Vary angles ≥ 8–15° [H], offset 2–4 f [H], tilt the head or body | [S] Animation Mentor, Animator Island |
| **Stiff, straight poses** | No line of action; tube limbs | C/S curve; bend arms and thighs slightly; contrapposto | [S] Clip Studio; School of Motion |
| **Weak poses** | Copying reference too literally | Push further than feels comfortable, but honour the anatomy | [S] Animation Mentor; Keith Lango |
| **Broken joints / gaps** | No overlap art; wrong pivots | Circle joints on exact pivots, angle limits, cutters/mattes or deformers | [S] Drawphics; Toon Boom; Moho |
| **Sliding feet** | FK legs; IK lock popping | World-space IK targets; key on lock and unlock frames | [S] Moho docs and forum |
| **Late / flappy lip sync** | Shapes on the waveform peak; one shape per phoneme | Lead by 2 f; ≥ 2 f per shape; drop weak sounds; move the jaw | [S] Lemay, Escape Studios, forum |
| **Dead eyes** | No blinks, eyes locked during head moves | Blink on thought and gaze changes; eyes lead the head | [S] Hooks; Animator Island |
| **Visible loop / robotic idle** | One short cycle | Layered non-repeating channels; vary every 90 s at most | [S] MocapOnline |
| **Puppet pop at view swaps** | Switching drawings with no performance | Swap during fast motion, a blink or a smear; perform into the turn | [S] Lost Marble forum |
| **Mixed-rate jank** | A rig on ones next to frame-by-frame on twos | One rate per film; step the rig to 2s when mixing | [S] Motionographer |
| **Over-reliance on automation** | Wiggle/spring on acting joints | Automation only on secondary parts (hair, cloth, props); key the acting | [S] School of Motion; Grandin (Giant Ant) |
| **Over-gesturing in explainers** | Illustrating every word | Gestures motivated by intent, on accents only; holds while key information lands | [S] Animation Mentor; Videorize |

---

## 9. Implications for a code-rigged SVG animator skill [H]

1. **Data model.**
   - Bones (pivot, parent, angle limits).
   - Parts with **substitution sets**: hands × N, mouths A–X × emotion, eyes open/half/closed, head views front/3-4/profile.
   - World-space IK targets for the feet and for hands on props.
   - Additive layers: acting keys, then idle channels, then secondary springs.
2. **Authoring passes as code.**
   - `poses.thumbs` renders a contact sheet.
   - `block` = stepped keys only, with a pose test render.
   - `breakdowns` adds arcs and overlap.
   - `spline` = named spacing charts.
   - `polish` adds lip sync, blinks, darts and secondary motion.
3. **Timing primitives.** `take()`, `doubleTake()`, `startle()`, `reachFor(target)`, `lookAt(target)` (eyes first, then head after 3–5 f, blink if the angle is over about 20°), `gesture(stressTime)` (prep 4–6 f before the word), `blink()`, and `breathe()`. All take frame counts from §2.3.
4. **Sampling.** Global `onTwos` flag for character channels. Camera and slow drifts are always on ones.
5. **Automated QC (fail the render if any of these hold).**
   - Foot slide over 0.5 px on planted spans.
   - Joint angle beyond its limit.
   - Pose held under 6 f between accents.
   - Paired limbs within 5° *and* within 1 f of each other for more than 12 f (twinning).
   - Mouth shape under 2 f.
   - Mouth cue after its audio onset.
   - No blink in 8 s.
   - Idle channel period collision (identical loop) within 20 s.
   - Centre of gravity outside the base of support on a held, non-falling pose.
   - Squash area drift over 10%.
