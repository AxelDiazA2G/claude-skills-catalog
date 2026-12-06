# Infographic design inside a narrative video: research for the `infographic-designer` skill

Scope: explanatory graphics (counters, odometers, clocks, charts, live traces, scale rulers, timelines, diagrams, blueprints, cross-sections, cutaways, loop/flow diagrams) drawn in code as SVG, frame by frame, inside a narrated story.

Legend: **[S]** = documented in the cited source. **[H]** = heuristic: our inference or a practitioner rule of thumb, not documented by the studio named. Where a studio has no public process doc, this file says so instead of inventing one.

Research date: 2026-10-21.

---

## 0. What is actually documented, per source

| Source | What is publicly documented | Gaps |
|---|---|---|
| Vox (Joss Fong) | After Effects for all motion graphics; delay the payoff image until the viewer understands why it is hard; label the reveal; pace visual changes to music; VO cannot be too clever because eyes and ears work at once. [S] https://www.theopennotebook.com/2020/01/07/videogram-how-a-vox-video-explains-the-science-behind-the-first-photo-of-a-black-hole/ | No official Vox chart style guide found. |
| Vox Atlas / Borders (Johnny Harris) | Maps built with the GEOlayers plugin for After Effects; animates lat, long, zoom, bearing, pitch. [S] https://aescripts.com/learn/post/how-johnny-harris-makes-maps . Look descriptions (paper texture, stepped 12 fps annotations, cut-out photos with stroke + shadow, paper SFX) come from third-party tutorials only. [H] https://fcpxfullaccess.com/blogs/blog/vox-johnny-harris-documentary-style-final-cut-pro | No first-party style doc. |
| Kurzgesagt | ~1,200 hours per video; ~200 panels drawn in Illustrator; animated by hand in After Effects; balance simplicity vs accuracy; experts fact-check; visual metaphors and transitions planned at sketch stage. [S] https://10.studio/the-incredible-amount-of-work-behind-kurzgesagts-beautiful-animated-videos/ . Dettmer studied communication design with a focus on infographics; style is "simple shapes". [S] https://www.forbes.com/sites/danidiplacido/2024/10/24/kurzgesagt-in-a-nutshell-creator-talks-youtube-tiktok-and-optimistic-nihilism/ | No chart rules published. |
| PolyMatter | Graphics in Affinity Designer, built from simple shapes; pick one art style and stick with it; scenes are on screen a few seconds, so do not overload, keep it simple and spaced out; separate distinct colours with white or black. [S] https://www.skillshare.com/en/classes/make-animated-youtube-videos/1143408374 | |
| TED-Ed | Animation Basics series: timing and spacing separate "a slide show" from animation; visual metaphor ties a big idea to a familiar image. [S] https://blog.ed.ted.com/2016/07/13/animation-basics-101/ | Animator guide is by email request only. |
| Wendover, Neo, Real Engineering, Primer | Real Engineering: self-taught animator, "cut-throughs" of internals described by reviewers [S, weak] https://en.wikipedia.org/wiki/Brian_McManus_(YouTuber) ; Primer: bespoke simulations built in Unity/C#, blob colours encode traits [S] https://tvtropes.org/pmwiki/pmwiki.php/WebAnimation/PrimerLearning | No published graphic rules for Wendover or Neo found. Treat any "Wendover style" rule as [H]. |
| 3Blue1Brown | Manim: animation as code, scene = construct() + play(); universal transformation (morph one object into the next) is a core pillar. [S] https://solafide.ca/blog/inside-3blue1brown-manim-animation-engine-part-1 . 3b1b docs keep axes muted (GREY_A) [S] https://3b1b.github.io/manim/getting_started/example_scenes.html | Colour-matching variables across equation and plot is widely observed but not documented. [H] |
| NYT / Reuters graphics desks | NYT graphics director Archie Tse interview exists (podcast) [S] https://simonrogers.net/2022/08/25/new-episode-inside-the-new-york-times-graphics-team/ | No public motion-graphics style guide from either desk. Rules below borrow from newsroom static guides (Economist, FT, EU guide). |
| Tufte | data-ink, chartjunk, lie factor (see §2). [S] | Tufte wrote little on animation. |
| Cairo | function restricts form; areas compare worse than lengths; motion is processed before identity. [S] https://editdesk.wordpress.com/2012/09/05/cairo/ , https://www.scribd.com/document/382018723/Functional-Art | No dedicated animation rules. |
| Research | Heer & Robertson 2007 (animated transitions), Robertson et al. 2008 (trend animation), Mayer (multimedia learning). [S] | |
| Period | Isotype rules; Brinton 1914; 1915 Joint Committee rules; Modley's US Isotype; Du Bois 1900; French's *Engineering Drawing* 1941. [S] | |

