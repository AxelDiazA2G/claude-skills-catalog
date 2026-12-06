# Environment design for 2D / flat-vector animation: grounded practice

Research for a skill that stops careless backgrounds (gradient sky + ellipse clouds + triangle trees + flat water).
Compiled 2026-10-21.

**Labels**
- **[S]** = documented: a primary or authoritative source says it (studio staff, production documents, the artist in their own words, government/archive records, physics).
- **[S-photo]** = my direct reading of a cited archival photograph (documented evidence, but my interpretation).
- **[H]** = industry heuristic: common teaching practice or my synthesis. Use it as a default, not as law.
- **[calc]** = computed by me from cited coordinates/astronomy; reproducible.

Where the web had no hard numbers (parallax ratios, per-plane value shifts), that is stated and the numbers given are labelled [H].

---

## 0. The single most useful source

**Hanna-Barbera "Layout Notes" (Charles Grosvenor, compiled from Iwao Takamoto, Bob Singer and others)**: a TV-production layout manual. http://www.animationmeat.com/pdf/televisionanimation/HB_LayoutNotes.pdf. Many rules below come from it. It describes the layout artist as set decorator, choreographer and director of photography all at once [S].

---

## 1. Layout

### 1.1 Depth planes: how many
- [S] Disney's 1937 multiplane camera could shoot up to 7 levels of artwork, each at a different distance from the lens. https://en.wikipedia.org/wiki/Multiplane_camera
- [S] TV practice works with fewer, named levels: **BG** (background), **OL** (overlay: painted on a cel *above* all animation), **OL/UL** (overlay-underlay: above some animation levels, below others) and **UL** (underlay: always between the BG and all animation, used for large objects the BG pans behind). H&B Layout Notes pp. 14–16.
- [H] For game/digital parallax, 3–4 layers are usually enough to sell depth. https://lumitree.art/blog/parallax-effect
- [H] **Recommended default for our renderer: 5 planes.**
  1. **FG overlay**: dark, low-detail framing silhouettes (foliage, a railing, rock). Often cropped by the frame edge.
  2. **Action plane**: where the character or subject sits. It has the highest contrast and detail.
  3. **Midground**: the setting itself, such as the shoreline, bluffs and bridge piers.
  4. **Far BG**: distant ridges or the mountain, heavily hazed.
  5. **Sky**: a gradient plus clouds that are layers in their own right, not decals.

### 1.2 Parallax speeds and ratios
- [S] The rule is that the further a plane is from the camera, the slower it moves. Multiplane camera and parallax-scrolling history: https://en.wikipedia.org/wiki/Multiplane_camera, https://en.wikipedia.org/wiki/Parallax_scrolling
- [S, geometry] For a camera that trucks (moves sideways), on-screen speed ∝ 1 / distance. Relative to the action plane at distance d₀, a plane at distance d moves at factor **d₀/d**. Planes nearer than the action plane get factors above 1. This follows from perspective projection; the Wikipedia parallax article above covers the principle. A pure **pan** (rotation) moves all planes at the same speed, so rotations give no parallax. That is why a "pan" with layered parallax is really a truck.
- [S] Game convention: background layers use scale factors from 0 to 1, and foreground layers are above 1 (or negative in some engines). https://www.gamedev.net/forums/topic/645183-how-big-do-multiplane-parallax-layers-need-to-be/
- [H] One digital source offers example factors of 0.2× for the back layer and 1.8× for the front layer. https://lumitree.art/blog/parallax-effect
- [H] **Defaults** (action plane = 1.0): FG overlay **1.4–2.0**, midground **0.5–0.7**, far BG **0.15–0.3**, mountain/sky **0–0.05**. Derive these from invented depths using d₀/d instead of picking them by eye, so the ratios stay mutually consistent.
- [S] **Strobing:** evenly spaced verticals such as fence posts, **suspender cables** and lamp posts can appear to "back up" during pans. The fix is to stagger the verticals or angle one occasionally. H&B Layout Notes p. 31. This matters directly for the bridge's 50-ft suspender spacing, so check pan speed against the spacing.
- [S] Do not put the sun, the moon or lettering in a *repeat* pan, because the repetition gives the cheat away. H&B p. 24.

### 1.3 Leading lines
- [S] Props and the angle of the set should accentuate the action. A wall parallel to the picture plane with centred characters looks "extremely flat". Angling the wall and moving the characters slightly off centre immediately adds depth. H&B pp. 12–13 (Figs 16–18).
- [H] Bridge scenes come with leading lines built in: the main-cable catenary, the deck edge, the curb, the centre line and the row of lamps. Point at least one of them at the focal point. Never let them all run parallel to the frame edges.
- [S] Earle described the Sleeping Beauty forest as straight, tall, perpendicular lines like Gothic cathedrals. In other words, line direction was a deliberate design choice for the whole film. https://charleneperuchi.substack.com/p/eyvind-earle-the-artist-who-made-sleeping-beauty-a-visual-masterpiece

### 1.4 Framing the character (staging area, negative space)
- [S] Play the action against a **clear spot of the BG** so that it reads. H&B p. 12.
- [S] The layout artist gives the BG painter a quick blue sketch of the figures. It sets the scale and marks the acting area, which the painter keeps **simply painted and free of obstructing props**. H&B p. 24.
- [S] Design the BG with the character in mind. If the character cannot fit or is blocked by objects, change the layout. https://www.awn.com/animationworld/animation-layout-element-placement
- [S] Noble designed every frame to support the action and avoided clutter that would get in the way of a gag. https://www.harrymccracken.com/noble.htm
- [S] Oddfellows: the Material You illustrations were mostly backgrounds, so they were kept understated and avoided hard contrasts. https://m3.material.io/blog/interview-oddfellows-m3-art-style
- [H] Leave lead room in the direction the subject faces or moves. https://gugu.style/en/blog/storyboard-beginner-tutorial

