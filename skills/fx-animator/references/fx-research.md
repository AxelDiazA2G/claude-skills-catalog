# 2D FX animation: research for a forced `fx-animator` skill

Scope: stylised effects drawn in code (SVG/vector, frame by frame, deterministic seek(t)). The effects covered are smoke, gunsmoke, volcanic plumes, fire, explosions, dust, debris, rain, splashes and foam, wind streaks, ink and paint splats, sparks, muzzle flashes and glows.

Labels: **[S]** means a source documents the claim (URL given). **[H]** means a heuristic: our synthesis or a common practice we could not find documented. Numbers marked [H] are starting values to tune, not rules.

Researched 2026-10-21.

---

## 0. Source quality notes (read first)

- **Gilland, *Elemental Magic* vol. 1 (2009) and vol. 2 (2011/12).** Only the tables of contents, publisher blurbs and reviews are openly available. Full copies are on Internet Archive (borrow) and Perlego. I used only legitimate previews, so the claims here are about the book's framing, not page-level rules. Vol. 2 is the best primary source to borrow next: it walks through a baseball-sized splash, a campfire with smoke, and a firecracker-sized explosion, and it covers timing, frame rates and clean-up.
  - https://www.perlego.com/book/1603472/elemental-magic-volume-2-the-technique-of-special-effects-animation-pdf
  - https://archive.org/details/elementalmagicar0000gill
- **Disney.** Effects-specific doctrine from Disney artists is mostly in interviews and podcasts, not text: Marlon West, Ted Kierscey, Mark Dindal, and Dorse Lanpher's memoir *Flyin' Chunks*. I found one stated principle (West, below).
- **Ghibli.** I found no English or Japanese source documenting Ghibli's FX method. On Ghibli credits, 特殊効果 ("special effects") usually means airbrush and processing staff, not effects animators: https://iijanshop.jp/blogs/furusato_p/ep_17. The Japanese effects-sakuga tradition (Kanada, Iso, Hashimoto, Ozawa) is used here as a proxy and labelled that way.
- **Cartoon Saloon, Kurzgesagt and Hollow Knight.** Their sources document the overall style only, not FX recipes. Anything I say about their FX is inferred and marked [H].
- **Riot.** The *League of Legends VFX Style Guide* (2017) is first-party and the strongest documented source on design rules for stylised FX.
- **Arcane (Fortiche).** Sources are secondary press only. The SyncSketch interview was down (HTTP 503) when I tried it.
- **Best practical frame-level sources found:**
  - Flash FX Animation blog: http://flashfx.blogspot.com/
  - Love-Ink "Impact Dust" lesson: https://draw.love-ink-llc.com/animatefx/BCAFXContent/BCAFX_Level-02/0203_07_ImpactDust.html
  - Envato Tuts+ Toon Boom explosion tutorial: https://design.tutsplus.com/tutorials/how-to-animate-explosion-effects--cms-30960
  - VFX Voice on stylised FX in features: https://vfxvoice.com/the-return-of-hand-drawn-and-stylized-effects-animation/

---

## 1. Design principles

### 1.1 Effects are energy with a path of action

- [S] Gilland frames all FX as animating energy. The book moves from design, to scale and perspective, to energy, to path of action, to timing. It stresses simplifying (removing detail while staying believable) and drawing fast and rough with energy.
  - https://www.parkablogs.com/content/book-review-elemental-magic-art-of-special-effects-animation
  - https://www.goodreads.com/book/show/6324299-elemental-magic-volume-i
- [S] Effects should move with direction and purpose, "as if it is going somewhere for a reason", even pixie dust. Vol. 2's index terms include "path of action", "air currents", "COOL AIR", "fluid dynamics", "fractal" and "primary/secondary splash".
  - https://books.google.com/books/about/Elemental_Magic.html?id=ffZyETBOIMIC
- [S] Energy that hits a boundary changes shape. Gilland's example is smoke billowing up and spreading across a ceiling. https://epdf.pub/elemental-magic-the-art-of-special-effects-animation.html (excerpt cited only for the idea)
- [S] Marlon West (head of Effects Animation at Walt Disney Animation Studios), on Moana's water and lava: "We go for believability as opposed to realism." https://medium.com/canvaspublication/who-is-marlon-west-2205781be1d0
- [S] Effects do not follow anatomical rules. They follow five verbs (Tuts+ Toon Boom):
  1. **appear:** start tiny and grow;
  2. **morph:** squash, stretch or curve;
  3. **break apart:** stretch one side and thin a weak link;
  4. **spread:** each piece gets its own direction;
  5. **disappear:** shrink to nothing.
  - https://design.tutsplus.com/tutorials/how-to-animate-explosion-effects--cms-30960

### 1.2 Shape language per element

