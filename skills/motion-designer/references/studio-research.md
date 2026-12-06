# Motion-design and 2D animation pre-production: how studios actually do it

Research for a skill that stops an AI from designing sloppy assets. Compiled 2026-10-21.

**Labels**
- **[S]** = documented by a named source: the studio itself, a first-hand interview, a standards body or a published practitioner. The URL is given.
- **[S-2]** = documented, but by a secondary or third-party source (trade press, a vendor blog, student notes, a summary). Usable, but weaker.
- **[H]** = industry heuristic. It is common practice or my synthesis, with no single authoritative number behind it. Treat it as a default, not a fact.

**Honest gaps up front.**
- No studio we found publishes a numeric rule for character-versus-background value separation. The numbers in section 3 are heuristics, anchored to the WCAG 3:1 graphics contrast standard.
- Kurzgesagt has never published a style guide. The lighting, glow and gradient notes in section 4 are visual analysis [H], not studio statements.
- Buck, Giant Ant, Oddfellows and ManvsMachine describe their process only in interviews. None publishes a step-by-step pipeline with gates.

---

## 1. The pipeline and its order

### 1.1 The canonical order, as studios document it

| # | Stage | Output | Typical approver | Gate before moving on |
|---|---|---|---|---|
| 1 | Research and brief | Brief, sources, moodboard | Client or EP | The single message is agreed |
| 2 | Script | Locked script (often called the "record draft") | Client, EP, subject expert | Script locked; every word has a visual intent |
| 3 | Voice-over / scratch audio | Recorded VO, which sets timing | Director | The VO is the timing master |
| 4 | Storyboard, then animatic | Panels, then a timed edit of panels over the VO | Director, then client or EIC | **Animatic lock = duration lock** |
| 5 | Style frames | 1 to 4 full-fidelity frames | Client or CD | **Look lock**: palette, value, texture, line, light |
| 6 | Design boards | Every key scene at full fidelity | CD or AD | Every board matches the locked look |
| 7 | Asset design | Characters (turnarounds), props, environments, layered and named | AD | Assets pass the style-guide QC |
| 8 | Rig and build | Rigged characters, comps | Lead animator | Rigs deform without breaking the design |
| 9 | Animation | Shots | Director or animation director | Shot approvals |
| 10 | Compositing and finishing | Final frames | CD | Matches the style frames |
| 11 | Music, SFX and mix | Final audio | Director or client | Delivery spec |