### 1.5 Tangents to avoid
- [S] Tangents destroy the illusion of depth. H&B p. 13 (Fig 19). https://www.animationmeat.com/pdf/televisionanimation/HB_LayoutNotes.pdf
- [S] Fielding tangents: a character walking along the TV cut-off line. Use a walk line well inside the frame, typically the 8-field line. H&B p. 13.
- [S] The flagpole-out-of-the-head problem, and lines that run on from the BG into the character and merge into one. https://www.awn.com/animationworld/animation-layout-element-placement
- [S] Common tangents: a head or feet touching the frame edge, the horizon lining up with the edges of objects, a door or window lining up with other objects. Fixes are a halo gap around the character, no crops at joints, and overlapping shapes. https://storyboardart.org/storyboard-tutorials/composition-for-storyboards/
- [S] Shared tangents remove depth information. Even flat-style work needs overlap. http://willfinn.blogspot.com/2010/04/art-school-101-tangents.html
- [H] **Checklist for automated QA:**
  - The horizon must not touch a tower top, deck edge or lamp head.
  - The cable catenary's low point must not kiss the deck edge in silhouette.
  - Hill ridgelines must not run exactly parallel to the cable.
  - Two silhouettes must not share an edge: either overlap them clearly (≥ ~8 % of the smaller shape) or separate them clearly.
  - Nothing should graze the frame edge within ~2 % of frame width.
  - Shapes in a row (lamps, trees, peaks) must not have equal spacing or equal height. This is "twinning", listed as a staging fault at https://floobynooby.blogspot.com/2011/01/lines-of-action-mickeys-christmas-carol.html

### 1.6 Horizon placement
- [S] The rule of thirds exists partly to stop a horizon from cutting the picture in half. https://en.wikipedia.org/wiki/Rule_of_thirds
- [S] Architectural renders: eye-level views often put the horizon on the bottom third, with the camera at about 6 ft for a human viewpoint. https://architizer.com/blog/practice/tools/the-art-of-rendering-perspectives/
- [H] Placing the horizon on the lower third emphasises sky; the upper third emphasises ground. Do not let the horizon cut through the subject's eyes or neck. https://schoolofmotion.com/blog/better-moodboards-storyboards
- [S] Perspective must be workable, whether realistic or cheated, and must fit the show's framework. Painters cannot fix bad perspective. H&B p. 23.
- [H] The horizon is at camera height. A figure standing on the same ground plane as the camera has their eyes on the horizon at every distance. Use this to check scale (see §5).

---

## 2. Value and colour

### 2.1 Atmospheric perspective
- [S] With distance: contrast drops across all detail sizes (unlike blur, which only removes fine detail), saturation drops, and hue shifts toward the background colour (usually blue, reddish near sunrise and sunset). https://en.wikipedia.org/wiki/Aerial_perspective
- [S] Darks change most: scattered light fills in the shadows, while lights barely change. Distant values converge on the value of the sky at the horizon. https://www.virtualartacademy.com/atmospheric-perspective/, https://willkempartschool.com/how-to-add-depth-to-your-mountains-in-acrylic-landscape-painting/
- [S] **The change is not linear.** Gurney's "wedding veil" thought experiment: each layer of air takes away a share of the object's own light and adds a fixed amount of haze light. Darks therefore lighten fast over the first planes and then level off toward sky value. Example from his own scale (white = 0): a near dark tree at value 8 and a hill 12 miles away at value 2. http://gurneyjourney.blogspot.com/2013/07/atmospheric-distance-and-value.html
- [S, physics] The same model in formula form (Koschmieder): `C(d) = C₀·e^(−βd) + C_sky·(1 − e^(−βd))`. Apply it per channel in linear RGB. https://perspectiveresearchcentre.com/aerial-perspective/
- [S] Atmospheric perspective is stronger at the base of a mountain than at its peak, because there is more air at low altitude. https://russell-collection.com/what-is-aerial-perspective-in-painting/. Paint mountain bases paler than their summits: a gradient up the mountain, not a single flat fill.
- [S] Gurney notes the Hudson River School avoided high-chroma blues in their distances, which runs against the warm-forward/cool-back rule. Distant blue should be greyed, not saturated.
- [H] **Defaults for code.** Mix each plane toward the horizon-sky colour by t = 1 − e^(−βd), giving roughly: action plane **0–10 %**, midground **25–40 %**, far ridge **55–70 %**, mountain at ~45 mi **75–88 %**. Saturation falls to about 85 % / 60 % / 40 % / 25 % of the foreground's. The value range shrinks with it: the far BG should span no more than about 1–2 steps of a 10-step scale. No source gives exact percentages per plane; these follow the cited model.

### 2.2 Value by plane orientation (Carlson's "theory of angles")
- [S] In John F. Carlson's *Guide to Landscape Painting* (1929), light comes from the sky, and value depends on the angle a plane presents to it. From lightest to darkest: **sky → flat ground → slanting planes (hills) → uprights (trees)**. Exceptions are strong local colour (snow, autumn foliage) and a low sun. https://artistsofutah.org/15Bytes/angles-and-values/, https://willkempartschool.com/beginner-landscape-painting-concepts-the-theory-of-angles/
- [S] On an overcast day the sky is the only light source, so Carlson applies very cleanly. For a November Narrows scene this means the water (flat) is lighter than the bluffs (slanting), which are lighter than the fir walls (upright), which are the darkest mass.