---

## 1. Integration with the world

### 1.1 Diegetic chart (drawn on an object in the scene) vs separate "screen"
- **[S]** Vox reached its scale reveal through a real-world vehicle (Google Earth sites) because a telescope "the size of the Earth" is too abstract on its own. Ground the abstraction in a place or object first. https://www.theopennotebook.com/2020/01/07/videogram-how-a-vox-video-explains-the-science-behind-the-first-photo-of-a-black-hole/
- **[S]** Rosling's 200 Countries put the chart into the physical scene (AR, presenter standing inside it) and "sometimes he would even become part of the graph". https://theconversation.com/beyond-the-data-five-important-lessons-we-can-learn-from-hans-rosling-72810
- **[S]** Mayer spatial contiguity (d = 0.79): place words next to the picture parts they describe. A chart drawn on the object it describes is spatial contiguity by construction. https://onlinelibrary.wiley.com/doi/abs/10.1111/jcal.12197
- **[H]** Default for a period story: draw the graphic on a surface that exists in the world (chalkboard, ledger page, drafting sheet, wall poster, ticker tape, gauge face, blueprint on a desk). Use a full-frame "abstract plate" only when the data has no physical home; then keep the show's paper/ground texture so it still lives in the world.
- **[H]** A diegetic surface must obey the scene's perspective only at entry/exit. Once the camera is in, square it to the lens (orthographic), because perspective distorts length comparison (Isotype rule 4, §2.8).

### 1.2 Navigation into and out of the graphic
- **[S]** Johnny Harris's maps animate lat/long/zoom/bearing/pitch and offset bearing keys so the camera "comes down and orbits". https://aescripts.com/learn/post/how-johnny-harris-makes-maps
- **[S]** 3b1b's core move is the transform: the previous object becomes the next (graph + label transformed together). https://solafide.ca/blog/inside-3blue1brown-manim-animation-engine-part-1 , https://docs.manim.community/en/stable/examples.html
- **[S]** Heer & Robertson: animate a transition only when a data dimension is shared between start and end; otherwise cut or fade. https://idl.cs.washington.edu/files/2007-AnimatedTransitions-InfoVis.pdf
- **[H]** Allowed entries: (a) push-in from scene to the surface the chart lives on; (b) match-cut on shape (a coin becomes the bar's unit, a clock face becomes the timeline's dial); (c) morph from the object to its diagram (machine to cutaway). Exit by reverse move or by the chart's final highlighted mark becoming the next scene object. Never a dashboard slide-in.
- **[H]** One push-in of 0.6-1.0 s in, one out; no orbiting around a 2D chart.

### 1.3 Matching the show's look (simplification parity)
- **[S]** PolyMatter: decide on an art style and stick with it. https://www.skillshare.com/en/classes/make-animated-youtube-videos/1143408374
- **[S]** Kurzgesagt draws most panels from scratch for a unified look rather than from a library. https://10.studio/the-incredible-amount-of-work-behind-kurzgesagts-beautiful-animated-videos/
- **[H]** Simplification parity: the graphic uses the same stroke weights, palette, corner radii, texture and type family as the illustration layer. If characters are 3-tone flat, the chart is 3-tone flat. If the world has grain, the chart has grain. A chart that is cleaner or glossier than its world reads as a pasted-in stock asset.
- **[H]** Concretely for lint: chart palette is a subset of the scene palette; stroke widths come from the scene's stroke scale; type comes from the show's type set.

### 1.4 One idea per graphic
- **[S]** Economist style guide: for simple "leader" charts emphasise one clear overall message rather than every data value. https://sa.ipaa.org.au/wp-content/uploads/2026/02/Economist-CHARTstyleguide_20170505.pdf
- **[S]** Mayer coherence (exclude extraneous material, 23/23 tests, median d = 0.86) and segmenting (d = 0.70). https://edtechuvic.ca/wp-content/uploads/sites/11/2022/09/principles-for-reducing-extraneous-processing-in-multimedia-learning-coherence-signaling-redundancy-spatial-contiguity-and-temporal-contiguity-principles.pdf
- **[S]** Cairo: a good graphic is "like an onion" with layers. In video, layers become sequential beats, not simultaneous clutter. https://editdesk.wordpress.com/2012/09/05/cairo/ (layer idea [S]; video sequencing [H])
- **[H]** Every graphic has a written one-sentence takeaway ("Output tripled in four years") before it is designed. If the takeaway needs "and", split into two graphics.

---

## 2. Design rules