| Element | Shape language | Label and source |
|---|---|---|
| Smoke / puff | A cluster of round lobes ("dustballs", at most about 6 when learning). It leaves the source fast and slows hard, and it grows, thins at the edges, splits into smaller puffs, and then dissipates. The spacing tightens as it rises. | [S] http://flashfx.blogspot.com/2008/12/2-smoke.html ; https://draw.love-ink-llc.com/animatefx/BCAFXContent/BCAFX_Level-02/0203_07_ImpactDust.html ; https://www.skillshare.com/en/classes/traditional-animation-how-to-create-smoke-effects/2084494770 |
| Rising plume in wind | The shape follows an S-curve. Wind pushes it alternately left and right. The base detaches, then the plume breaks into pieces. | [S] Tuts+ (above) |
| Volcanic / large plume | Bubbles overlap on a slow, turbulent column. Big lobes roll over smaller ones, and the plume spreads into an anvil at a ceiling or inversion layer. | [H] extrapolates Gilland's ceiling-spread idea and the scale rule in §2.6 |
| Fire | Tapered tongues form **S-curves that morph into C-curves and back**. The base stays stable while the tops pinch off at chosen points. Detached pieces shrink and "pop". An inner shape is present at all times (yellow core, orange outer). Avoid twinning (mirror symmetry). | [S] http://flashfx.blogspot.com/2015/06/12-fire.html ; https://tips.clip-studio.com/en-us/articles/7688 ; https://www.skillshare.com/en/classes/traditional-animation-how-to-animate-fire/10453438 |
| Fire types | Wide stable base, shooting outward (inflate, pour, dissipate, re-inflate), seaweed whip, torch (rounded base with a thin tall tip). Small flames are less exaggerated. | [S] flashfx #12 |
| Explosion | Four parts: blast, smoke, fire and debris. Only smoke is required, since a smoke burst alone reads as a small explosion. Fire is brief and inside the smoke, and the smoke darkens over it. Smoke is on screen last. | [S] http://flashfx.blogspot.com/ ("Explosions" post) |
| Japanese explosion idiom | After the blast, smoke forms as overlapping round bubbles, and black debris scatters in every direction at detonation (Takashi Hashimoto, after Mitsuo Iso). The Kanada style uses asymmetric, angular, "broken-glass" forms and dragon-arc fire. | [S] https://w.atwiki.jp/sakuga/pages/112.html (via search summary) ; https://relyat08.wordpress.com/2016/06/14/yoshinori-kanada-sakuga-spotlight/ |
| Water splash | (1) Fast streaks in one direction. (2) The speed drops off. (3) The sheet loses cohesion. (4) It breaks into strings, beads and holes. (5) It falls back while some high-energy drops are still airborne. (6) The falling water makes secondary splashes. The splash **lingers at the top** to show weight. | [S] https://lesterbanks.com/2018/03/technique-easily-animating-water-effects/ |
| Droplet crown | A ring of fingers is thrown up and out, each with a bead at the tip. A rebound column rises with a bead on top, plus satellite droplets. The splash leaves an elliptical ripple, often with a second ring inside. | [S, weak] https://taproot-solutions-llc.itch.io/water-splash-vfx-vol1 (AI-assisted pack, so treat as reference only) ; https://seamproof.itch.io/water-splash-vfx |
| Rain | Streaks, not dots. All streaks are parallel at one wind angle, or converge to a point when the camera looks up or down. Avoid crowding. Far layers are thinner, smaller and fainter. | [S] https://budgetpixel.com/blog/how-to-animate-pixel-art-rain-and-reflections-in-4-frames ; https://tips.clip-studio.com/en-us/articles/7699 |
| Impact dust | Sharp and directional in frames 1–3 (more violent means more direction), then cloudy in frames 5–17, then dispersion. | [S] Love-Ink |
| Sparks | Each spark is a streak of light. Use about 3 primary trails that last the whole effect, each with a few short auxiliary trails that fade early. Too many trails turn into a solid block. The core is near-white with a soft, neutral blurred edge, not a hard edge. Gravity bends the trails toward one angle. | [S] https://www.fembotwiki.com/index.php?title=Animation_Tutorial%3A_Electric_Sparks ; https://borisfx.com/documentation/continuum/bcc-sparks/ |
| Muzzle flash | Single shots are commercially shipped as 2–3 frames (some 5–12). Machine-gun loops are about 8 frames. Typical design: a star or petal burst (front view) or a cone plus side petals (side view). | [S] frame counts: https://marketplace.gamemaker.io/assets/2044/animated-muzzle-flash-pack-1 ; https://opengameart.org/content/alotofimpacts-5-frame-quick-hit-impacts-muzzle-flashs-impacts013-015 . Shapes: [H] |
| Gunsmoke | A muzzle flash, then a puff that leaves fast along the barrel axis and stalls within a few frames. It then drifts on the scene wind and curls up (buoyant) and apart. | [H] combines the smoke and debris rules |
| Wind streaks | Speed lines: long, thin and tapered at both ends. All follow one direction field and cross the frame or wrap around forms. A few carry passengers (leaves, dust). | [H]. Riot documents "creating movement with the shape layer itself": https://www.deck.gallery/league-of-legends-2017/ |
| Ink / paint splat | A central blob with radial tendrils and satellite droplets. It reads best as a dense mass with fingers that thin out. On a surface, add drips that follow gravity after the hit. | [H]. Physical reference only: https://jd-art-blog.jimmsdesign.co.uk/how-to-create-stunning-ink-splat-effects-a-fun-and-messy-art-experiment/ |
| Glow / illumination | Glow raises the value range and communicates power, direction and duration. Use it sparingly, because value is the strongest attention tool. | [S] https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips |

### 1.3 Silhouette first, primary vs secondary

- [S] Riot's style guide gives the effect's primary and secondary parts different treatment:
  - **Primary elements:** high value range, strong value or saturation contrast, a clear silhouette, high opacity, strong shapes and intense movement.
  - **Secondary elements:** lower value range, small size, a blurry silhouette, low opacity, simple shapes and subtle movement.
  - The primary shape must read instantly, "no puzzle".
  - https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips
  - https://realtimevfx.com/t/official-league-of-legends-vfx-style-guide/3392
- [S] The guide also sets these rules:
  - **Scale of importance:** size, value, saturation, opacity and duration should match the beat's importance. A basic attack must not look like an ultimate.
  - Avoid pure black, pure white, 0% saturation and 100% saturation.
  - Use one dominant hue plus one secondary.
  - Mix hard and soft edges.
  - (Same URLs.)
- [S] To keep silhouettes readable, Pixar (*Turning Red*) cheated poof velocities toward the camera plane. https://vfxvoice.com/the-return-of-hand-drawn-and-stylized-effects-animation/

### 1.4 Flat tones: two or three, not gradients

- [S] Classic Flash FX smoke: a light grey fill with a slightly darker outline, then a tinted symbol. Two-tone smoke is made by giving the outline a darker or lighter shade of the fill. http://flashfx.blogspot.com/2008/12/2-smoke.html
- [S] *Spider-Verse* split explosions into separate tones for smoke, hot core and debris. *The Bad Guys* rendered simulations "in two tones" so they matched the 2D sprites. https://vfxvoice.com/the-return-of-hand-drawn-and-stylized-effects-animation/
- [S] Japanese smoke: interior contour lines plus a shadow tone. The interior-line colour must differ from the shadow colour, or the structure disappears. Tiers (white, blue, yellow) slide separately to make rising smoke from one key drawing. https://genkosha.pictures/movie/19091928111
- [S] Two-tone shading implies density. That suits heavy smoke and explosions, but it fights the transparency of light dust. https://draw.love-ink-llc.com/animatefx/BCAFXContent/BCAFX_Level-02/0203_07_ImpactDust.html
- [S] Fire is a yellow interior inside an orange outer shape. Use no outlines, or yellow ones, on far shots. http://flashfx.blogspot.com/2015/06/12-fire.html
- [S] Cartoon Saloon *Wolfwalkers* scent trails: about three strands weave together, and where they overlap the colour is darker ("almost Cubist"). This is a flat-tone way to show depth. https://www.indiewire.com/awards/industry/wolfwalkers-cartoon-saloon-wolfvision-oscar-nomination-1234629754/
- [H] Default to 3 tones per effect: base, shadow (on the side away from the key light) and lit rim or core. Allow 4 only for hot cores (fire or explosions).

### 1.5 Life cycle

- [S] Game VFX timing has three parts:
  - **anticipation:** charge, gather;
  - **climax:** very fast, brightest values;
  - **dissipation:** the aftermath, such as embers or heat marks.
  - A longer aftermath makes an effect feel less dangerous.
  - https://www.skillshare.com/en/classes/visual-effects-for-games-in-unity-beginner-to-intermediate/613101730
- [S] Riot's timing section covers anticipation, dissipation and "subdued outros". It fades through **value, hue, opacity or size**, not opacity alone. https://www.deck.gallery/league-of-legends-2017/
- [S] Sprite-sheet guidance: readable start, buildup, peak, dissipation and an **empty tail**. Use one-shot timelines for impacts, and loop only when the first and last states truly match. https://www.framesprite.com/guides/game-vfx-sprite-sheet-generator
- [S] In the Tuts+ explosion, frames 1–5 are an incoming stretched shape and frame 6 is the impact. Frame 7 is peak mass, where holes are added as weak links. In frames 8–12 the holes widen and the bits spread out and vanish.
- [S] Studios greybox the timing (placeholder shapes for anticipation, impact and fade) before any art. It is the cheapest place to fix the feel. https://sunstrikestudios.com/en/blog/vfx-for-games/

### 1.6 Overlap and secondary breakup

- [S] Offset blast, smoke, fire and debris so they never peak on the same frame (Flash FX "Explosions").
- [S] Layer puffs with staggered starts about 4–5 frames apart. Nest symbols (puff, cloud, group, cluster) to build complexity from a few drawings. http://flashfx.blogspot.com/2008/12/2-smoke.html
- [S] Avoid having all the movement happen at the same time (fire). https://www.skillshare.com/en/classes/traditional-animation-how-to-animate-fire/10453438
- [S] Use at least 2 dust layers, and 3 or more for large or full-screen dust, for volume (Love-Ink).
- [S] Splashes create secondary splashes when the water lands (Lesterbanks). Debris bounces or skids on landing (Flash FX "Explosions").