### 2.3 Background lower in contrast than characters
- [S] Oddfellows kept their backgrounds understated and avoided hard contrasts. Source as in §1.4.
- [S] Maurice Noble dropped airbrush and fussy shadows and built space out of shapes. https://www.harrymccracken.com/noble.htm
- [S] BG colours and patterns must not blend with the character, so the character pops. https://www.rmcad.edu/blog/the-art-of-background-design-in-animation/
- [S] Busy texture hurts legibility only when the figure/ground contrast is low (a reading-research result, applied by analogy). https://link.springer.com/chapter/10.1007/978-3-031-05028-2_10
- [H] **Rule:** the subject owns the frame's darkest dark and lightest light, and its edge contrast against the BG must be the largest contrast in the frame. As a measurable target, the BG's internal luminance range should be under about 60 % of the subject's.

### 2.4 Limited palettes
- [S] Kazuo Oga (Ghibli) paints with a deliberately small set of poster colours and mixes subtle variations from it. Accounts give roughly 21–30 jars. Before painting a sky he pre-mixes **four colours**: a lighter and a darker sky blue, a white for the lit side of the clouds and a grey for their shadow side. http://gurneyjourney.blogspot.com/2017/03/demo-by-kazuo-oga.html, https://gurneyjourney.blogspot.com/2018/05/painting-in-ghibli-style.html
- [S] Earle worked in analogous palettes, painting from dark to light. https://charleneperuchi.substack.com/p/eyvind-earle-the-artist-who-made-sleeping-beauty-a-visual-masterpiece
- [S] Oddfellows: several illustration styles "fought" until they unified and simplified the colour. https://m3.material.io/blog/interview-oddfellows-m3-art-style
- [S] Noble played colour for dramatic impact and fitted it to each situation and mood. https://www.harrymccracken.com/noble.htm
- [H] **Default:** each scene has 1 sky ramp (3 stops), 1 haze colour, 1 shadow colour that every plane mixes toward, and at most 2 local hues per plane. Hold back one accent colour for the focal point.

### 2.5 Light vs shadow temperature
- [S] Gurney: in sunlight, shadow planes that face up are relatively cool because they take sky light. Planes that face down are warm because they take ground bounce. Shadows mix ground, sky and nearby lit surfaces, and the warm/cool shifts can sit at nearly the same value. http://gurneyjourney.blogspot.com/2014/05/color-temperature-in-shadow-out-of-doors.html, http://gurneyjourney.blogspot.com/2018/06/how-to-apply-warm-and-cool-approach.html
- [S] Under midday top light, cloud bases sit in shadow and get only ground bounce. Under side light (morning or evening), one side is lit and one side is in shadow. https://skyryedesign.com/art/drawing/cloud-drawing/
- [H] **Overcast (our November case):** light and shadow are both nearly neutral grey-blue. The temperature contrast collapses and form comes almost entirely from Carlson plane values. Do **not** paint warm sun-light with blue shadows on an overcast day.

### 2.6 Time of day
- [S] Haze takes on the colour of the sky: bluish by day, reddish near sunrise and sunset. https://en.wikipedia.org/wiki/Aerial_perspective
- [H] Morning is a low sun with long cast shadows and warm-tinted haze near the sun's azimuth. Noon is short shadows and the strongest top-down Carlson ordering. Overcast is soft, nearly shadowless light, low chroma and a high-key sky. Choose one condition per scene and apply it to every asset.

---

## 3. Stylised nature in flat or vector style