### 2.1 Data-ink and chartjunk
- **[S]** Tufte: data-ink = "the non-erasable core of a graphic"; maximise data-ink ratio; erase non-data-ink; erase redundant data-ink; revise and edit. Chartjunk = ink that tells nothing new. https://faculty.cc.gatech.edu/~stasko/7450/16/Notes/tufte.pdf
- **[S]** Chartjunk has critics (Bateman et al.: embellished charts were remembered better). https://arxiv.org/pdf/2009.02634 . **[H]** Reconcile: embellishment is allowed when it *is* the world (the ledger, the gauge bezel), never when it is decoration on the data marks (gradients, bevels, shadows on bars).
- **[S]** 1915 Joint Committee rule 9: no more coordinate lines than needed to guide the eye; rule 10: curves sharply distinguished from ruling. https://infowetrust.com/project/1915-standards

### 2.2 Direct labelling, not legends
- **[S]** EU Data Visualisation Guide: legends force back-and-forth reading and fail for colour-blind viewers and greyscale. https://data.europa.eu/apps/data-visualisation-guide/direct-labelling
- **[S]** Economist: label inline, numbers on or near marks. https://sa.ipaa.org.au/wp-content/uploads/2026/02/Economist-CHARTstyleguide_20170505.pdf
- **[H]** In video, a legend is worse than on paper: the viewer cannot pause. Legend count in a lint = 0.