### 1.7 Simplification parity with characters and backgrounds

- [S] Match the effect's style to your characters and backgrounds before animating. http://flashfx.blogspot.com/2008/12/2-smoke.html
- [S] The Third Floor kept effects "inherently flat and two dimensional" and avoided over-compositing. DreamWorks aimed to make every effect look "100% 2D animated". (VFX Voice)
- [S] Team Cherry describes Hollow Knight's style as "simple, near-monotone" traditional 2D. Dynamic lighting and particles ground the sprites. https://www.teamcherry.com.au/blog/introducing-hollow-knight ; https://www.pcgamer.com/hollow-knights-charming-art-sets-the-bar-for-hand-drawn-games/
- [S] Cartoon Saloon print texture: in woodblock prints "you never get a flat form of colour". Textures carry holes and degradation. https://vfxvoice.com/cartoon-saloon-running-with-wolves-in-wolfwalkers/ (via search summary)
- [H] Parity rule: an effect may not have more tones, finer edge detail or more anti-aliased softness than the most detailed character on screen. Its stroke weight should be within ±25% of the character's line weight. If characters have no outline, effects have none.

---

## 2. Timing

### 2.1 Ones, twos and threes

- [S] Mix ones and twos. All-ones looks "smooth and gooey" and loses snap. Animate the blast on ones and the dissipation on twos, with small spacing at the end. http://flashfx.blogspot.com/2008/12/2-smoke.html
- [S] Impact dust follows a ladder: the impact on 1s, a brief transition on 2s, then a slow dissipation on 4s, 8s, 16s, 32s and longer holds (Love-Ink).
- [S] Fortiche drew *Arcane*'s FX at **12 fps (on twos)** over characters at 24 fps, which reads as staccato. Fast action uses hand-drawn smears and streaks instead of CG motion blur.
  - https://www.redsharknews.com/why-netflixs-arcane-looks-so-good-how-fortiche-ramped-up-the-animation-pipeline
  - https://wherecreativityworks.com/arcane-the-blurring-of-2d-and-3d/
- [S] *The Mitchells vs. The Machines* played particles and debris on twos for a hand-made feel. (VFX Voice)
- [S] Anime averages "on threes" (about 8 drawings per second). Action rises to twos or ones, and holds stretch to fours or fives. https://www.animenewsnetwork.com/encyclopedia/lexicon.php?id=61
- [S] Fire should be fast and flickery, changing shape every one or two frames (Flash FX "Explosions").
- [S] Fire Emblem (GBA) holds key poses for silhouette. The contact frame is held for at least 8 frames. One documented swing is a build of 3-3-3-4, an anticipation of 1-1-1-3-10, and a strike of 1-1-2. https://lost-worlds.neocities.org/blog/2024/10/20/fire-emblem-animation/
- [H] Defaults at 24 fps (double the frame counts at 48, scale ×1.25 at 30):

| Element | Step | Lifetime |
|---|---|---|
| Muzzle flash | 1s | 2–3 frames |
| Flash / impact frame | 1s | 1–2 frames |
| Spark | 1s | 4–12 frames |
| Fire flicker | 1s or 2s (2s for stylised) | — |
| Explosion blast | 1s | 4–8 frames |
| Explosion smoke | 2s, then holds | 24–72 frames |
| Gunsmoke | 2s | 18–40 frames |
| Dust | 1s, 2s, then 4s | 12–48 frames |
| Rain | 1s | 3–4 frame cycle |
| Volcanic plume | 3s or 4s | multi-second cycle |

### 2.2 Spacing and easing

- [S] Smoke leaves fast and slows sharply, so use a strong ease-out. Large jumps between the first drawings, small ones at the end (Flash FX "Explosions" and "Smoke"). Weighting the spacing toward the largest-volume drawing gives a punchy burst. Even spacing gives a constant-speed dissipation.
- [S] Debris follows ballistic arcs: fastest at the blast, slow at the apex, speeding up as it falls. Smaller pieces travel farther and faster. Spinning chunks get short trail lines (Flash FX "Explosions").
- [S] A splash hangs at its apex (Lesterbanks).
- [H] Curves:
  - **Explosion and puff expansion:** expo-out with radius r(t) = R·(1−e^(−k·t)), k ≈ 6–10 per lifetime.
  - **Smoke drift:** linear or slightly accelerating upward, with the buoyancy term in §3.
  - **Debris:** true parabola with no ease.
  - **Flash:** instant on, then a 1–3 frame decay.

### 2.3 Example frame counts