Notes on the order:
- **Studios disagree on whether style frames come before or after boards.**
  - Buck's Good Books pitch went: inspiration images → AD/ACD "look frames" for the pitch → script walk-through for imagery and transitions → storyboards and boardomatic [S] (https://motionographer.com/2012/03/26/interview-buck-good-books-metamorphosis/).
  - Art of Styleframe recommends storyboard first, then one or two style frames, then animation [S-2] (https://artofstyleframe.com/blog/styleframe-design-guide/).
  - In practice, a pitch puts 1 to 3 look frames *first* to win the job. Production then runs boards → animatic → full design boards.
- **Giant Ant's order is "wrote, boarded, designed and animated"** [S-2, Stash quoting the studio] (https://www.stashmedia.tv/giant-ant-tells-the-tales-of-mark-eting-for-optimizely/). Jay Grandin says the studio's quality jumped once it understood "the value of a really good storyboard and … really good style frames". Before that, animators "designed as they moved through the timeline" [S] (https://schoolofmotion.com/blog/jay-grandin-podcast-podcast). **This failure mode is exactly the one an AI falls into.**
- **Kurzgesagt** runs research → script (about a dozen drafts) → sketch and storyboard with visual metaphors → illustration → VO → animation → music and SFX. Steve's VO "provides the timing for the animation team" [S] (https://kurzgesagt.org/what-we-do?visit=videos).
- **US TV (Cartoon Network/Disney-style)** runs premise → outline → script drafts (first, second, record, shipping) → record → boards start from the record draft → animatic in 4 iterations (first, second, **lock**, shipping) → B&W designs (backgrounds first) → colour design → shipment overseas → animation → post [S-2, Eric Bravo, TV storyboard artist] (https://www.eric-bravo.com/the-storyboard-room/the-2d-animation-pipeline).
  - The lock animatic "locks in the time duration" and goes to the EIC for notes.
  - **Design starts only after the animatic is locked.**
  - Each design category is approved by the EP before it ships.

### 1.2 Durations (where sources give them)

| Context | Number | Label |
|---|---|---|
| Kurzgesagt, 10-min video | ~200 unique illustrations, icons, characters and assets | [S-2] 10.studio, from Kurzgesagt's "1200 hours" video (https://10.studio/the-incredible-amount-of-work-behind-kurzgesagts-beautiful-animated-videos/) |
| Kurzgesagt illustration | 2–3 illustrators × 8–12 weeks full-time | [S-2] same |
| Kurzgesagt animation | 2–3 animators × 8–10 weeks | [S-2] same |
| Kurzgesagt total | 1,200+ hours per video; studio of ~70 people (2024) | [S] Forbes interview with Dettmer (https://www.forbes.com/sites/danidiplacido/2024/10/24/kurzgesagt-in-a-nutshell-creator-talks-youtube-tiktok-and-optimistic-nihilism/) |
| Kurzgesagt script | "about a dozen drafts"; scripts take weeks to years | [S] kurzgesagt.org |
| TED-Ed lesson | at least 4 months from pitch to release; script 800–900 words | [S] EdSurge, educator interview (https://www.edsurge.com/news/2018-08-16-behind-the-scenes-of-ted-ed-s-wildly-popular-youtube-channel-for-students) |
| TED-Ed (2025) | "six-month process" end to end | [S-2] Forbes (https://www.forbes.com/sites/eshachhabra/2025/06/30/how-ted-ed-became-a-global-learning-phenomenon/) |
| TED-Ed *Ada* series | 4 animators, 8–9 weeks per episode, episodes overlapped | [S-2] Forbes (https://www.forbes.com/sites/bennyhareven/2025/01/27/animation-meets-big-ideas-in-ada-a-new-ted-ed-narrative-series/) |
| TV board, 11-min episode | ~5 weeks for the board team (some shows 6) | [S-2] makingtoons (https://makingtoons.tumblr.com/post/177946571466/how-tv-cartoons-are-made-a-mostly-simplified) |
| *Regular Show* boards | 3 weeks of thumbnails → pitch → 1 week of notes → 2nd pitch → 1 week of clean-up | [S-2] same |
| TV boards (Toon Boom) | 2–3 weeks of rough thumbnails; 2 board artists per 11-min episode for 4–5 weeks; 22-min episode = 2–3 artists for ~8 weeks | [S-2] (https://www.toonboom.com/a-typical-day-in-the-life-of-a-storyboard-artist) |
| TV episode overall | "about a year" from start to air | [S-2] Eric Bravo |
| Explainer studio (vendor) | ~8 weeks total; ~1 week for storyboard; 10–12 days of illustration; animatic ~1 week; ~2 weeks of animation | [S-2] Pigeon Studio (https://studiopigeon.com/blog/how-long-does-it-take-to-produce-an-animation/) |
| 2D animation throughput | 3–5 seconds of finished 2D per animator-day | [S-2] Educational Voice (https://educationalvoice.co.uk/how-long-does-animation-production-take/) |
| Vox-style single-producer explainer | ~3 weeks (one producer does research to sound) | [S-2], third-party, unverified (https://easy-peasy.ai/blog/how-to-make-vox-style-videos-with-ai) |
| Polyphonic | Research plus script ~1 day once the take is decided; thumbnail designed **first** to set palette and fonts, then carried into the edit | [S] Lefevre interviews (https://www.filmindependent.org/blog/exploring-video-essay-form-polyphonics-noah-lefevre/, https://musictap.com/2020/05/11/the-musictap-interview-noah-lefevre-creator-of-the-polyphonic-video-channel/) |

**Rule of thumb [H].** Pre-production, from script lock to approved design boards, takes about 30–50% of a short explainer's calendar. Kurzgesagt spends roughly as many illustrator-weeks as animator-weeks.

### 1.3 Gates, stated as tests [H, synthesised from the above]

- **Script gate:** every line has a visual idea noted beside it. Kurzgesagt sketches "visual metaphors and transitions" before illustrating [S].
- **Animatic gate:** duration is locked. Every shot has a known length, so assets are designed only for what is on screen and for how long.
  - The TV model starts design *after* the lock [S-2].
- **Look gate:** the style frames are signed off. Art of Styleframe: "One beautiful frame proves a moment; two prove a language" [S-2].
- **Asset gate:** each asset passes the world-rules checklist (section 5) and the final-size read test (section 2.4).

---

## 2. Style frames and design boards

### 2.1 What a good style frame is

- It is a **final-quality still from the actual piece**, not a mood image. It shows real palette, light, type at real size, composition and hierarchy, texture and depth [S-2] (https://artofstyleframe.com/blog/styleframe-design-guide/).
- **It must work frozen.** "Motion should not rescue a weak composition" [S-2, same].
- **Test it on a stranger:** an animator who never met the client should be able to read the intended feel from the frame alone [S-2, same].
- **Build it for handoff** [S-2, same]:
  - type stays live;
  - each graphic device sits on its own layer;
  - negative space is left for elements to enter.
- **Choose frames that are useful to animate.** The Oddfellows artists on their School of Motion project "picked the styleframes that would be most useful for animating" and coloured those [S] (https://schoolofmotion.com/blog/getting-unstuck-total-project-walkthrough).

### 2.2 How many

- **Pitch:** "a few styleframes, a moodboard, and a written treatment" (Buck) [S].
  - Giant Ant says that when it pitches it "pitches hard": rewritten script, storyboards, "a lot of style frames" and an animation test [S] (https://motionhatch.com/098-how-giant-ant-became-a-leading-motion-design-studio-jay-grandin).
- **Look lock:** 2–3 for a short spot (opening, midpoint, end card). For longer pieces, one per *distinct visual section*, not one per scene.
  - More than 3–4 drifts into storyboard territory.
  - "If every scene needs its own styleframe … the art direction has not settled" [S-2] (https://artofstyleframe.com/styleframes/).
- **Exploration round:** often 3–4 directions with clearly different moods before choosing one [S-2] (https://motionbees.com/make-strong-animations-with-style-frames/).
- **Design boards (post-lock)** [H]: one board per shot or key beat, at full fidelity. For a 60–90 s explainer this is typically 15–40 boards. For a 10-min Kurzgesagt-scale piece it is ~200 assets/illustrations [S-2].

### 2.3 How frames lock the look

Oddfellows (School of Motion walkthrough) [S]:
1. **Background colour first for each mood**, then sub-colours, then tone and saturation adjusted. The aim was a palette that is not busy.
2. A 3D-texture idea was **rejected** to keep the style a unified flat 2D vector look.
3. Grain was added only after comparing flat and textured versions.
4. **All style frames were reviewed together** in a final design check.
5. A closeup was **simplified because it was too busy**.

What the lock should record [H, standard art-direction practice], as a one-page "look spec" taken from the approved frames:

- **Palette:** 5–8 named colours with hex values, split into BG / midground / character / accent. One accent hue reserved for focus.
- **Value range:** the darkest and lightest values allowed, plus the 3–5 value groups (see section 3).
- **Light direction:** one key direction for the whole piece, for example top-left at 45°. Note the shadow colour, which should not be black.
  - Yasuda (Ghibli): "there is color even in shadows" [S] (https://animationobsessive.substack.com/p/the-artist-who-colored-ghibli).
- **Line treatment:** none, or a single weight; colour, closed or open, and how it scales.
- **Texture:** one grain or noise treatment, with its opacity and scale. Applied globally or to named layers only.
- **Corner radius / shape family:** see section 5.

### 2.4 Checking that frames read at final size

- Gurney on value massing: a simple tonal design "reads from across the room or when reduced to a tiny size" [S] (http://gurneyjourney.blogspot.com/2019/12/plein-air-tip-grouping-tonal-values.html).
- **Squint / downscale test:** view at 50%, 25% and thumbnail size, then ask "what stands out, and is it what should?" [S-2] (https://bradyux.medium.com/why-you-should-start-squinting-at-your-designs-seriously-b0d3e1de917e). Thumbnail practice is to downscale to 120–160 px wide and confirm the focal subject is still identifiable [S-2] (https://1of10.com/blog/youtube-thumbnail-design/).
- **Greyscale test:** desaturate the frame. If shapes merge, fix the values before touching colour [S-2] (https://www.moonb.io/blog/how-to-optimize-thumbnails).
  - This is the same idea as Dice Tsutsumi's teaching that "strong values create a great platform for adding color" [S-2, course outline] (https://schoolism.com/courses/painting/painting-with-light-and-color-dice-tsutsumi).
- **Silhouette test:** fill the character solid black on white. The pose and identity must read from the contour alone. This is early Disney practice [S-2] (https://vsquad.art/blog/articles/what-is-staging-in-animation-a-complete-beginners-guide/).
- **Device test [H]:** view the frame on a phone at arm's length, because most explainers are watched on phones. Type in a 1080p frame should be at least ~40 px cap height for body captions [H].

---

## 3. Colour script and value structure

### 3.1 How a colour script is built

- **Purpose:** an early, low-detail map of the "color, lighting, emotion and moods" of the whole film, built because production happens out of order. It "evolves … hand in hand with story development."
  - Amid Amidi, author of *The Art of Pixar* [S] (https://animatedviews.com/2011/the-art-of-pixar-the-complete-color-scripts-and-select-art-from-25-years-of-animation-an-interview-with-author-amid-amidi/).
- **Eggleston (Toy Story, 1992–95):** small pastel drawings of every scene, concentrating on basic colour, on long strips of black paper.
  - In his words, a "stream of consciousness map of color, value, and visual drama."
  - Single colour keys were about 4.5 × 6 in [S] (https://www.moma.org/audio/playlist/192/2581, https://hyperallergic.com/the-art-of-pixar-chronicle-books/).
  - "The Color Script is an illustration of the story as much as … of the emotions of the characters" [S].
- **Lou Romano (The Incredibles, Up)** [S] (https://www.thunderchunky.co.uk/articles/pixar-colour-and-tent-poles-with-lou-romano/, https://www.moma.org/audio/playlist/192/2575):
  1. Identify the "tent-pole" themes ("themes at their purest form"). Every scene must "hang" on them.
  2. Watch the story reels (the animatic).
  3. Draw long pencil "mini murals" per sequence.
  4. Scan them and map the colour progression.
  - For *The Incredibles* he worked "without any rendering, without any lighting, just pure color" in abstract shapes. Reviewers note that many panels use only **3–4 colours** [S-2].
- **Reading order:** left to right, top to bottom, one row per act or sequence [S] (MoMA).
- **Timing:** started once the story outline is settled. It needs the director's input [S].

**Colour-script recipe for an explainer [H, derived from the above]:**
1. Take the locked animatic and list its beats (typically 8–20 for 60–180 s).
2. Make one thumbnail per beat (about 160 × 90), using flat shapes only, 3–4 colours each, and no detail.
3. Read the row as a strip. Check that colour temperature and saturation **change with the story**, as with *Up*'s saturation dropping after Ellie dies [S-2] (https://www.slashfilm.com/503975/cool-stuff-lou-romanos-color-script-for-pixars-up/) and Wolfwalkers' cold grey town against its saturated orange-green forest [S] (https://beforesandafters.com/2020/12/16/wolfwalkers-and-the-art-of-staging-shots/).
4. Mark the 1–3 climax beats as the highest-contrast panels.
5. Only then pick the style-frame beats from the strip.

### 3.2 Value grouping (3–5 values)

- **Two families:** organise the image into a light family and a dark family. The dark family should be "very much darker than any in the light family." Arrangement matters as much as count [S] (http://gurneyjourney.blogspot.com/2018/01/how-many-values.html).
- **Three values:** Tom Lovell planned compositions in three tones (light, middle, dark) [S] (http://gurneyjourney.blogspot.com/2008/06/three-value-study.html).
- **Four values:** Loomis used white, light grey, dark grey and black, with **one tone dominant** [S] (http://gurneyjourney.blogspot.com/2012/06/loomiss-scheme-for-tonal-organization.html).
- **Four to five values:** Nathan Fowkes (DreamWorks, Disney and Blue Sky visual development) "almost never goes above about 4 or 5 values" when his paintings are converted to greyscale.
  - This is a student's observation [S-2] (https://crowlena.wordpress.com/2017/01/23/schoolism-nathan-fowkes-color-and-light-week-04/).
  - His own rule: detail must not "destroy the value structure. Clearest statement – what's in light, what's in shadow" [S-2] (https://www.keenewilson.com/page/3225/nathan-fowkes-on-color-drawing-composition-and-watercolor).
- **Shape-welding:** merge adjacent shapes of similar value into one mass (Gurney) [S].

### 3.3 Focal contrast, and keeping characters readable

- **Staging:** Bacher cites *Cinderella*: every background element and perspective line leads to the character, and "the action in every frame is clearly readable" [S-2] (https://www.parkablogs.com/content/book-review-dream-worlds-production-design-animation).
- **Detail as a lever:** "utilize plenty of detail to where you want the viewer to look, but keep things simpler the further away" [S-2] (BaM Animation via Wacom, https://community.wacom.com/en-us/how-to-draw-backgrounds/). Backgrounds should avoid "exorbitant detail" so characters can "pop" [S-2] (https://www.rmcad.edu/blog/the-art-of-background-design-in-animation/).
- **Depth recipe:**
  - Foreground: full saturation, full contrast, darkest darks.
  - Midground: slightly desaturated, mid contrast.
  - Far background: low saturation and contrast, shifting toward the sky colour.
  - Source: [S-2] (https://www.sprite-ai.art/blog/pixel-art-backgrounds). Classic atmospheric perspective.
- **Shape language as contrast:** in Wolfwalkers, Robyn's angular hood echoes the town's geometry, which makes her stand out against the curvy forest [S] (https://vfxvoice.com/cartoon-saloon-running-with-wolves-in-wolfwalkers/).

**Numbers for character-versus-background separation.** No studio publishes one; these are heuristics.
- **Measurable floor [S as a standard, H as applied here]:** WCAG 2.1 SC 1.4.11 requires **≥ 3:1** contrast for graphical objects against adjacent colours (https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html).
  - Use it as the minimum between a character's silhouette edge and the background area directly behind it.
  - Formula: (L1+0.05)/(L2+0.05), using relative luminance.
- **Value-group rule [H]:** the character and the background behind it must sit in **different value groups**. Roughly ≥ 20–25 points of CIELAB L\* apart (≥ 2 steps on a 10-step grey scale).
  - Choose light character on dark ground or dark on light, and keep that choice consistent per sequence.
- **Focal-contrast rule [H]:** the highest value contrast *and* the most saturated accent in the frame should touch the focal subject. Nowhere else should beat it.
- **Saturation rule [H]:** background saturation should be lower than the character's. Reserve the accent hue for the focal subject or the key information.

---

## 4. Kurzgesagt specifically

### 4.1 Documented facts

- **Team:** ~70 people as of Oct 2024 [S, Forbes].
  - The research team was six full-time people at one point [S] (https://medium.com/@Kurzgesagt/how-research-and-factchecking-work-at-kurzgesagt-f5b239188255).
  - Experts check every script; usually 2–3 per complex topic [S, Forbes].
- **Phases:** research → script (~12 drafts) → sketch visual metaphors per scene → illustration (vector, pixel art and infographics) → Steve's VO sets the timing → 2D flat animation with some 3D → original Epic Mountain score [S] (https://kurzgesagt.org/what-we-do?visit=videos).
- **Scale:** ~200 unique illustrations/assets per 10-min video. 2–3 illustrators for 8–12 weeks; 2–3 animators for 8–10 weeks; 1,200+ hours.
  - They keep an illustration library but **still draw most things fresh per video** so each video looks distinct [S-2] (https://10.studio/...; https://www.toolfarm.com/news/kurzgesagt/).
- **Tools:** Illustrator for assets, After Effects for animation [S] (Behance profile, https://www.behance.net/Kurzgesagt).
  - Early days: Philipp Dettmer illustrated in Illustrator and Stephan Rether animated in After Effects [S-2].
  - Artwork is split into hundreds of layers. Characters are rigged with joints, using Duik IK and Rubberhose per their Skillshare classes [S] (https://www.classcentral.com/course/skillshare-motion-graphics-with-kurzgesagt-part-1-60823).
  - Their Skillshare syllabus includes track mattes, trim paths, loop expressions and wiggle-driven secondary motion. These are animation tools that **assume clean, separated vector layers**.
- **Style:** flat and minimalistic, sometimes with 3D [S, Wikipedia]. The signature is "rounded shapes and vibrant colors" [S-2] (https://artsatmichigan.umich.edu/ink/2019/09/27/simple-bright-beautiful-the-work-of-kurzgesagt).

### 4.2 Visual analysis (not studio-stated) [H]

You can verify these by sampling frames.
- **Construction:** geometric primitives, mostly circles and rounded rectangles, with generous corner radii. **No outlines.** Form is shown by flat fills plus 1–2 shadow or highlight shapes.
- **Lighting:**
  - Each object has a base fill, one darker shadow shape on the side away from the light (often a cooler hue, not black), and a thin lighter rim or highlight shape toward the light.
  - Linear or radial gradients are used sparingly on large surfaces (sky, planets, ground planes).
  - Glows are soft radial gradients or blurred copies at low opacity behind emissive objects (stars, screens, cells, fire).
  - Light direction is consistent within a scene.
- **Environments:** stacked flat planes (foreground silhouette, midground subject plane, background gradient plus atmospheric shapes).
  - Farther planes are lower in contrast and closer to the sky hue.
  - Parallax comes from moving planes at different speeds in After Effects. This matches the "hundreds of layers" fact [S-2].
- **Detail density:** high detail and small repeated elements (bubbles, dots, particles, tiny props) cluster around the subject. Large background areas are clean gradients.
  - Dark backgrounds (space, deep blue/purple) make saturated subjects pop. Dark ground with bright, saturated subjects is their dominant value key.
- **Characters:**
  - Bean or pill bodies with minimal or no arms.
  - Dot eyes, or simple eye shapes, with **no mouth or a simple one**.
  - One body colour plus one shadow tone.
  - Readable mainly by silhouette and colour. Characters are designed to be rigged with few joints.
- **Colour:** saturated hues on a dark or mid ground, with complementary pairs (pink/cyan, orange/blue). A limited palette per scene, varied per video.

---

## 5. Asset consistency: style guides and "rules of the world"

### 5.1 What studios document

- **Rules of the world, tied to meaning** (Cartoon Saloon) [S] (https://vfxvoice.com/cartoon-saloon-running-with-wolves-in-wolfwalkers/, https://www.moviemaker.com/wolfwalkers-tomm-moore/):
  - Wolfwalkers had **three line styles**:
    - the town: uniform, woodblock-like, harsh, geometric, high contrast, colour stripped to black, red and grey;
    - the forest: sketchy pencil, curves, watercolour, saturated orange and green;
    - "wolfvision": charcoal with a very limited palette, "color only where there are scents".
  - Line style is assigned **by world or faction, not by artist taste**.
  - Moore asked every department to pass the baton toward something "that looks like it was drawn by one hand" [S].
- **A rule set at the start:** for *The Secret of Kells*, "we made a simple rule from the start: the medieval world is really flat with false perspective and lots of color."
  - Dream sequences went flatter. Danger switched to 3D.
  - Characters that started classical-Disney were **simplified to match the backgrounds** [S] (https://www.awn.com/animationworld/moore-illuminates-secret-kells).
  - Lesson: characters and environments must share one level of simplification.
- **Shape language:**
  - circles read soft and friendly;
  - squares read stable and heavy (the Walt Disney Family Museum guide: "the sense of weight and how grounded");
  - triangles read sharp, dangerous or energetic.
  - Source: [S-2] (https://binus.ac.id/bandung/dkv/2025/11/04/character-design-101-turning-simple-shapes-into-personality/).
  - Pick **one dominant shape family per character or faction**, with a second family as an accent [S-2] (https://rocketbrush.com/blog/shape-language-in-game-character-design-how-to-make-characters-readable-and-consistent).
- **Explicit stroke and corner systems** (icon systems, the closest published numeric precedent) [S]:
  - **Material Design:**
    - 2 dp stroke with 2 dp default corner radius;
    - if the stroke is ≤ 2 dp, the corner radius must be 1 dp;
    - "Don't use inconsistent corner radii";
    - consistent stroke weights and squared terminals.
    - Sources: https://m2.material.io/design/iconography/system-icons.html, https://m3.material.io/styles/icons/designing-icons
  - **GitHub Octicons:** a 1.5 px stroke at both 16 and 24 px, with a 1 px corner radius [S] (https://primer.style/octicons/design-guidelines/).
- **A system with sub-styles:** for Material You, Oddfellows built four named illustration sub-styles (Ambient, Handmade, Modern Folk, Sci-Fi) under one system [S-2] (https://m3.material.io/blog/interview-oddfellows-m3-art-style).
  - ManvsMachine for Squarespace: "a framework that allowed each of the films to have its own flavour whilst still working together as a tightly-knit set" [S-2] (https://www.itsnicethat.com/news/manvsmachine-squarespace-film-250917).
- **Restraint:** ManvsMachine says it "usually [does] a few too many CG / comp extras then strip[s] it back to the minimum so that it doesn't become gimmicky" [S] (https://www.onepointfour.co/2013/02/22/manvsmachine/).
- **Fresh art versus the library:** Kurzgesagt redraws most assets per video despite having a library [S-2]. Buck "proudly [doesn't] have a house style" and sets the look per project [S-2] (https://motionarray.com/learn/motion-design/industry-spotlight-buck/).
  - Consistency is **per project**, defined by that project's frames, not by a studio default.
- **Ghibli backgrounds and colour** [S] (https://animationobsessive.substack.com/p/what-kazuo-oga-thinks-about-when, https://animationobsessive.substack.com/p/the-artist-who-colored-ghibli, http://gurneyjourney.blogspot.com/2017/03/demo-by-kazuo-oga.html):
  - **Oga's palette:** ~21–24 poster colours. Big soft masses go in first, wet-in-wet, in a 30–60 min base-coat window, then detail last as "color spots".
  - **Backgrounds serve the layout.** They "don't express the artist's inner world."
  - **Yasuda's character colours:** 262 cel colours on *Nausicaä*, 300+ on *Castle in the Sky* and 500–600 on *Mononoke*. Each colour was tested shot by shot against how it photographed.
  - **Shadows:** coloured, never default black or grey.
  - **Avoid bright primaries:** they flatten an image; restraint builds depth.

### 5.2 Rules-of-the-world template for the skill [H, synthesised from the above]

Lock these in one `world-rules` file before any asset is drawn. Every asset is then checked against it.

1. **Shape family.** Name a primary and a secondary family per faction or object class. Set the corner radius as a ratio of object size (for example, r = 12–20% of the short side for "friendly rounded"), or fixed tiers (S/M/L). Never use ad-hoc radii.
2. **Line.**
   - Choose "no line", "one weight", or a set of named weights tied to scale. For example: 0.4% of frame height for hero objects, half that for small props.
   - Set the line colour rule: a darker shade of the fill, never pure black, unless the style is ink.
   - Lines scale *with* the object, or stay constant; pick one and keep it.
3. **Light.** One key direction per scene. Shadow = the base hue shifted toward the ambient colour, darker, and not grey. Rim or highlight on the light side only. A maximum of 1 shadow shape and 1 highlight shape per form at small sizes.
4. **Value.**
   - Set the 3–5 value groups and assign each layer (BG, MG, character, FX) to a group.
   - The character must be in a different group from the area behind it.
   - Contrast ≥ 3:1 at the silhouette edge.
5. **Palette.** 5–8 locked colours plus 1 accent. Background saturation stays below character saturation. The accent is used only on the focal subject.
6. **Texture.** One global treatment, with its opacity and scale fixed. It is not applied per asset at random.
7. **Detail-density gradient.** Detail (edge count, small shapes, texture contrast) is highest at the focal point and falls off with distance and depth. Backgrounds use big shapes and gradients.
   - Grounded in Fowkes's "don't let detail destroy the value structure", BaM's "detail where you want the viewer to look", and Oga's large-to-small working order.
8. **Simplification parity.** Characters, props and environments share one level of abstraction (the lesson of the Kells character redesign).
9. **Build rules.** Separate named layers per moving part. Pivot points are placed for rigging. Live type. Negative space is left for entrances.

### 5.3 QC checklist an AI should run on every asset and frame [H, built from the tests above]

- [ ] **Silhouette:** the asset is solid black on white, and its identity and pose still read.
- [ ] **Greyscale:** the frame is desaturated; there are ≤ 5 value groups; the subject sits in a different group from its backdrop.
- [ ] **Contrast:** the subject edge versus the adjacent background is ≥ 3:1 (WCAG formula).
- [ ] **Thumbnail:** downscaled to 160 px wide, the focal subject is identified in about 1 s.
- [ ] **Focal:** the highest contrast and the accent hue sit on the focal subject only.
- [ ] **Light:** shadows and highlights everywhere agree with the scene's key direction.
- [ ] **Rules:** corner radii, line weights and texture match the world-rules file, checked numerically where the art is SVG/vector.
- [ ] **Parity:** the asset sits at the same abstraction level as its neighbours when placed in an approved style frame.
- [ ] **Set review:** all frames and boards are viewed side by side (Oddfellows' "final design check").

---

## Source list

**Studios**
- https://kurzgesagt.org/what-we-do?visit=videos
- https://www.forbes.com/sites/danidiplacido/2024/10/24/kurzgesagt-in-a-nutshell-creator-talks-youtube-tiktok-and-optimistic-nihilism/
- https://10.studio/the-incredible-amount-of-work-behind-kurzgesagts-beautiful-animated-videos/
- https://www.classcentral.com/course/skillshare-motion-graphics-with-kurzgesagt-part-1-60823
- https://motionographer.com/2012/03/26/interview-buck-good-books-metamorphosis/
- https://motionhatch.com/098-how-giant-ant-became-a-leading-motion-design-studio-jay-grandin
- https://schoolofmotion.com/blog/jay-grandin-podcast-podcast
- https://schoolofmotion.com/blog/getting-unstuck-total-project-walkthrough (Oddfellows artists)
- https://m3.material.io/blog/interview-oddfellows-m3-art-style
- https://www.onepointfour.co/2013/02/22/manvsmachine/
- https://www.itsnicethat.com/news/manvsmachine-squarespace-film-250917
- https://www.edsurge.com/news/2018-08-16-behind-the-scenes-of-ted-ed-s-wildly-popular-youtube-channel-for-students
- https://www.forbes.com/sites/bennyhareven/2025/01/27/animation-meets-big-ideas-in-ada-a-new-ted-ed-narrative-series/
- https://vfxvoice.com/cartoon-saloon-running-with-wolves-in-wolfwalkers/
- https://www.awn.com/animationworld/moore-illuminates-secret-kells
- https://beforesandafters.com/2020/12/16/wolfwalkers-and-the-art-of-staging-shots/
- https://animationobsessive.substack.com/p/what-kazuo-oga-thinks-about-when
- https://animationobsessive.substack.com/p/the-artist-who-colored-ghibli
- http://gurneyjourney.blogspot.com/2017/03/demo-by-kazuo-oga.html
- https://www.theopennotebook.com/2020/01/07/videogram-how-a-vox-video-explains-the-science-behind-the-first-photo-of-a-black-hole/
- https://www.filmindependent.org/blog/exploring-video-essay-form-polyphonics-noah-lefevre/

**TV pipeline**
- https://www.eric-bravo.com/the-storyboard-room/the-2d-animation-pipeline
- https://makingtoons.tumblr.com/post/177946571466/how-tv-cartoons-are-made-a-mostly-simplified
- https://www.toonboom.com/a-typical-day-in-the-life-of-a-storyboard-artist

**Colour and value**
- https://www.moma.org/audio/playlist/192/2581
- https://www.moma.org/audio/playlist/192/2575
- https://hyperallergic.com/the-art-of-pixar-chronicle-books/
- https://animatedviews.com/2011/the-art-of-pixar-the-complete-color-scripts-and-select-art-from-25-years-of-animation-an-interview-with-author-amid-amidi/
- https://www.thunderchunky.co.uk/articles/pixar-colour-and-tent-poles-with-lou-romano/
- http://gurneyjourney.blogspot.com/2018/01/how-many-values.html
- http://gurneyjourney.blogspot.com/2008/06/three-value-study.html
- http://gurneyjourney.blogspot.com/2012/06/loomiss-scheme-for-tonal-organization.html
- http://gurneyjourney.blogspot.com/2019/12/plein-air-tip-grouping-tonal-values.html
- https://crowlena.wordpress.com/2017/01/23/schoolism-nathan-fowkes-color-and-light-week-04/
- https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html

**Style frames**
- https://artofstyleframe.com/blog/styleframe-design-guide/
- https://artofstyleframe.com/styleframes/

**Systems**
- https://m2.material.io/design/iconography/system-icons.html
- https://primer.style/octicons/design-guidelines/