### 2.3 One highlighted series plus muted context
- **[S]** Economist: primary series in full Econ red (#E3120B), supporting in light tints or greys; grey for "other". FT uses a beige-grey for unhighlighted data on its pink ground. https://www.datawrapper.de/blog/colors-for-data-vis-style-guides
- **[S]** EU guide: striking colour for the important marks, grey for context and for axes and gridlines. https://data.europa.eu/apps/data-visualisation-guide/visual-hierarchy-colour
- **[S]** Mayer signalling (d = 0.46): highlight the essential. https://onlinelibrary.wiley.com/doi/abs/10.1111/jcal.12197
- **[S]** 3b1b keeps axes GREY_A so content stands out. https://3b1b.github.io/manim/getting_started/example_scenes.html
- **[H]** Context grey is a desaturated tint of the scene ground (period: warm grey on cream), not neutral #999.

### 2.4 Honest axes and scale
- **[S]** Bars and columns must start at zero (length encodes value). Datawrapper blocks non-zero bar baselines. https://academy.datawrapper.de/article/326-why-our-column-and-bar-charts-start-at-zero
- **[S]** Lines may be truncated; show zero if data comes close; Datawrapper shows zero by default when lines fill ≥ 50% of chart height. https://www.datawrapper.de/blog/line-charts , https://twitter.com/Datawrapper/status/1273148888044666886
- **[S]** Rate-of-change line charts still need zero (Skelton). http://www.chadskelton.com/2018/06/bar-charts-should-always-start-at-zero.html
- **[S]** 1915 rules 3-5: include zero; if it can't appear, mark the break with a horizontal break; make zero lines stand out. Rule 2: linear magnitudes over areas/volumes. Rule 6: emphasise the 100% line. https://infowetrust.com/project/1915-standards
- **[S]** Brinton 1939: a wavy/jagged baseline signals an omitted zero. https://infowetrust.com/project/baseline
- **[S]** Tufte lie factor = effect shown / effect in data; outside 0.95-1.05 is substantial distortion. https://faculty.cc.gatech.edu/~stasko/7450/16/Notes/tufte.pdf
- **[S]** Cairo: the brain is bad at comparing areas, so bubbles compare worse than bars. https://editdesk.wordpress.com/2012/09/05/cairo/
- **[H]** Time compression note: whenever animation time is not proportional to historical time (a year per second, then a decade per second), show a visible rate label ("1 s = 1 year") or a year counter, and change it on screen when the rate changes. Uneven time axes must show a break mark.
- **[H]** Scale rulers: a scale bar always carries its unit and a familiar reference object (person, ship, city block) drawn at the same scale.

### 2.5 Annotate the key moment
- **[S]** Rosling: narrate the axes, then the data, then call out the moment. https://videohighlight.com/v/jbkSRLYSojo
- **[S]** Practitioner storyboard: state metric → starting value → animate trend → highlight inflection → plain-language takeaway; "give each turning point a reading pause". https://hera.video/blog/turn-spreadsheets-into-animated-chart-videos , https://animcharts.com/ (practitioner, weak)
- **[H]** Exactly one annotation per beat: a short leader line + 2-5 word label at the event (e.g. "Pearl Harbor, Dec 1941"). Annotation appears on the narration word that names it.

### 2.6 Big readable numbers
- **[S]** UK delivery spec (DPP / ITV): burnt-in text ≥ 40 HD lines tall (from 20 SD lines), ≥ 80 UHD lines. https://assets.ctfassets.net/870j9u9p7ed7/1Ak1l7Epk3lRnH1mN4fYYq/e1727c48a973dde74babb8e4854103a6/ITV_LIVE_PROGRAMME_DELIVERY_SPECIFICATION_VERSION_6.5_NOVEMBER_2023.pdf
- **[S]** BBC subtitles: line height ≈ 8% of active height (≈ 86 px at 1080). https://bbc.github.io/gaad/how_big_should_subtitles_be/index.html
- **[S]** Text safe area 90% width/height (UK convention, SD table; HD ≈ 1728×972 by percentage [H]). https://imago.org/wp-content/uploads/2013/08/images_technical_guide_lines.pdf
- **[H]** Hero number (the takeaway value) ≥ 120 px cap height at 1080p; supporting labels ≥ 40 px; nothing below 32 px ever (mobile viewing).

### 2.7 Units
- **[S]** 1915 rule 17: title as clear and complete as possible. https://infowetrust.com/project/1915-standards
- **[H]** Every number on screen carries its unit or currency and, for money, its year ("$1.2 bn (1940 $)"). Axis has one unit label, not per tick. Use the period's unit (tons, bushels, short tons, mph) and convert only in a note.

### 2.8 Isotype rules (counting with repeated icons)
- **[S]** First rule: more quantity = more same-size symbols, never a bigger symbol; scaling misleads ("what is compared, height or area?"). https://en.wikipedia.org/wiki/Isotype_(picture_language) , https://isotyperevisited.org/Isotype_representing_social_facts_pictorially.pdf
- **[S]** SEP list (after Müller): symbols self-evident; independent of colour; no perspective; combinable; one symbol = a fixed number of things; read top-left to bottom-right; combinations can tell a story. https://plato.stanford.edu/entries/neurath/visual-education.html
- **[S]** All icons in a chart have the same height, width and visual weight; a key states "one sign = N". https://www.vice.com/en/article/isotype-the-proto-infographic-you-probably-didnt-know-existed-5886b6eb02fa7c45515ce9ae/
- **[S]** Source text: Neurath, *International Picture Language* (1936), scan: https://archive.org/details/internationalpic00neur
- **[S]** In the US, Rudolf Modley's Pictorial Statistics Inc. (1934) and Pictograph Corporation (1940) adapted Isotype for New Deal agencies; *How to Use Pictorial Statistics* (1937). This is the authentic American 1930s-40s pictograph look. https://isotype.univie.ac.at/wp-content/uploads/2022/12/2021-americanzation-modley.pdf
- **[H]** Partial quantities: cut the final icon vertically at the fraction (common Isotype practice, not confirmed in the sources found). Max ~10-12 icons per row; group in 5s for counting.
- **[H]** Animation: icons stamp in one at a time or a row at a time; the count is the data, so the stamping rhythm can be the motion (motion that encodes data).

### 2.9 Period styles (for the 1940 setting)
- **[S]** Du Bois 1900 (63 hand-drawn plates): clean lines, bright colour, sparse style; mostly bar charts (31), maps (9), circular (7), colour blocks (7), lines (3); red/green/black recurring. https://www.hagley.org/librarynews/du-bois-infographics-expose-american-%E2%80%9Ccolor-line%E2%80%9D-1900-paris-fair , https://cartographicperspectives.org/index.php/journal/article/download/1555/1753?inline=1
- **[S]** Brinton 1914 rules: horizontal scale figures at bottom, vertical at left; include numerical data; curves much broader than ruling; zero line broad. https://archive.org/details/graphicmethodsfo00brinrich
- **[H]** 1940 house look: cream/buff ground, black ink, one or two flat spot colours (red, ochre or blue-black), hand-lettered or Futura/Gill-style sans, no gradients, no drop shadows, no glow, no rounded UI cards.

---

## 3. Animation

### 3.1 Build order
- **[S]** Rosling explains the axes first, then plays the data. https://videohighlight.com/v/jbkSRLYSojo
- **[S]** Manim conventional order: title → axes (Create) → curve (Create, run_time ~2 s) → dots → value labels; graph and label transform together. https://docs.manim.community/en/stable/examples.html , https://gilberttanner.com/blog/creating-math-animations-in-python-with-manim/
- **[S]** Heer & Robertson: stage complex transitions so one thing changes at a time; for axis rescale, old labels fade out then new fade in. https://idl.cs.washington.edu/files/2007-AnimatedTransitions-InfoVis.pdf
- **[H]** Canonical order: frame/surface (0.3 s) → axes + unit labels (0.4-0.6 s) → context series in grey (0.5 s) → hero series draw-on (1-3 s, timed to VO) → annotation (0.3 s) → hold → exit.

### 3.2 Draw-on lines
- **[S]** Manim `Create`/`ShowCreation` = stroke draw-on along the path. https://3b1b.github.io/manim/getting_started/example_scenes.html
- **[H]** For SVG: animate stroke-dashoffset by path length; the leading point carries a dot and live value label so the line "writes" the data. Draw-on speed is constant in the x (time) domain, not in arc length, so a steep jump doesn't slow the clock.
- **[H]** Live traces (seismograph, oscilloscope, ticker): pen fixed, paper scrolls; history is kept, not erased.

### 3.3 Counting numbers and odometers
- **[S]** Use tabular figures (`tnum`) and fixed-width digit slots so counters don't jitter; odometer = each digit a 0-9 strip translated vertically, columns rolling at 10:1 rates; zero-pad to the widest value. https://animationpatterns.art/animations/number-counter-odometer-transition/ , https://codefronts.com/motion/css-number-counter-animations/pure-css-odometer-rolling-digit-counter/
- **[H]** Mechanical odometer truth: lower wheel rolls continuously; a higher wheel only turns during the last 10% of the lower wheel's 9→0 (carry). Interpolating every digit continuously looks digital, not mechanical.
- **[H]** Count-up ease: ease-out (fast then settle) so the final value is readable for ≥ 1 s before anything else moves. Land on the exact narrated number on the narrated word. Never count through more than ~3 s.
- **[H]** In SVG frame-by-frame: render digits from a fixed glyph table to avoid font metric drift; quantise displayed value to the precision that will be shown at rest (no flickering decimals).

### 3.4 Time a viewer needs per graphic
- **[S]** Netflix English: ≤ 20 characters/s for adults, min ⅚ s, max 7 s per subtitle event. https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide
- **[S]** Heer & Robertson: transitions ~1 s ("as long as needed, but no longer"). https://idl.cs.washington.edu/files/2007-AnimatedTransitions-InfoVis.pdf
- **[S]** PolyMatter: scenes are on screen for a few seconds, so keep each simple. https://www.skillshare.com/en/classes/make-animated-youtube-videos/1143408374
- **[H]** Hold formula: hold_s ≥ max(1.5, on-screen characters / 15) + 0.5 s per data mark the viewer must compare, after the last element lands. Hero number: ≥ 1.0 s still after it lands.

### 3.5 Sync to the narration word
- **[S]** Mayer temporal contiguity (d = 1.30, the largest effect in the set): narration and corresponding animation simultaneous. https://onlinelibrary.wiley.com/doi/abs/10.1111/jcal.12197
- **[S]** Mayer redundancy (d = 0.87): graphics + narration beat graphics + narration + the same text on screen. Don't put the VO sentence on screen. Same source.
- **[S]** Vox paced visual changes to the music; Fong: VO must not be too clever because viewers take in so much at once. https://www.theopennotebook.com/2020/01/07/videogram-how-a-vox-video-explains-the-science-behind-the-first-photo-of-a-black-hole/
- **[H]** Use word-level timestamps: a mark's arrival frame is the stressed syllable of the word that names it (allow −3 to +2 frames at 30 fps; visual slightly early reads as "on").

### 3.6 Showing change over time
- **[S]** Robertson et al. 2008: trend animation is fastest and most fun for presentation but causes many errors; static traces / small multiples are more accurate. https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tvcg2008-trendvis.pdf
- **[H]** Therefore: when animating change, leave a trail (the past stays drawn, faded) so the end state is a static, comparable picture. End every time animation on a held static frame.
- **[S]** 1915 rule 7: partial periods: don't emphasise first/last points as if they were true starts. https://infowetrust.com/project/1915-standards

### 3.7 The cost of motion that doesn't encode data
- **[S]** Cairo: we process the position and identity of a moving object before anything else, so motion steals attention first. https://www.scribd.com/document/382018723/Functional-Art
- **[S]** Heer & Robertson congruence: keep the graphic valid during transitions; inappropriate transitions can induce misreadings. https://idl.cs.washington.edu/files/2007-AnimatedTransitions-InfoVis.pdf
- **[S]** Practitioner: each motion beat has a job (reveal, compare, emphasise, transition, close); don't animate every number with the same intensity. https://hera.video/blog/animated-infographic-video-generator-data-storytelling (weak)
- **[H]** Rule: while data marks are being read, nothing else moves (no idle bob, no camera drift > 2% scale, no looping background). Decorative motion budget = 0 during a hold.

---

## 4. The "stock infographic" trap and the professional fixes

| Trap | Why it fails | Fix | Tag |
|---|---|---|---|
| Gradient/bevel bars, glossy fills | non-data ink; breaks simplification parity | flat fill from scene palette | [S] Tufte data-ink; [H] parity |
| 3D pie / 3D bars | perspective distorts length/area; lie factor | 2D bars from zero, or Isotype rows | [S] Isotype no perspective; Cairo areas |
| Scaled icons (big coin = more money) | area vs height ambiguity | repeat same-size icons | [S] Isotype first rule |
| Icons everywhere | clutter, coherence | icons only where they *are* the unit | [S] Mayer coherence |
| Too many numbers | reading time exceeds hold | one hero number, rest grey or cut | [S] Economist leader charts |
| Legends | eye ping-pong; can't pause video | direct labels | [S] EU guide |
| Rainbow series | no hierarchy | one accent + grey context | [S] Economist, EU guide |
| Truncated bar baselines | lie factor | zero baseline / break mark | [S] Datawrapper, 1915 rules |
| Glossy UI dashboard / HUD in a 1940 story | anachronism; reads as stock | period surface: ledger, drafting sheet, poster, gauge, ticker tape | [H] |
| Bouncy pop-ins, spin, particles | motion not encoding data | draw-on, stamp, count; ease-out | [S] Cairo, Heer; [H] |
| VO sentence typed on screen | redundancy | keyword only or nothing | [S] Mayer redundancy |
| Chart without source/unit | trust | unit on axis; source line ≥ 32 px | [H]; source-with-chart advice [S weak] https://animcharts.com/ |

---

## 5. Cross-sections, cutaways, blueprints

### 5.1 Drafting conventions (documented, modern ASME Y14.2 descendants of the 1930s-40s ASA standards)
- **[S]** Section lines: thin, usually 45°, evenly spaced; adjacent parts hatched in opposite directions, further parts at other angles. Material symbols exist (cast iron = general-purpose diagonal; steel, brass/bronze, etc. have distinct patterns). https://www.globalspec.com/reference/68262/203279/standards-for-drawings , https://engineeringtechnology.org/engineering-graphics/line-conventions-and-lettering/
- **[S]** Phantom lines: one long, two short dashes, long dash at each end; for alternate positions, repeated detail, absent adjacent parts. https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/NASA%20GSFC-X-673-64-1F.pdf
- **[S]** Dimension lines end in arrowheads at both ends; arrowhead length:width ≈ 3:1; thick lines 2× thin (0.6 / 0.3 mm). https://netray.co/tools/engineering-drawing-line-types-reference , https://engineeringtechnology.org/engineering-graphics/line-conventions-and-lettering/
- **[S]** Lettering: single-stroke Gothic, vertical uppercase, industry standard; a US lettering standard dates to 1935 (ASA). https://www.isbe.net/CTEDocuments/TEE-600006.pdf
- **[S]** Period reference: Thomas E. French, *Engineering Drawing*, 6th ed. 1941 (McGraw-Hill; used by the War Department as EM 961 in 1944). Full scans: https://archive.org/details/in.ernet.dli.2015.74098 , https://en.wikipedia.org/wiki/Engineering_Drawing_(book)
- **[H]** The 1940s US drafting standard was ASA Z14.1 (Drawings and Drafting Room Practice, 1935/1946); Y14 numbering came later. Not confirmed in sources found; verify in French 1941 before claiming on screen.

### 5.2 Cutaways and exploded views
- **[S]** Li, Ritter, Agrawala, Curless, Salesin 2007, "Interactive Cutaway Illustrations of Complex 3D Models" (SIGGRAPH) formalises traditional technical-illustration cutaway conventions. https://www.semanticscholar.org/paper/Automated-generation-of-interactive-3D-exploded-Li-Agrawala/886ecfd186b5b7ed9fbdb4b563ff62f65efb3747 . Cut types (box/wedge cuts, tube cuts for cylinders, window cuts for shells), insetting and ghosting are from memory of the paper. [H, verify]
- **[S]** Li et al. 2008 exploded views: parts separate along explosion directions per an explosion graph; can be combined with contextual cutaways. https://www.wilmotli.com/pubs/li08exview3D.pdf
- **[S]** Agrawala et al. 2003 assembly instructions: planning and presentation decided together; guidelines show how parts attach. https://graphics.stanford.edu/papers/assembly_instructions/assembly.pdf
- **[H]** In motion: explode along assembly axes in the reverse of assembly order, 1 part group per beat; draw thin guide/phantom lines from each part to its seat; cut faces get hatching the instant the cut opens; uncut context ghosts to 20-35% opacity in the ground colour.

### 5.3 Blueprint vs drawing look for 1940
- **[H]** A 1940 "blueprint" proper is the cyanotype copy: white lines on Prussian blue, slightly soft, paper texture and fold marks. The original is black ink on buff tracing cloth/linen. Pick one per scene; don't mix blue-white and black-on-cream in one shot. Title block in the lower right, single-stroke Gothic caps, scale note ("SCALE 1/4\" = 1'-0\""), drawing number. (Title-block placement and scale note are standard practice; verify against French 1941.) [H]
- **[H]** Animation: lines are "inked" in drafting order: centre lines → visible outlines → hidden lines → section hatching → dimensions → lettering. Ruled lines draw at constant speed (a pen along a T-square), arcs via compass sweep.