- [S] Flash FX smoke blast: 12 drawings on 1s, a short version of 30 frames and a slow version of 130 frames. Dust or smoke cycles: 18 frames short, 130 frames long. http://flashfx.blogspot.com/2008/12/2-smoke.html
- [S] Tuts+ smoke waves run 11 and 16 frames. The explosion impact runs 12 frames after the hit.
- [S] Commercial muzzle flashes are 2, 3, 5, 8 or 12 frames. Machine-gun loops are 8 frames (Castor Studios, OpenGameArt; see above).
- [S] Rain cycles: 3 frames is enough (Clip Studio), and 4 frames is the "gold standard" (BudgetPixel). A scrolled-texture loop crosses the screen in about 1 s at 24 fps. https://tips.clip-studio.com/en-us/articles/8485

### 2.4 Designed variation

- [S] Repeating the same arc pattern around a whole cloud gives the "popcorn" mistake. Fix it with controlled randomness (Love-Ink).
- [S] Pixar varied each poof's wait before subdividing with a modified power-law distribution (VFX Voice). Most pieces split early and a few hang on long. That is designed, not uniform, randomness.
- [S] Reuse is legitimate when each copy is varied by scale, rotation, flip, squash and stretch and timing offset (Flash FX "Smoke"). Fire Emblem reuses and recolours spell frames. https://feuniverse.us/t/spell-animation-archive-lets-have-more-of-them-project/318
- [H] Sample sizes and lifetimes from skewed distributions (power law or log-normal), not uniform ones. Rule: one hero piece, a few mediums and many smalls, in roughly a 1 : 3 : 9 ratio.

### 2.5 Cycles and hiding the loop