### 3.1 Design philosophy: Noble and Earle
- **Maurice Noble** (layouts and design for Chuck Jones: *What's Opera, Doc?*, *Duck Dodgers*, Road Runner):
  - [S] He held that super-realism behind flat animation was the wrong approach. He built space from shapes rather than fussy shadows and dropped the airbrush. https://www.harrymccracken.com/noble.htm
  - [S] Every frame supports the action. No background is good unless it suits the situation and mood. Same source.
  - [S] His work has been described as decorative without being fussy and solid without being overbearing. http://thenobleapproach.blogspot.com/2013/
  - [S] Shape and colour distilled each production into one unified look. https://www.parkablogs.com/content/book-review-noble-approach-maurice-noble-and-zen-of-animation-design. Primary source for depth: Tod Polson, *The Noble Approach* (Chronicle, 2013), organised in "Steps" (design, thumbnails, colour…).
  - [S] Chuck Jones called Noble the "architect" of his films' backgrounds and Phil De Guard the "builder". https://en.wikipedia.org/wiki/Maurice_Noble
- **Eyvind Earle** (*Sleeping Beauty*, 1959):
  - [S] He styled the whole film, which Walt Disney called a "moving illustration". https://d23.com/sleeping-beauty-stunning-art/
  - [S] Simplified Gothic verticals; bushes and trees rearranged into geometric patterns; foregrounds designed as tapestries of weeds, flowers and grasses. https://charleneperuchi.substack.com/p/eyvind-earle-the-artist-who-made-sleeping-beauty-a-visual-masterpiece
  - [S] He followed van Eyck in keeping near and far equally crisp. This is a *deliberate stylistic exception* to atmospheric softening; depth then comes from value and colour, not from blur. Same source.
  - [S] **Detail follows light.** Where light crosses a trunk the bark becomes ornate; in shadow it simplifies. https://d23.com/sleeping-beauty-stunning-art/
  - [S] Technique: block in the whole silhouette of a bush in a dark colour, then build up from dark to light. Studio critics called the result over-designed, so heavy decoration has a cost. Same Substack source.
- **Cartoon Saloon**:
  - [S] *Wolfwalkers* has two art directions in one film: the town in flat, geometric, dark woodcut-like shapes and the forest in loose, three-dimensional watercolour. The flat map-like town perspective expresses the colonisers' view. https://www.awn.com/animationworld/re-view-tomm-moore-and-ross-stewarts-wolfwalkers, https://schoolofmotion.com/blog/wolfwalk-on-the-wild-side-tomm-moore-and-ross-stewart
  - [S] Their background pipeline runs layout (overall composition and shapes) → final line (line style per environment) → colour. Each sequence gets one "scene illustration" that sets the final style. https://www.ludogavillet.com/wolfwalkers
  - [S] *Secret of Kells* was styled after illuminated manuscripts and stained glass. For *Song of the Sea*, Moore picked Adrien Merigeau as art director specifically to change that look. https://www.skwigly.co.uk/tomm-moore/
- **TV practice (H&B)**:
  - [S] The specific shapes are what make a show's houses unique. Layout artists learn the background shapes the way they learn the characters' volumes. H&B p. 24.
- **Bluey (Ludo)**:
  - [S] The art directors gathered photo reference of real Brisbane locations, then stylised the architecture, colour and light into a "style bible" with its own shape language and proportions. https://www.itsnicethat.com/features/how-we-built-bluey-s-world-cartoon-background-scenery-art-director-catriona-drummond-animation-090725, https://acmag.com.au/2021/09/01/bluey/
- **Kurzgesagt**:
  - [S] Style is flat and minimal with rounded shapes and vibrant colour. Art is broken into hundreds of layers/assets, with roughly 1,200+ hours per video. https://en.wikipedia.org/wiki/Kurzgesagt, https://10.studio/the-incredible-amount-of-work-behind-kurzgesagts-beautiful-animated-videos/
  - No first-party environment-method source was found; do not cite Kurzgesagt for specific techniques.
- **Buck**:
  - [S] Treats a set of illustrations as one *system* with a shared shape language and fixed "creative constants" (e.g. one brand colour present in every image), so the pieces cohere. https://digitalmediaworld.tv/in-depth/buck-designs-and-animates-celebrations-to-remember-for-linkedin
- [H] **Repetition with variation.** Pick 1–2 primitive families per world (e.g. tall rounded rectangles plus drop shapes for conifers) and repeat them at 3 sizes (large/medium/small, about 1 : 0.5 : 0.2). Vary each instance's height, lean and lobe count by ±10–25 % so that no two neighbours match. This is the anti-twinning rule from §1.5 turned into a generator.

### 3.2 Trees (not triangles)
- [S] Approach the canopy as an irregular mass, break it into clumps and leave **sky holes** between them. Conifer foliage stacks in **layers or tiers** with fewer sky holes. Draw leaves as clusters of tone, not individual outlines. https://www.pencil-topics.co.uk/how-to-draw-trees.html
- [S] Block in the dark base of the crown with a broken edge, then add highlight clusters on top. Far trees sit near sky value and are grey-green silhouettes only. In stylised work, consistent shape language matters more than realism. https://lavaritte.com/blogs/paint-trees/
- [S] Paint foliage in clusters and cut holes between them. In stylised work the foreground is often a silhouette. https://www.clipstudio.net/how-to-draw/archives/164235
- [S] Use small leaf clusters at the frame edge to frame a shot, placed with some randomness. https://tips.clip-studio.com/en-us/articles/7563
- [H] **Douglas fir recipe (vector):**
  - The trunk is visible only near the base or through gaps.
  - Build the crown from 5–9 *drooping, asymmetric* tiers. The branches of mature firs sweep down and then up at the tips, so each tier is a downward-curved fan, not a straight-sided wedge.
  - The silhouette is ragged and irregular, with a narrow spire top that is often slightly bent.
  - Old firs carry their foliage high, leaving bare trunks below. Cut 1–3 sky holes into the upper half.
  - Use 3 values per tree: shadow mass, mid tier tops, a few lit tier tops on the light side only.
  - In a forest wall, merge the trees into one dark upright mass with a serrated top edge, varying spire heights by ±30 %. Do not draw rows of separate trees.
- [H] **Pacific madrone recipe:**
  - A sinuous, leaning trunk and limbs that reach out over the water from the bluff edge.
  - Bark is cinnamon-red, peeling to reveal smooth green-gold underbark ([S] https://www.treesandshrubsonline.org/articles/arbutus/arbutus-menziesii/, https://www.wta.org/hiking-info/nature-on-trail/nature-on-trail-madronas).
  - A broad, rounded, lumpy evergreen canopy of glossy leaves, in a lighter yellower green than the firs.
  - It is a good warm accent and reads in silhouette against the dark firs.

### 3.3 Clouds (not ellipses)
- [S] A cumulus is a pile of merged spheres with a lobed, bumpy top and a **flat, horizontal base** at the condensation level. https://lavaritte.com/blogs/cloud-tutorial/, https://artwod.com/blog/drawing-clouds-techniques-for-realistic-and-stylised-skies
- [S] Box logic: the top plane is lightest, the sides are mid, the base is darkest. Under top light the base is in shadow; under side light one side is bright and one is in shadow. https://skyryedesign.com/art/drawing/cloud-drawing/
- [S] Give the side facing the light more broken contours and the shadow side fewer, larger shapes. https://timgagnon.com/cloud-guide-how-i-create-big-cumulus-clouds-from-my-imagination/
- [S] Stylised cloud shadows are cool blue-grey or purple-grey, sitting at the base and creeping up the sides. https://lavaritte.com/blogs/cloud-tutorial/
- [S] Oga pre-mixes a lit white and a shadow grey for clouds; the separation of light from shadow carries the depth. http://gurneyjourney.blogspot.com/2017/03/demo-by-kazuo-oga.html
- [S] Use a mix of hard, soft and lost edges so a cloud sits *in* the air. https://skyryedesign.com/art/drawing/cloud-drawing/
- [H] **Perspective:** clouds get smaller, flatter and closer together toward the horizon, with their bases lining up on one receding plane. This is the most common thing AI skies miss.
- [H] **November Puget Sound** is stratus/stratocumulus, not fair-weather cumulus. Build the sky as a low ceiling: overlapping horizontal bands with darker, ragged undersides and brighter slots where the deck thins. On a storm morning, add torn scud fragments moving fast and low.

### 3.4 Water (not a flat fill)
- [S] Lay down the darkest values first. Use horizontal marks for calm water, curved strokes for waves and scattered marks for splashes. Save bright glints and foam for a few places only, because too many white lines look decorative. https://skyryedesign.com/art/how-draw-water/
- [S] A reflection sits on the vertical line dropped from each point. http://www.artgraphica.net/free-art-lessons/perspective-for-artists/water-reflections.html
- [S] Flip the reflected layer, clip it to the water and cut it into wave bands with a mask. https://tips.clip-studio.com/en-us/articles/11222
- [S] Foam: draw potato shapes and fill the gaps *between* them with white. https://dessindigo.com/en/blog/advice/how-draw-water
- [S] Stylised water shows transparency, reflection, bubbles and active ripples, and spray breaks into smaller and smaller bubbles away from the mass. https://www.vfxapprentice.com/blog/how-to-draw-stylized-water
- [H] **Recipe:**
  1. Water is darker than the sky (Carlson) and lighter far away than near (the Fresnel effect: distant water reflects more sky).
  2. Use 3–5 horizontal bands that get **thinner and closer together toward the horizon**.
  3. Reflections of the towers and bluffs are broken into horizontal slices, and the wave gaps widen near the camera.
  4. Add a few glints only at the sun's azimuth.
  5. Add foam only where something disturbs the water: the base of piers, the shoreline and wind-driven crests.

### 3.5 Mountains and rocks
- [S] Atmospheric perspective is stronger at a mountain's base, so the summit can read slightly crisper. https://russell-collection.com/what-is-aerial-perspective-in-painting/
- [S] Slanting planes sit between ground and uprights in value. https://artistsofutah.org/15Bytes/angles-and-values/
- [H] **Mountains:**
  - Design the ridge line as the main shape: asymmetric, with one dominant peak and secondary shoulders.
  - Snow is a shape with ragged lower edges following the gullies, not a cap.
  - Split it into a lit plane and a shadow plane along the ridges, using only two tones (Noble-style shapes, not gradients).
  - Fade the base into the haze colour.
- [H] **Rocks:** angular masses with a clear top plane (lightest), a side plane and a contact shadow. Group them in clusters of 3–5 at mixed sizes. Waterline rocks get a dark wet band and foam where the waves hit.

---

## 4. Detail density and rules of the world

### 4.1 Detail gradient toward the focal point
- [S] Make the centre of interest the most detailed area and simplify everything else; a uniformly tight painting loses its focus tool. https://realismtoday.com/painting-still-life-all-about-intent/
- [S] Edge control: soft edges at the periphery and hard edges where you want the eye to go. https://mchesleyjohnson.blogspot.com/2013/06/focus-hard-edges-soft-edges.html
- [S] Carrying detail right to the edge of a scene is a common mistake. https://www.outdoorpainter.com/focal-point-how-to-paint-landscapes/
- [S] Human high-acuity vision covers only the central ~2°. https://arxiv.org/pdf/1511.04202
- [S] Earle: detail where light falls, less in shadow. https://d23.com/sleeping-beauty-stunning-art/
- [S] Oga: big soft masses first, details last, with a large flat brush for all the rough areas and a fine brush only to finish. http://gurneyjourney.blogspot.com/2017/03/demo-by-kazuo-oga.html
- [H] **Measurable rule:** shape count per unit area should be highest within about 15 % of frame width from the focal point and fall to about 25 % of that density at the frame edges. Any line of fine detail (rivets, suspenders, railings) should thin out or merge into a tone as it recedes.

### 4.2 Texture (grain, halftone, brush)
- [S] Oddfellows' Material You styles used brush strokes, stippling, ink-wash hints and paper layering, but simplified their colour and object count so the styles could coexist. https://m3.material.io/blog/interview-oddfellows-m3-art-style
- [S] Wolfwalkers made each background read as a hand-drawn element: per-environment line styles, and charcoal and pencil for "wolfvision". https://schoolofmotion.com/blog/wolfwalk-on-the-wild-side-tomm-moore-and-ross-stewart
- [H] **Rules:**
  - Use one texture family per film.
  - Fix the texture in screen space or world space by design. Do not let it swim at different scales across layers unless that is intended.
  - Texture scale should shrink with depth, or the far layers should be untextured.
  - Grain must be temporally stable or deliberately animated (e.g. 12 fps boil), never random every frame.
  - Texture amplitude stays below the value step between planes, so it never breaks the plane hierarchy.

### 4.3 Consistent light direction
- [S] Cloud lighting must match the sun position. https://skyryedesign.com/art/drawing/cloud-drawing/
- [S] A BG layout should carry a location/time note (e.g. "Castle Hallway / Night") and "Match to BG nn" for continuity. H&B p. 23.
- [H] **Rule for code:** define one global `light = {azimuth, elevation, key colour, fill colour, haze colour}` per scene. Every asset generator reads it, and lit edges, cast-shadow direction, cloud lit sides and water glints are all derived from it. Never hard-code "highlight on the left" inside an asset.

### 4.4 Reusable kit consistency
- [S] H&B economy: a well-planned five-field repeat pan can be reused across many scenes, and overlays and underlays disguise reused BGs. H&B pp. 8–9.
- [S] Buck builds illustration sets as one system with fixed constants. https://digitalmediaworld.tv/in-depth/buck-designs-and-animates-celebrations-to-remember-for-linkedin
- [S] Bluey's style bible fixes shape language and proportions. https://www.itsnicethat.com/features/how-we-built-bluey-s-world-cartoon-background-scenery-art-director-catriona-drummond-animation-090725
- [S] For kitbashing: do not mix art styles, and keep the outline policy consistent (e.g. no outlines on far objects, outlines on near ones). https://www.animationandvideo.com/2022/04/tips-on-how-to-create-background-scenes.html
- [H] **The kit contract:**
  1. A palette that is just tokens: assets take `plane` and `light` and produce colours. They have no colours of their own.
  2. One stroke/outline policy per plane.
  3. A fixed corner-radius and angle vocabulary (e.g. 0/15/30/90°).
  4. Size tiers of 1 : 0.5 : 0.2.
  5. Seeded variation (lobes, lean, height ±20 %) so instances never twin.
  6. Every asset is defined in world units (metres/feet) and placed by depth, so scale and parallax come out right automatically.
  7. A contact sheet showing every asset on every plane in one image, used as a QA gate.

---

## 5. Human-scale cues in engineering scenes
- [S] Architects add human figures, cars, trees and furniture to drawings for legibility and scale. The figures should be a foil for the architecture and should not compete with it. https://www.archisoup.com/architecture-scale-figures
- [S] Human-scale features include steps, doorways, railings, seating and fixtures sized to the body. https://en.wikipedia.org/wiki/Human_scale
- [S] "Man as Measure" (2012): the figure is a key scale reference, and its absence or distortion misleads (Le Corbusier's deformed figures). https://www.academia.edu/2497932/2012_Man_as_Measure_Human_figure_in_modern_architectural_drawings
- [S] Caveat from VR research: entourage alone does not guarantee accurate distance judgement. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7805819/
- [H] **Why it matters here:** a suspension bridge with no people, cars or lamps reads as a model or a diagram. Its 230-ft towers above the deck need known-size objects to read as 230 ft. Use a stack of cues:
  - curb height (~6–8 in)
  - railing height (~3–3.5 ft)
  - lamp standards (~25–30 ft)
  - 1930s sedans (~16 ft long, ~5.5 ft tall)
  - a person (~5.75 ft), with eyes on the horizon when the camera is at standing height
- [H] Repeat cues of the same real size along the depth axis (lamps every N feet, suspenders every 50 ft). Their shrinking spacing gives perspective scale for free.

---

## 6. Scene reference: 1940 Tacoma Narrows Bridge ("Galloping Gertie")

### 6.1 Dimensions and structure
All from WSDOT "The machine" unless noted: https://www.wsdot.wa.gov/TNBHistory/1940-bridge.htm
- [S] **Opened** July 1, 1940. **Collapsed** November 7, 1940; the last section fell at about 11:00–11:10 a.m. https://www.wsdot.wa.gov/tnbhistory/collapse.htm
- [S] **Length:** total 5,939 ft. Suspension section 5,000 ft: main span 2,800 ft and two 1,100-ft side spans.
- [S] **Clearance:** 195 ft above water at mid-span.
- [S] **Deck:** 2 lanes; roadway **26 ft curb to curb**; **two sidewalks, 5 ft each**; cables 39 ft apart centre to centre; 5¼-in reinforced concrete roadway. HAER confirms 26 ft curb to curb plus 5-ft sidewalks. STRUCTURE magazine gives 4 ft 9 in sidewalks. HAER: https://tile.loc.gov/storage-services/master/pnp/habshaer/wa/wa0400/wa0453/data/wa0453data.pdf (p. 3); STRUCTURE: https://www.structuremag.org/article/tacoma-narrows-bridge-failure-1940/
- [S] **Stiffening:** two solid **8-ft-deep plate girders**, not open trusses. Depth-to-span ratio 1:350; width-to-span ratio 1:72.
- [S] **Sides:** a child passenger recalled that the sides looked like **solid walls**. https://www.wsdot.wa.gov/TNBHistory/weird-facts.htm. The replacement bridge was deliberately given open railings and grating. https://cms.cityoftacoma.org/planning/historic-preservation/NominationDocs/NarrowsRuins.pdf
- [S] **Towers:**
  - 425 ft above the piers, 443 ft above water, **230 ft above the roadway**.
  - Riveted steel plate, mostly ½ in thick, in a cross-shaped section.
  - **4 horizontal struts: 2 above the deck, 2 below.**
  - Battered legs, 50 ft apart at the base and 39 ft at the top. HAER notes the batter exaggerated the height, and some saw the towers as "delicate".
  - Both towers are the same height.
- [S] **Main cables:**
  - 17.5 in diameter.
  - 19 strands, 6,308 wires.
  - Sag ratio **1:12**, i.e. about 233 ft of sag over the 2,800-ft span.
  - Wrapped in steel wire for weather protection.
- [S] **Suspenders and cable bands:**
  - Twisted-wire suspenders every **50 ft**.
  - Attached with cable bands, sealed watertight with lead wool.
  - Zinc connectors nicknamed "jewels".
  - On the collapse morning the **mid-span cable band on the north cable slipped**, around 10 a.m. https://www.wsdot.wa.gov/tnbhistory/collapse.htm
- [S] **Paint:** three coats of **"Narrows Green"**, the same name as the current bridge's colour, which WSDOT describes as grayish. https://www.wsdot.wa.gov/TNBHistory/1940-bridge.htm, https://www.wsdot.wa.gov/TNBHistory/weird-facts.htm
  - [H] No hex value is documented. Use a muted grey-green (e.g. around `#6F8478` as a starting point) and check it against modern photos of the current spans.
- [S] **Road markings:** a **yellow centre line**, per photographer Howard Clifford ("ran up the yellow line"). https://www.wsdot.wa.gov/tnbhistory/eyewitnesses.htm
- [S] **Curbs:** concrete curbs. Coatsworth gripped the curb; Clifford was thrown from curb to curb. Same eyewitness page.
- [S] **Railing:** an eyewitness (Winfield Brown) was thrown "over the railing" repeatedly. Same page.
- [S] **Lamp posts:** Farquharson saw "at least six lamp posts" snap during the collapse. Same page. WSDOT also lists a 1940 photo of the east entrance showing the toll plaza, a lamp post and a sign. https://www.wsdot.wa.gov/TNBHistory/most-beautiful.htm
- [S] **Toll plaza** at the east (Tacoma) end, with administration buildings. HAER photos 30–31 are of the toll plaza on 29 August 1940. https://www.loc.gov/resource/hhh.wa0453.photos/?sp=34

### 6.2 What the archival photographs show [S-photo]
Sources:
- UW Special Collections PH Coll 290. Opening day, 1 July 1940: https://digitalcollections.lib.washington.edu/digital/collection/farquharson/id/13
- After the collapse: https://digitalcollections.lib.washington.edu/digital/collection/farquharson/id/1/
- Howard Clifford on the deck, 7 Nov 1940: https://commons.wikimedia.org/wiki/File:Howard_Clifford_running_off_the_Tacoma_Narrows_Bridge_during_collapse,_Tacoma,_Washington_(4861196144).jpg

What they show:
- **Lamp standards:** a single tall pole with a short horizontal mast-arm and a pendant luminaire hanging from the arm's end. They stand along the sidewalk edges and continue out onto the suspended span, roughly every few suspender bays.
- **Sidewalk:** raised concrete with a tall concrete curb. The outer edge is a **solid, low parapet**: the top of the plate girder with a slim pipe railing above it. Suspenders come down to the outer edge.
- **Deck surface:** pale concrete with visible patching and seams, and a single painted centre line.
- **Towers:** slender twin legs with recessed vertical panel lines. Above the deck, a deep **top strut** at the crown and a second strut lower down, leaving a tall rectangular opening. The bracing is horizontal struts only; **no X-bracing** is visible.
- **Cables:** in mid-span the main cables drop to nearly deck level. Cable bands show as small collars where each suspender meets the cable.
- **Collapse-day sky:** flat, bright grey overcast. The water is wind-roughened, with whitecaps and chop.
- **Shores:** dark, dense conifer walls on low bluffs. A headland on one side carries **electrical transmission towers**. Rocky riprap and brush lie at the waterline.
- **Opening day (summer):** pale, eroded sand/clay cliff faces show at the foot of the bluffs under the forest. The forest skyline is ragged and even, with no single dominant tree.

### 6.3 The Narrows: bluffs and vegetation
- [S] Tacoma's coastal bluffs are glacial and interglacial sediments. Wave-cut toes trigger landslides and episodic retreat, which produces the exposed pale scarps. The dominant forest is Douglas fir and western hemlock, with western red cedar, bigleaf maple, madrone and moss. Point Defiance has bluffs up to 250 ft and old-growth fir up to about 450 years old. https://www.parkstacoma.gov/wp-content/uploads/2019/05/PointDefiance_ForestStewardshipPlan_June-30-2010.pdf, https://en.wikipedia.org/wiki/Point_Defiance_Park
- [S] Pacific madrone forest grows on Point Defiance's western cliffs above the Narrows. https://kids.kiddle.co/Point_Defiance_Park
- [S] Madrone grows on dry, fast-draining Puget Sound bluffs with southern or western exposure. It is the PNW's only native broadleaf evergreen. Red peeling bark, green underbark, orange-red berries in autumn. https://www.wta.org/hiking-info/nature-on-trail/nature-on-trail-madronas, https://www.treesandshrubsonline.org/articles/arbutus/arbutus-menziesii/
- [H] **Composition:** firs (with hemlock and cedar) form the dark uprights. Madrones are occasional, leaning, rust-trunked accents on the sun-facing bluff lips. Bigleaf maples in November are bare or holding late yellow leaves. The bluff toe shows pale sand/clay scars, a narrow gravel beach and drift logs.

### 6.4 Puget Sound water at the Narrows
- [S] The Narrows is about 1 mile wide, 7 miles long and 150–200 ft deep. Peak tidal currents are about 5.5–6 knots (some sources give 3.4 m/s), second in the Sound only to Deception Pass. Strong eddy lines, boils and whirlpools form around the bridge piers. https://www.mountaineers.org/activities/routes-places/tacoma-narrows, https://www.eopugetsound.org/articles/puget-sound-model, https://www.mytpu.org/wp-content/uploads/tidal-power-feasibility.pdf
- [S] The wreck lies at about 47°16′N, 122°33′W in about 30 fathoms. https://www.wsdot.wa.gov/TNBHistory/weird-facts.htm
- [H] **Look:**
  - Cold green-grey to slate, not tropical blue. Under overcast it is lighter than the forest and darker than the sky.
  - Current shows as long smooth "slick" streaks alternating with rippled bands, plus swirls and boils downstream of the piers.
  - On 7 Nov 1940 add wind chop and scattered whitecaps, as in UW photo id/1.

### 6.5 Mount Rainier from the Narrows
- [calc] From the bridge (47.269°N, 122.552°W) to the summit (46.853°N, 121.760°W): about **47 mi (76 km)**, true bearing **about 127° (SE)**. Summit coordinates: https://en.wikipedia.org/wiki/Mount_Rainier
- [S] Rainier dominates the south-eastern horizon across the Seattle–Tacoma area on clear days. https://en.wikipedia.org/wiki/Mount_Rainier
- [S] People crossing the Narrows eastbound see it looming over the Tacoma side. https://www.southsoundtalk.com/2015/07/10/walk-bike-or-run-across-the-tacoma-narrows-bridge/
- [S] In winter Rainier is frequently hidden by cloud. It can wear lenticular caps, and haze can hide it even on clear-looking days. https://isitvisible.com/blog/mt-rainier-from-seattle
- [calc] **Sun on 7 Nov 1940** (Pacific Standard Time; the US did not adopt war time until 1942):
  - sunrise about 07:10 at azimuth about 115°
  - 08:00: altitude 8°, azimuth 124°
  - 09:00: altitude 15°, azimuth 137°
  - 10:00: altitude 21°, azimuth 151°
  - 11:00: altitude 25°, azimuth 166°
  - **Between 8 and 9 a.m. the sun sits almost directly behind Rainier as seen from the bridge, so on a clear morning the mountain would be a backlit, low-contrast silhouette.**
- [H] **Recommendation for the collapse morning:** omit Rainier or show it as a barely-there ghost at 85–90 % haze mix. It is defensible only as a deliberate establishing-shot liberty, and the image should not imply that it was visible that day.

### 6.6 November morning weather
- [S] **Climatology:** Tacoma in November is about 71 % overcast or mostly cloudy. It is the wettest month, with about 17 wet days and about 7.7 in of rain. Highs fall from 55 to 48°F, and there are about 9 h of daylight. https://weatherspark.com/m/924/11/Average-Weather-in-November-in-Tacoma-Washington-United-States, https://www.weather2travel.com/washington/tacoma/climate/
- [S] **7 November 1940:**
  - A Pacific storm system was over the Northwest; the same low later produced the Armistice Day blizzard. https://commons.wikimedia.org/wiki/File:Storm_system_weather_analysis,_November_7,_1940.jpg
  - Winds were 38 mph at 7:30 a.m., rising to about 42 mph by 10 a.m., blowing **from the southwest** broadside onto the deck. https://www.wsdot.wa.gov/tnbhistory/collapse.htm; HAER p. 8
  - Farquharson filmed and photographed throughout the morning. Photos show flat grey overcast, bright enough for clear exposures (no heavy rain visible), and rough water.
- [H] **Paint the scene as:**
  - a high-key, low-chroma grey sky with darker, faster-moving scud
  - near-shadowless light, with Carlson plane values doing the modelling
  - a haze colour of cool grey
  - water lighter than the bluffs, with whitecaps driven from the SW
  - madrone leaves and bare maples tossing
  - no warm sun and no long cast shadows

---

## 7. Anti-pattern → fix table (for the skill)

| Careless default | Grounded replacement |
|---|---|
| Linear gradient sky, nothing else | Sky ramp of 3 stops plus cloud layers in perspective (smaller, flatter and closer together toward the horizon), lit and shadow sides tied to the scene light [S/H §3.3] |
| Ellipse clouds | Lobed top, flat base, three tones (top, side, base), lost edges [S §3.3] |
| Triangle trees | Tiered, drooping, asymmetric fir silhouettes with sky holes, merged into forest walls; madrone accents [S/H §3.2] |
| Flat blue water rectangle | Bands thinning toward the horizon, sliced vertical reflections, glints only at the sun azimuth, foam only at disturbances, current slicks [S/H §3.4] |
| Same saturation and contrast at every depth | Exponential haze mix per plane, darks lifting fastest [S §2.1] |
| Background as contrasty as the subject | Subject owns the extreme values; BG range under ~60 % [S/H §2.3] |
| Evenly spaced repeated elements | Varied spacing and size, no twinning; avoid strobing in pans [S §1.2, §1.5] |
| Horizon through the middle or touching objects | Horizon on a third, no tangents, horizon at camera eye height [S §1.6] |
| Shadows pointing different ways across assets | One global light object [H §4.3] |
| Empty engineering structure | Curbs, railings, lamps, cars and people at true size [S/H §5, §6.1] |
| Uniform detail everywhere | Detail density peaks at the focal point and in light [S §4.1] |

## 8. Gaps / not found
- No published per-plane value or saturation percentages exist from any studio. The numbers in §2.1 are derived [H].
- No first-party Kurzgesagt or Buck *environment* methodology was found. Do not attribute specific techniques to them.
- **Lamp standards of the 1940 bridge:** their existence is documented (eyewitnesses, WSDOT photo list), but their design (height, luminaire model) is only from my reading of the photos. Exact railing detail is undocumented in the text sources. Best primary source to consult: Clark Eldridge, *Final Report on Design and Construction* (1941), via HAER WA-99 photos (https://www.loc.gov/resource/hhh.wa0453.photos/) and the WSDOT Library.
- "Narrows Green" has no published colour value.