### 5.4 Loop and flow diagrams
- **[S]** 1915 rule 1 / Isotype rule 8: arrangement proceeds left to right / top-left to bottom-right. https://infowetrust.com/project/1915-standards , https://plato.stanford.edu/entries/neurath/visual-education.html
- **[H]** Flow animates as a travelling dash or token along the path at a speed proportional to the quantity (if speed encodes nothing, keep it constant and slow). Loops run clockwise; one loop at a time is lit; maximum 5-7 nodes per diagram.

---

## 6. Measurable checks for a lint (1920×1080, 30 fps)

Each check lists threshold, tag and basis.

| ID | Check | Threshold | Tag / basis |
|---|---|---|---|
| L1 | Min text cap/x height on screen | any text ≥ 40 px line height; fail < 32 px | [S] DPP/ITV 40 HD lines; [H] 32 floor |
| L2 | Hero number size | ≥ 120 px cap height | [H] (≥ 1.4× BBC 86 px subtitle line) |
| L3 | Safe area | all text inside 5% inset (≈ 96 px L/R, 54 px T/B) | [S] 90% text safe |
| L4 | Series count | ≤ 1 highlighted + ≤ 4 context (≤ 5 total lines/bar groups) | [H]; highlight rule [S] Economist |
| L5 | Highlight count | exactly 1 accent-coloured data series/mark group per beat | [S] Economist/EU signalling; [H] count |
| L6 | Label count | ≤ 6 text labels visible at once (excl. axis ticks); ≤ 6 ticks per axis | [H]; [S] 1915 rule 9 (min ruling) |
| L7 | Legends | 0 | [S] EU direct-labelling |
| L8 | Bar/column baseline | must be 0; fail otherwise | [S] Datawrapper, 1915 rule 3 |
| L9 | Line baseline | if min(data) ≤ 50% of axis span from 0, include 0, else require break glyph | [S] Datawrapper 50% default; 1915 rule 4 |
| L10 | Lie factor | 0.95 ≤ (graphic effect / data effect) ≤ 1.05, computed from rendered geometry | [S] Tufte |
| L11 | Area encoding | flag circles/icons scaled by value; require repeat-count (Isotype) | [S] Isotype, Cairo |
| L12 | Perspective | no skew/3D on data marks while held | [S] Isotype rule 4 |
| L13 | Units | every numeric label has a unit/currency token or the axis does | [H] |
| L14 | Time compression | if time axis is animated non-uniformly, a rate or year counter is visible | [H] |
| L15 | Reading time | hold after last element lands ≥ max(1.5 s, chars/15) + 0.5 s × comparisons | [H] from [S] Netflix 20 cps |
| L16 | Transition length | data transitions 0.5-1.2 s; staged if > 1 attribute changes | [S] Heer & Robertson |
| L17 | VO sync | each data mark's land frame within −3/+2 frames of its keyword timestamp | [H]; [S] Mayer temporal contiguity |
| L18 | Redundancy | on-screen text shares < 50% words with the concurrent VO sentence | [H] from [S] Mayer redundancy |
| L19 | Idle motion during hold | 0 px non-data movement (> 1 px/frame) during hold | [H] from [S] Cairo |
| L20 | Counter stability | digits use tabular glyphs; bounding box width constant across frames | [S] tnum guidance |
| L21 | Count duration | count-up ≤ 3 s; final value static ≥ 1 s | [H] |
| L22 | Palette parity | all chart colours ∈ scene palette; no gradient fills on data marks | [H] parity; [S] Tufte |
| L23 | Context contrast | context marks ≤ 40% of the accent's contrast against ground (ΔL) | [H] |
| L24 | Ideas per graphic | 1 takeaway sentence in spec, no "and" | [H]; [S] Mayer coherence |
| L25 | Period anachronism (1940) | ban: glow, drop shadow, glassmorphism, rounded-card UI, neon, donut charts | [H] |
| L26 | Hatching | cut faces hatched at 45° (adjacent parts opposite), hatch stroke ≤ ½ outline stroke | [S] ASME Y14.2 lineage |