- [S] Fire loop: copy frame 1 to the end with onion skin on, so the break-offs hook up. Keep the base no larger than in the original drawing. Let the flickering parts reverse direction (Flash FX #12).
- [S] Build several short loops (core, flicker, ember), offset in time with phase shifts, to avoid a mechanical repeat. https://tips.clip-studio.com/en-us/articles/7688 (via search summary)
- [S] Rain: wrap a streak back to the top at a slightly offset x. Mirror-tile a texture for a seamless vertical scroll (BudgetPixel, Clip Studio #8485).
- [H] Use loop lengths that are co-prime across layers (for example 17, 23 and 29 frames), so the combined pattern repeats only after their LCM. Loop over a periodic noise domain, sampling noise on a circle of radius ρ parameterised by 2π·t/T, so it closes seamlessly.

### 2.6 Scale and speed

- [S] Gilland vol. 1 discusses "scale and perspective" before timing (Parkablogs review).
- [S] A longer aftermath reads as less dangerous, and duration signals importance (Skillshare Unity VFX; Riot tip 10).
- [H] Apparent speed falls as size rises. A rough rule: screen-space speed ∝ size^(−0.5), and lifetime ∝ size^(0.5). A plume 10× bigger moves its silhouette about 3× slower and lives about 3× longer. A volcanic column should move under about 1–2% of frame height per frame. A gun puff can cover 10–20% of frame height in its first 3 frames.

---

## 3. Physics cues

- [S] Smoke exits fast, decelerates quickly, is turbulent, is pushed by surrounding air, and dissipates. https://www.skillshare.com/en/classes/traditional-animation-how-to-create-smoke-effects/2084494770
- [S] Energy spreads along boundaries, such as smoke along a ceiling (Gilland excerpt). Vol. 2's terms ("COOL AIR", "air currents", "hot and cool") point to a hot-rises, cool-sinks model.
- [S] Water is governed by density, force, gravity, viscosity and after-splash (Parkablogs). Water and fire share fluid principles (Lesterbanks).
- [S] Debris follows ballistic arcs with bounces or skids. Sparks are pulled toward a single gravity angle (Flash FX; Boris FX).
- [S] Rain falls at one wind angle across the whole shot (BudgetPixel).
- [S] Hollow Knight: on damage, the ambient light dims while nearby light sources stay bright. Particles fall with free rotation. https://www.pcgamer.com/hollow-knights-charming-art-sets-the-bar-for-hand-drawn-games/
- [S] Anime impact or flash frames last 1–2 frames, sometimes 3. Overusing them makes them read as flicker.
  - https://blog.sakugabooru.com/glossary/impact-frames/
  - https://3dxdev.com/assets/impact-frames-anime-hit-effects-for-unreal-engine-5/
- [S] Dust treatments: a subtle rim light on top, darkness along the bottom, and a ground shadow (Love-Ink).
- [S] Photosensitivity:
  - WCAG 2.3.1 allows no more than 3 general or red flashes in any 1 s, unless the flash is below the area threshold (about 25% of any 10° visual field).
  - A TV Tokyo guideline (via Anime Stack Exchange) says no more than one flash per 1/3 s.
  - https://w3c.github.io/wcag21/understanding/three-flashes-or-below-threshold.html
- [H] Buoyancy and drag model for smoke: v' = −k_d·(v − w) + b·ŷ. Here w is the scene wind vector, b is buoyancy (positive for hot smoke, falling as it cools), and k_d is drag (high for dust). Puff radius grows as r ∝ age^0.5 after the initial burst.
- [H] Light interaction:
  - A muzzle flash or explosion **must** add a scene-light event for 1–3 frames: raise the exposure of nearby surfaces and add a rim on characters facing the source. The light falls off with distance.
  - Fire adds a flickering, warm, low-amplitude light (±5–10% luminance) on nearby surfaces.
  - Smoke between the source and the camera darkens and desaturates whatever is behind it.
  - The shadow tone on smoke and dust must face away from the scene's key light.

---

## 4. The "stock FX" trap and the professional fixes

| Trap | Why it reads cheap | Fix | Label |
|---|---|---|---|
| Generic particle spray (uniform random directions and sizes) | No path of action, no hierarchy | Give the effect a direction and purpose. Use one primary mass plus subordinate secondaries. | [S] Gilland via Google Books / Parkablogs; Riot primary vs secondary |
| Uniform circles / same arc everywhere | "Popcorn" | Use lobes of varied size and controlled randomness on the outline. Merge circles into one silhouette (smooth union) instead of drawing separate dots. | [S] Love-Ink |
| Same puff copy-pasted | The repeat is visible | Vary scale, rotation, flip, squash and stretch, and timing for every instance. Better: re-seed the generator per instance. | [S] Flash FX "Smoke" |
| Glow on everything | Value range collapses, so nothing reads as important | Keep glow for the hot core and the peak frame only. Avoid pure white. Size, value and saturation scale with importance. | [S] Riot tips 1–5 |
| Constant linear opacity fade | Looks like a dissolve, not a dissipation | Dissipate by **subdividing and shrinking** shapes, by thinning edges, or through value, hue or size. If opacity changes at all, apply it late, with a non-linear curve. | [S] Pixar via VFX Voice; Riot timing; Tuts+ "disappear: shrink" |
| Everything peaks together | Mechanical | Offset the components' peaks, and stagger puffs by 4–5 frames. | [S] Flash FX |
| Ignores scene light | Pasted-on look | Put the shadow tone on the side away from the key light, add a flash-lit environment frame, and have fire cast flicker light. | [S] Love-Ink rim/shadow; Hollow Knight lighting. [H] rule |
| Smooth on ones with CG motion blur on a drawn show | Style mismatch | Animate on twos or threes with drawn smears. | [S] Arcane, Mitchells, Flash FX "gooey" |
| Twinning / symmetric flames | Reads as computer-made | Use asymmetric tongues with staggered timing. | [S] Johannes Fast (Skillshare fire) |
| Lingers too long | Clutter, and makes the moment feel less dangerous | Short effects, with an outro shorter than the rest of the beat. | [S] Riot tip 10; VFX Apprentice |
| Over-composited, soft gradients on a flat show | Breaks parity | Keep 2–3 flat tones, and match the line weight to the characters. | [S] Third Floor and DreamWorks via VFX Voice |
| Flash every hit | Flicker; seizure risk | Allow no more than 3 flashes per second, and use flash frames only on key impacts. | [S] WCAG 2.3.1; 3dxdev |

---

## 5. Implementation for code vectors (SVG, deterministic)

### 5.1 Determinism

- [H] Every effect is a pure function `fx(params, seed, t) → SVG`. It holds no state between frames and uses no `Math.random`. Use a counter-based hash PRNG, such as `hash32(seed, instanceId, channel)` (for example mulberry32 or splitmix32 seeded by xor/multiply). Rendering frame N must then not depend on having rendered frame N−1.
- [H] Simulate ballistics analytically: `p(t) = p0 + v0·t + ½·g·t²`, with drag through the closed form `v0·(1−e^(−kt))/k`. Do not integrate step by step. If integration is unavoidable, precompute it once per seed at a fixed dt and cache it by seed.
- [H] Quantise time to the step: `tq = floor(t·fps/step)·step/fps` for effects on twos or threes. Generate shapes from `tq`, so a held drawing is byte-identical across its frames. Lint can check that.
- [H] Keep each instance's seed fixed across its whole lifetime. Use a separate "boil" channel seeded by `(seed, floor(t·fps/step))` for line wobble, so the boil changes only on drawing changes.

### 5.2 Shape recipes

- **Lobed blob (smoke, dust, plume)** [H, using the smooth-union idea from https://iquilezles.org/articles/smin/]:
  1. Place N = 3–7 circles. Draw their radii from a skewed distribution: one big lobe, the rest at 0.3–0.7 of its size.
  2. Build the outline as a polar function r(θ) = max over lobes, using a smooth-max, or march the SDF smin of the circles.
  3. Add low-frequency noise: r(θ) += A·fbm(cos θ, sin θ, seed, tq), with A ≈ 4–8% of the radius and 2–3 octaves.
  4. Sample 24–48 points and fit Catmull-Rom curves converted to cubic Béziers.
  5. Add a shadow lobe: offset the same outline away from the light by 8–15% of the radius and clip it to the main shape.
  6. Add a lit rim: a thin inner offset band on the light side.
  7. Dissipation: when age > split_age(i), which comes from a power-law draw, replace the lobe with 2–3 children at 0.5–0.7 of its radius, each with its own drift. Shrink the leaves to zero.
- **Flame tongue (fire)** [H, from flashfx S/C-curve doctrine]:
  1. Each tongue is a pair of cubic Béziers from base points (x0 ± w) to a tip. The tip's offset follows an S-curve that shifts to a C-curve over time. Drive it with `sin(phase + travel)` along the height, so the bend travels upward.
  2. The width tapers with height on a power curve of about 1.5–2.
  3. Pinch-off: at a chosen height, narrow the neck to zero over 2–3 drawings. The detached piece is a teardrop that keeps rising, shrinks over 2–4 drawings and pops.
  4. Use 3 nested tongue sets (outer dark, mid, hot core) with phase offsets. The base never grows past the key drawing.
- **Explosion** [S structure / H recipe]:
  1. Frames 0–1: flash, a star polygon with 5–9 uneven spikes, plus a scene light event.
  2. Frames 1–6: a hot core of fire tongues inside expanding lobes on an expo-out curve.
  3. Frames 3–12: the smoke lobes darken over the fire.
  4. From frame 2: debris on parabolas, the smallest fastest, with spin and short trails.
  5. Frames 12–60+: the smoke subdivides and drifts with the wind.
- **Droplet arc and crown** [H, from the Lesterbanks phases]:
  1. The sheet is a closed path between two Bézier arcs, thick at the base and thin at the rim.
  2. The rim breaks into "fingers" (tapered triangles), each ending in a bead (circle).
  3. The beads detach and follow parabolas. Some are captured by secondary splashes on landing.
  4. Hang time at the apex is 20–30% of the airborne life.
  5. Add the elliptical ripple: 2 rings, the inner one delayed by 3–4 frames.
- **Rain** [S/H]:
  1. Each streak is a line segment of length L = v·shutter, all at one wind angle.
  2. Use 3 depth layers: far is thinner, shorter, lower-opacity and slower.
  3. Wrap positions modulo the frame height, with an x-offset hash on each wrap.
  4. Splash: a 3–4 frame cup and droplet sprite, plus a ripple at the impact.
- **Sparks** [S/H]:
  1. Use 3 primary paths, each a polyline sampled backwards along the parabola for the trail length, and 2–4 auxiliaries per primary that die early.
  2. Stroke width tapers to 0 at the tail.
  3. The colour runs from near-white at the head to orange at the tail.
  4. One soft glow at most, on the primaries' heads only.
- **Muzzle flash** [H]:
  1. Frame 1: a petal or star polygon along the barrel axis, plus side petals.
  2. Frame 2: 60–80% of the size with a broken outline.
  3. Frame 3: optional fragments.
  4. Add a light event on frames 1–2 and hand off to the gunsmoke on frame 2.
- **Wind streaks** [H]: tapered strokes along a single direction field. Animate them with `stroke-dasharray` and `dashoffset`, so the head leads and the tail trails, with a lifetime of 8–16 frames.
- **Ink splat** [H]:
  1. A central blob from the lobed recipe with low noise.
  2. 6–14 radial fingers, as tapered Bézier spikes of varied length on a power-law distribution.
  3. Satellite dots along each finger's direction, getting smaller with distance.
  4. Timing: the fingers shoot out in 2–3 frames on 1s, then hold. Optional drips follow gravity on 2s.

### 5.3 Fast motion: smears and sub-frame blur

- [S] *Arcane* used drawn smears instead of CG motion blur. Riot recommends blurring shapes as they travel, to show direction and power.
- [H] Vector smear: for a fast piece, draw the convex hull or a capsule between its positions at t−Δ and t, with Δ = shutter × frame_time and a 180° shutter = 0.5 frame. Taper the tail to 30–50% of the width. If the displacement per frame is more than 1.5× the piece's size, also draw 1–2 "multiples" (ghost copies at 50% and 25% tone) along the path.
- [H] True sub-frame blur, for glows only: render K = 4–8 sub-samples of the same seeded function at t + i·Δ/K and average them. This is deterministic because fx is pure.

### 5.4 Layering and light coupling

- [H] Order the layers back to front: back haze, then rear smoke, then the light event, then fire or core, then front smoke, then debris and sparks.
- [H] Light event API: every flash-type effect emits `{pos, color, intensity(t), radius}`. The scene renderer must consume it, for example as a multiply or screen overlay on backgrounds with radial falloff, plus a character rim. The lint in §6 checks that this consumption happens.
- [H] Scene light vector: each effect receives `lightDir`, and its shadow-lobe offset must point along `−lightDir`.

---

## 6. Measurable checks for an `fx-lint`

All checks are [H] unless a threshold quotes a source.

| # | Check | How to measure | Pass threshold (24 fps) |
|---|---|---|---|
| 1 | Identical-instance repetition | Hash each instance's normalised path (remove translation and uniform scale, round coordinates to 0.5 px) per frame. Count duplicates among instances alive at the same time. | No more than 2 identical instances on screen at once. No instance identical to another after removing scale and rotation (Flash FX's "vary every copy"). |
| 2 | Uniform-size spray | Coefficient of variation (CV) of the radii of instances spawned together | CV ≥ 0.35. Size distribution skewness > 0.5 (few big, many small). |
| 3 | Popcorn outline | Variance of the curvature peaks along the outline. Spacing CV of lobe bumps. | Lobe spacing CV ≥ 0.25 (Love-Ink "controlled randomness"). |
| 4 | Opacity curve shape | Fit each instance's opacity(t) | Fail if linear (R² > 0.98 against a line) **and** it is the only dissipation channel. Require at least one of these to change over the last 40% of life: area (shrink or subdivide), tone, or piece count (Pixar/Riot). If opacity is used, it stays ≥ 0.8 for the first 50% of life. |
| 5 | Tone count | Unique fill colours per effect group after ΔE2000 < 3 merge | Count of 2–3. 4 allowed only for a fire or explosion core (Spider-Verse, Bad Guys two-tone). No gradients unless the scene style uses them (parity). |
| 6 | Scene-light alignment | Vector from the effect's base centroid to its shadow-tone centroid | Angle to `−lightDir` ≤ 45°. |
| 7 | Light event coupling | For each flash-type effect, background luminance near the source on frames f0…f0+3 | A mean ΔL* ≥ 5 on 1–3 frames, then a return to baseline within 4 frames. |
| 8 | Flash safety | Frame-to-frame luminance transitions above 10% over more than 25% of the screen | No more than 3 per 1 s window (WCAG 2.3.1). Aim for no more than 1 per 8 frames (TV Tokyo). |
| 9 | Lifetime ranges | Birth-to-last-visible per type | Muzzle flash 2–3 f; flash/impact frame 1–2 f; spark 4–12 f; impact dust 12–48 f; gunsmoke 18–40 f; explosion smoke 24–90 f; rain splash 3–5 f; ink splat burst 2–4 f, then hold. Fail if outside ×0.5–×2. |
| 10 | Peak staggering | Frame of maximum area per component (blast, fire, smoke, debris) | No two components peak on the same frame. Minimum gap 2 frames (Flash FX). |
| 11 | Step consistency | Count changed drawings | Effect drawings change only on the declared step (2s or 3s). The smoke tail may hold for 4 frames or more. No drawing stays the same for longer than 32 frames while visible, unless declared a hold. |
| 12 | Ease check | Displacement per frame of the expanding front | For explosions and puffs, displacement in the first 20% of life ≥ 3× displacement in the last 50%. For debris, vertical acceleration is constant (±10%). |
| 13 | Wind consistency | Mean drift direction of all smoke, rain and streak elements in the shot | Within 20° of the scene `windDir`. Rain angle variance < 3°. |
| 14 | Scale-speed | Silhouette speed vs bounding size per effect | Size-normalised speed s·size^0.5 lies within ×2 of the type's reference value. Large plumes do not move faster than small puffs. |
| 15 | Glow budget | Area with blur or glow filters vs total effect area | No more than 15% of the effect area, and glow only on the core or peak frames (Riot). |
| 16 | Parity | Effect stroke width vs character stroke width. Count of effect tones vs character tones. | Stroke ratio between 0.75 and 1.25. Effect tones no more than character tones + 1. |
| 17 | Twinning | Mirror-symmetry score of the flame or splat silhouette about its vertical axis (IoU of the shape and its mirror) | IoU < 0.85. |
| 18 | Determinism | Render frame N twice, alone and after rendering 0..N−1 | Byte-identical SVG. Held frames are byte-identical. |
| 19 | Loop seam (cycles) | Frame 0 vs frame T, and the velocity across the seam | Shape IoU ≥ 0.95 and velocity continuity within 20%. Fail one-shot effects that loop (FrameSprite). |
| 20 | Empty tail | Last frames of a one-shot | The effect ends at area 0 (no pop-off of visible pieces), unless a declared residue such as a scorch mark, puddle or splat remains. |

---

## 7. Gaps and next sources to read

- Gilland vol. 2, chapters 3–5 (splash, fire, explosion). Borrow it through Perlego or Internet Archive to replace [H] frame counts with documented ones.
- The Skull Rock Podcast interview with Ted Kierscey; the Mark Dindal interviews on the TAG blog; Dorse Lanpher's *Flyin' Chunks*.
- The Arcane SyncSketch interview (it was returning 503): https://blog.syncsketch.com/creator-stories/arcane-fortiche/
- Kazunori Ozawa's effects series in Japanese, covering fire, water, wind, light, explosions and smoke: https://genkosha.pictures/serialization/anine-effect
- Sakugabooru "effects" and "smoke" tags for frame-stepping reference.
- The Riot VFX Style Guide PDF mirror (realtimevfx thread) for the exact timing slides.
- Video Game Animation Study on Hollow Knight (frame rate, drag): https://annotatedlearning.com/game-studies/animation-hollow-knight/