---

## Sources (all URLs cited above)
- https://www.theopennotebook.com/2020/01/07/videogram-how-a-vox-video-explains-the-science-behind-the-first-photo-of-a-black-hole/
- https://aescripts.com/learn/post/how-johnny-harris-makes-maps
- https://fcpxfullaccess.com/blogs/blog/vox-johnny-harris-documentary-style-final-cut-pro
- https://10.studio/the-incredible-amount-of-work-behind-kurzgesagts-beautiful-animated-videos/
- https://www.forbes.com/sites/danidiplacido/2024/10/24/kurzgesagt-in-a-nutshell-creator-talks-youtube-tiktok-and-optimistic-nihilism/
- https://www.skillshare.com/en/classes/make-animated-youtube-videos/1143408374
- https://blog.ed.ted.com/2016/07/13/animation-basics-101/
- https://en.wikipedia.org/wiki/Brian_McManus_(YouTuber)
- https://tvtropes.org/pmwiki/pmwiki.php/WebAnimation/PrimerLearning
- https://solafide.ca/blog/inside-3blue1brown-manim-animation-engine-part-1
- https://3b1b.github.io/manim/getting_started/example_scenes.html
- https://docs.manim.community/en/stable/examples.html
- https://simonrogers.net/2022/08/25/new-episode-inside-the-new-york-times-graphics-team/
- https://faculty.cc.gatech.edu/~stasko/7450/16/Notes/tufte.pdf
- https://arxiv.org/pdf/2009.02634
- https://editdesk.wordpress.com/2012/09/05/cairo/
- https://www.scribd.com/document/382018723/Functional-Art
- https://idl.cs.washington.edu/files/2007-AnimatedTransitions-InfoVis.pdf
- https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tvcg2008-trendvis.pdf
- https://onlinelibrary.wiley.com/doi/abs/10.1111/jcal.12197
- https://edtechuvic.ca/wp-content/uploads/sites/11/2022/09/principles-for-reducing-extraneous-processing-in-multimedia-learning-coherence-signaling-redundancy-spatial-contiguity-and-temporal-contiguity-principles.pdf
- https://sa.ipaa.org.au/wp-content/uploads/2026/02/Economist-CHARTstyleguide_20170505.pdf
- https://www.datawrapper.de/blog/colors-for-data-vis-style-guides
- https://data.europa.eu/apps/data-visualisation-guide/direct-labelling
- https://data.europa.eu/apps/data-visualisation-guide/visual-hierarchy-colour
- https://academy.datawrapper.de/article/326-why-our-column-and-bar-charts-start-at-zero
- https://www.datawrapper.de/blog/line-charts
- http://www.chadskelton.com/2018/06/bar-charts-should-always-start-at-zero.html
- https://infowetrust.com/project/1915-standards
- https://infowetrust.com/project/baseline
- https://archive.org/details/graphicmethodsfo00brinrich
- https://en.wikipedia.org/wiki/Isotype_(picture_language)
- https://isotyperevisited.org/Isotype_representing_social_facts_pictorially.pdf
- https://plato.stanford.edu/entries/neurath/visual-education.html
- https://archive.org/details/internationalpic00neur
- https://isotype.univie.ac.at/wp-content/uploads/2022/12/2021-americanzation-modley.pdf
- https://www.hagley.org/librarynews/du-bois-infographics-expose-american-%E2%80%9Ccolor-line%E2%80%9D-1900-paris-fair
- https://cartographicperspectives.org/index.php/journal/article/download/1555/1753?inline=1
- https://videohighlight.com/v/jbkSRLYSojo
- https://theconversation.com/beyond-the-data-five-important-lessons-we-can-learn-from-hans-rosling-72810
- https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide
- https://bbc.github.io/gaad/how_big_should_subtitles_be/index.html
- https://assets.ctfassets.net/870j9u9p7ed7/1Ak1l7Epk3lRnH1mN4fYYq/e1727c48a973dde74babb8e4854103a6/ITV_LIVE_PROGRAMME_DELIVERY_SPECIFICATION_VERSION_6.5_NOVEMBER_2023.pdf
- https://imago.org/wp-content/uploads/2013/08/images_technical_guide_lines.pdf
- https://animationpatterns.art/animations/number-counter-odometer-transition/
- https://codefronts.com/motion/css-number-counter-animations/pure-css-odometer-rolling-digit-counter/
- https://hera.video/blog/turn-spreadsheets-into-animated-chart-videos
- https://animcharts.com/
- https://www.globalspec.com/reference/68262/203279/standards-for-drawings
- https://engineeringtechnology.org/engineering-graphics/line-conventions-and-lettering/
- https://netray.co/tools/engineering-drawing-line-types-reference
- https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/NASA%20GSFC-X-673-64-1F.pdf
- https://www.isbe.net/CTEDocuments/TEE-600006.pdf
- https://archive.org/details/in.ernet.dli.2015.74098
- https://en.wikipedia.org/wiki/Engineering_Drawing_(book)
- https://www.wilmotli.com/pubs/li08exview3D.pdf
- https://graphics.stanford.edu/papers/assembly_instructions/assembly.pdf
