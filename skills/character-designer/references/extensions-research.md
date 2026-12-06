# Character-designer extensions: caricature, crowds, animals, era costumes

Research date: 2026-10-21. Scope: vector characters drawn in code (fframes/SVG) for the history, politics, tech-history and movie channels.

**Labels:** [S] = documented in the linked source. [H] = heuristic: a working rule derived for our pipeline, not stated by a source. Quotes are kept short and the rest is paraphrased. This is not legal advice. Before publishing anything risky about a living person, get a lawyer to review it.

---

## 1. Caricature of real public figures

### 1.1 How professionals find likeness

- [S] **Exaggerate what is already distinctive.** Tom Richmond (MAD) says the job is to find what makes a face unique and push those relationships further. Giving a small-nosed person a huge nose is *distortion*, not exaggeration. https://www.tomrichmond.com/how-to-draw-caricatures-1-the-5-shapes/14/02/2008/
- [S] **Relationships matter, not single features.** Richmond: "Exaggeration in caricature is all about the relationships of the features." Eyes that are wide in absolute terms can still be drawn small if the face is huge. https://www.tomrichmond.com/how-to-draw-caricatures-eyes/30/06/2008/
- [S] **The T-zone and "action and reaction."** Eyes plus nose form a "T" that can bend into a Y or an arrow. Richmond's pulley analogy: spread the eyes and the nose shortens and the head widens; lengthen the nose and the eyes move together. When eyes and nose are compressed, the extra space moves to between the nose and mouth. https://www.tomrichmond.com/how-to-draw-caricatures-relationship-of-features/21/02/2008/
- [S] **The 5 shapes.** Head shape is "Shape 1" and the other features orbit it. Classic proportions are the baseline you push away from. Richmond's book adds the "Law of Constant Mass" (if one part grows, another shrinks). https://www.tomrichmond.com/how-to-draw-caricatures-head-shapes/11/03/2008/ , https://www.goodreads.com/en/book/show/12933728
- [S] **The mouth is measured against the eyes.** Mouth width is compared with the eye centres, and mouth position with its distance to the nose and chin. https://www.tomrichmond.com/how-to-draw-caricatures-mouths/21/01/2011/
- [S] **Jason Seiler** (from his Schoolism class notes): the eyes and mouth matter most, then head shape. Think "inner face vs outer face." Compare faces side by side. Flip the reference upside down to stop symbolic drawing. Every feature must follow the exaggeration together. "Don't distort, exaggerate." Likeness comes first. https://easeljockey.wordpress.com/2011/02/03/caricature-class-notes/ ; Seiler says he paints his impression and does not copy the photo: https://design.tutsplus.com/tutorials/paint-a-professional-caricature-portrait-in-photoshop--psd-12500
- [S] **Sebastian Krüger** often skips the obvious features in favour of subtler ones. He researches subjects through interviews, biographies, photos and video, and keeps testing how far a face can go and still be recognisable. https://linesandcolors.com/2010/08/18/sebastian-kruger/ , https://draxgallery.com/artists/61/
- [S] **David Levine** drew "macro-headed" figures with oversized heads, cross-hatched, so the famous looked peculiar. Nixon was his subject 66 times. https://en.wikipedia.org/wiki/David_Levine , https://www.nybooks.com/articles/1998/06/25/funny-faces/
- [S] **Al Hirschfeld** worked with economy of line, using single flowing lines and "seeing in lines." This is directly relevant to stroke-based SVG. https://artisticmiscellany.com/2016/02/20/al-hirschfeld-the-celebrated-american-caricaturist/
- [S] **Spitting Image (2020).** Sculptor Jethro Crabb worked from caricature drawings, mostly by Adrian Teal. He kept the large forms as "large flat planes and simple shapes." The likeness of one figure clicked only when he moved the ears higher, so feature *placement* carried the likeness. https://gurneyjourney.blogspot.com/2020/12/creating-spitting-image-characters.html
- [H] **For vectors,** identity is carried in this order: (1) head silhouette plus hair mass, (2) T-zone geometry, (3) one signature accessory or prop (glasses, hat, hairline), (4) colour. Test the head as a solid black fill at 64 px. If it doesn't read, fix the silhouette before touching detail.

### 1.2 How many features to push, and by how much

- [S] Neither Richmond nor Seiler gives a fixed number. Richmond's exercise is: sketch a first impression, compare it with the "normal" template, then redraw with the differences exaggerated. https://www.tomrichmond.com/how-to-draw-caricatures-relationship-of-features/21/02/2008/
- [S] Seiler warns against pushing so far that you lose the subject's "character". https://design.tutsplus.com/tutorials/paint-a-professional-caricature-portrait-in-photoshop--psd-12500
- [H] **Our rule:** push 1 primary relationship hard (+25-40% away from the classic proportion), 1-2 secondary ones moderately (+10-20%), and let the rest compensate (Constant Mass). Never push a feature *against* its real direction.
- [H] **Parametrise the face:** store eye spacing, T-length, jaw width, head aspect, hairline and mouth width as deltas from a neutral template, with an `exaggeration` scalar from 0 to 1. Run an A/B check at 0.6 and 0.9 and pick the strongest version that a cold viewer still names correctly.

### 1.3 Working from multiple photos

- [S] Richmond: one good observation can carry a caricature ("More than one is better, but just one will suffice"). https://www.tomrichmond.com/how-to-draw-caricatures-relationship-of-features/21/02/2008/
- [S] Krüger researches widely with photos and video. https://linesandcolors.com/2010/08/18/sebastian-kruger/
- [S] The *Our Cartoon President* animators pinned close-up photos of features, such as Ted Cruz's mouth, around their desks. https://collider.com/our-cartoon-president-season-1-dvd-review/
- [H] **Protocol:** gather 8-15 photos covering front, three-quarter and profile, a range of ages if the period matters, and both neutral and talking expressions. Note the features that stay constant across all of them; those are the ones to exaggerate. Ignore lens distortion from wide-angle selfies. Video shows habitual expression and head tilt, which is often the best "tell."

### 1.4 Legal and ethical limits

**United States**
- [S] *Hustler v. Falwell* (1988, unanimous). A public figure cannot recover for emotional distress over a parody unless it contains a false statement of fact made with actual malice. Parody that cannot reasonably be read as stating facts is protected. The Court cited Nast's cartoons of Boss Tweed. https://www.law.cornell.edu/wex/hustler_magazine_inc_v_falwell_(1988) , https://www.oyez.org/cases/1987/86-1278
- [H] **The defamation risk** is a piece that *could* be read as fact: realistic rendering, a news-style frame, invented quotes presented as real, or claims of crimes. Keep the satire obviously unreal and label invented dialogue.

**Europe**
- [S] ECtHR, *Vereinigung Bildender Künstler v. Austria* (2007). Satire, by its exaggeration and distortion, "naturally aims to provoke," so any interference needs particular care. Politicians must tolerate wider criticism. Article 10 was violated. https://globalfreedomofexpression.columbia.edu/cases/vereinigung-bildender-kunstler-v-austria/
- [S] CJEU *Deckmyn* C-201/13 (2014). Under copyright, a parody must evoke an existing work, be noticeably different, and express humour or mockery. Where a parody conveys a discriminatory message, the original rightsholders may legitimately object. This matters if we parody an existing artwork or poster. https://ipcuria.eu/case?reference=C-201/13
- [S] EU AI Act Art. 50(4), in force from 2 Aug 2026. Deepfakes must be disclosed. For "evidently artistic, creative, satirical" works the duty is *reduced*, not removed: disclose in a way that doesn't hamper the work. https://www.mccannfitzgerald.com/knowledge/data-privacy-and-cyber-risk/ai-transparency-european-commissions-guidelines-on-article-50-part-2-deployer-obligations , https://www.srd-rechtsanwaelte.de/en/blog/deepfake-labelling-under-the-ai-act-what-the-new-eu-guidance-clarifies
- [H] Stylised vector caricature is generally not a "deepfake," since it doesn't resemble the real person realistically. A **cloned voice** of a real politician might be, so treat voice as the risk vector.

**Platforms (YouTube)**
- [S] **Harassment policy.** It bans prolonged insults based on intrinsic attributes, including protected group status *and physical attributes*. Exceptions can apply for educational, documentary or artistic content and for debate about powerful people such as officials and CEOs, but satire is "NOT a free pass." https://support.google.com/youtube/answer/2802268 , https://www.npr.org/2019/12/11/787165948/youtube-announces-new-anti-harassment-policy-to-fight-racial-gender-lgbtq-abuse
- [S] **Altered or synthetic content.** Disclosure is required for realistic depictions of real people. Clearly unrealistic or animated content is exempt. A cloned real voice may still trigger the label. https://blog.youtube/news-and-events/disclosing-ai-generated-content/
- [S] The hate-speech policy allows content that satirises hate speech, but not hate itself. https://support.google.com/youtube/answer/2801939

**Ethical rules for the skill [H]**
- Exaggerate the *public persona and actions*: posture, gestures, signature props, policy symbols. Don't make the joke about race, ethnicity, religion, disability, gender identity or weight-as-insult.
- Skin tone stays true to the reference. No ethnic stereotype shorthand.
- The style stays unmistakably cartoon: flat fills and stylised eyes, with no photoreal textures.
- Don't depict real people in sexual content or mock death or injury. The YouTube policy explicitly bans the latter for identifiable individuals.
- Be even-handed across parties. On the politics channel, apply the same exaggeration scalar to all leaders.
- Don't use a voice clone of a real person. Use a sound-alike-free narrator or a credited impressionist.

### 1.5 How political cartoon shows stay consistent

- [S] *Our Cartoon President* (Showtime 2018) grew out of Tim Luecke's *Late Show* tests in Adobe Character Animator. Rigging limits shaped the designs. It had a character-design lead (Rob Chandler) plus designers, and the team grew to about 100 animators. https://collider.com/our-cartoon-president-season-1-dvd-review/ , https://blog.adobe.com/en/publish/2016/09/26/cartoon-donald-trump-late-show-with-stephen-colbert
- [S] *Tooning Out the News* used Character Animator because it is "effective at quickly manipulating front-facing characters," which suits the cable-news look. https://www.awn.com/animationworld/even-pandemic-cant-stop-politics-being-funny-tooning-out-news , https://variety.com/2020/tv/features/tooning-out-the-news-politics-animation-coronavirus-interview-1234578990/
- [S] *Spitting Image 2020* made each puppet from a single set of caricature drawings by one main caricaturist, with simple planes throughout. https://gurneyjourney.blogspot.com/2020/12/creating-spitting-image-characters.html
- [H] **Takeaways for the skill:** one "model sheet" per real person stored as code parameters, made up of the neutral template, deltas, a palette and a signature-prop list. Use one caricaturist voice (one set of shape rules) across the whole cast. Limit to the views the rig supports (front, three-quarter, profile), as these shows did. Use a shared body and head-ratio system so leaders sit in the same world.

---

## 2. Crowds and armies

### 2.1 Studio practice

- [S] **Disney *Mulan* (1998).** The proprietary *Attila* crowd system, which built on the *Lion King* wildebeest work, drove the Hun charge using **hand-drawn character cycles on cards** rather than CG, because cards fit the 2D look better and there weren't resources for full CG cycles. Artists painted density onto the layout as a projection map (transparent for fewer people, opaque for more). The system mixed and matched horses, riders, hats, jackets and weapons, and directors could edit individual characters. Cards could tilt about 60° before reading as flat. https://beforesandafters.com/2020/09/26/the-cg-side-of-the-animated-mulan/ ; popular sources cite about 2,000 Huns and 2,000 horses (secondary): https://www.buzzfeed.com/sam_cleal/mulan-facts-that-might-surprise-you
- [S] **Cartoon Saloon *Wolfwalkers*.** Townspeople are "an extension of the background," flatter and more stylised because their action was limited, in a 17th-century woodcut style with colour stripped back to blacks and reds. https://www.indiewire.com/video/wolfwalkers-filmmaking-team-animation-styles-1234612162/ , https://www.indiewire.com/awards/industry/wolfwalkers-cartoon-saloon-oscar-nomination-animation-1234626601/
- [S] **Hanna-Barbera economy.** Held cels with only the mouth moving, a small cycle (one lower leg) over a background pan, repeated backgrounds, mirrored cels, and layers so only part of a character animates. https://yowpyowp.blogspot.com/2018/06/the-hanna-barbera-tricks.html , https://en.wikipedia.org/wiki/Limited_animation
- [S] **Background characters** stay low-detail: muted palettes, simplified linework, and sometimes literal grey silhouettes (common in anime). https://blog.cg-wire.com/background-characters-animation/
- [S] **Silhouette films:** the foreground is solid black and further planes get paler greys. This is aerial perspective by value. https://en.wikipedia.org/wiki/Silhouette_animation

### 2.2 Avoiding visible clones (perception research)

- [S] McDonnell et al., "Clone Attack!" (SIGGRAPH 2008). **Appearance clones are far easier to spot than motion clones.** Colour variation, random orientation and motion mask cloned models, but cloned motion is spotted whatever body it is on. https://www.scss.tcd.ie/rachel.mcdonnell/papers/Siggraph08.pdf
- [S] McDonnell et al. 2009, "Eye-catching crowds." First fixations land on the **head and upper torso**, and selective colour variation there works as well as full variation. https://www.researchgate.net/publication/231181066_Eye-catching_crowds_saliency_based_selective_variation
- [S] Pražák & O'Sullivan 2011. As few as **three** distinct walk motions can make a crowd look varied, with per-character timing variation. https://www.researchgate.net/publication/221283123_Perceiving_human_motion_variety
- [S] **GPU crowds:** per-instance random colour per material channel, kept within a range; height variation with matching animation speed; impostors far away and full models near. https://www.researchgate.net/publication/220222206_Impostors_Pseudo-instancing_and_Image_Maps_for_GPU_Crowd_Rendering

### 2.3 Recipe for the skill [H, built on the sources above]

- **Base kit:** 3-5 body types (slight, average, broad, tall, child or elderly as the period needs), each with 2-3 action loops (idle-sway, cheer or point, walk or march). Variation goes on head and upper torso first: 6-10 heads, 5-8 hats or helmets, collar or scarf, and a palette of 4-6 *period-dyed* muted colours.
- **Seeded instancing:** `rng(seed + index)` picks the body, head, hat, palette, ±6% scale, ±4° lean, mirror flag, and a cycle phase offset of `rand(0, loopLength)` and speed of ×0.9-1.1. Store the seed so renders are deterministic.
- **No neighbour twins:** reject a sample if any of the 4 nearest neighbours shares the same head+hat+colour.
- **LOD tiers by distance or height on screen:**
  - **T0 hero**, >25% frame height: full character with face rig and the hero colour accent.
  - **T1 near crowd**, 8-25%: simplified face (dot eyes), own loop, muted palette.
  - **T2 mid**, 3-8%: single-colour figure plus head and hat shape, 2-frame bob only.
  - **T3 far**, <3%: a **silhouette band**, one SVG path of merged bumps such as heads, spears and banners, filled with one value lighter than the T2 layer, animated by a slow sine wave on the band edge.
- **Values:** crowd layers get progressively lighter and lower-contrast with distance. The hero is the only saturated hue, or the only one in the accent colour, and has the strongest value contrast and a rim light.
- **Armies:** sell the scale with repeated vertical rhythm (spears, standards) in the T3 band, and break it every 7-12 units with a banner or officer so the pattern doesn't look tiled. Marching uses one loop per rank with a rank-wise phase offset (a "wave"), not random offsets, because real drill is synchronised.
- **Hanna-Barbera mode** for budget shots: hold the crowd still and animate only 10-20% of the figures (a raised arm, a head turn) plus camera drift.

---

## 3. Animals

- [S] **Kurzgesagt birds** began as a shortcut: Philipp Dettmer needed many animals for an evolution tree and made "really basic shapes" with big white eyes. Every team member now has their own bird variant. https://www.forbes.com/sites/danidiplacido/2024/10/24/kurzgesagt-in-a-nutshell-creator-talks-youtube-tiktok-and-optimistic-nihilism/
- [S] **Wolfwalkers wolves:** Federico Pirovano carried each girl's human shape language into her wolf form (Mebh round, Robyn square). The constraint was that they "needed to look like wolves and… like the characters." Wolves were animated in three registers, from graphic and flowing to anatomical. https://www.btlnews.com/crafts/visual-fx/wolfwalkers-animation/
- [S] Aaron Blaise's early wolf concepts tested a middle ground between flat-graphic and realistic, and the film kept the graphic look. https://creatureartteacher.com/wolfwalkers-concept-art/
- [S] Sandra Andersen: stylised graphic characters must still turn in space and not "move like cutouts." https://animationobsessive.substack.com/p/inside-the-look-of-wolfwalkers-with
- [S] **Ken Hultgren** (Disney, *Bambi*), *The Art of Animal Drawing*, organises the subject as construction, then action analysis, then caricature, family by family (horse, deer, cat, dog, bear and so on), with line of action, bulk and "foreleg takes weight." https://archive.org/details/The_Art_of_Animal_Drawing_Construction_Action_Analysis_Caricature_Dover_Art_Inst
- [S] **Silhouette test:** fill solid black. If the character only reads with interior detail, the design is fragile. Most people can identify an animal from its profile outline alone. https://www.waltdisney.org/sites/default/files/2020-05/T&T_Silhouette-final2.pdf , http://characterdesignnotes.blogspot.com/2011/03/use-of-silhouettes-in-concept-design.html
- [S] **Canonical views:** people recognise objects fastest from a preferred view, often three-quarter, but some objects are side-preferred. https://link.springer.com/article/10.1007/s00426-015-0702-9
- [H] **Species-identity checklist for vector animals:** keep these *true* even when everything else is simplified:
  1. Body-mass ratio (head : torso : legs).
  2. Ear shape and position.
  3. Tail shape and carriage.
  4. Muzzle length.
  5. Leg-joint direction, so the hock bends backward.
  6. One species marker (mane, antlers, trunk, hump, stripes).
- [H] Draw quadrupeds in **side or three-quarter-side** view for identification. Avoid front views of four-legged animals in small sizes.
- [H] Simplify anatomy to 3 masses (ribcage, pelvis, head) plus tube limbs. Hide the wrist and ankle detail, but keep the joint *directions*.
- [H] Match the animal's shape family to the channel style: round for friendly or explainer, angular for threat. On the history channel, horses and dogs used in crowds also need 2-3 body types and seeded coat colours, following §2.

---

## 4. Costume systems across eras (one recurring "you")

### 4.1 Keeping identity constant

- [S] Recognition survives costume change through big shapes, proportions, colour placement and one signature element, not through small detail. Keep face structure, skin tone, hair outline, body proportions, core palette and signature object fixed, and design outfits as silhouettes. https://www.neolemon.com/blog/what-makes-good-character-design-unforgettable/ , https://www.nilahmagruder.com/blog/2020/08/02/character-design-and-consistency/ , https://dev.to/code280fox/keeping-ai-characters-consistent-across-poses-outfits-and-scenes-2ggp
- [S] Performers who are recognised across many looks return to "a proportion, a recurring silhouette, or a color they own." https://www.charismatico.com/blog/drag-performance-costumes-bold-fashion-that-celebrates-creativity-and-identity/
- [H] **Identity lock (never changes):** head shape, face template, hair mass outline, eye style, height and proportions, and one **accent colour** placed in the same zone every era (for example a neck-or-chest accent: a Roman tunic clavus stripe, an 1859 cravat, a 1904 tie, a 1940 scarf). Add a **silhouette hook** that is restyled per era but always present, such as a cowlick, a spectacles shape or a particular stance.
- [H] **Variable layer:** garments, headwear, footwear, props and the period palette. Desaturate the period palette around the accent so the accent stays the brightest point.

### 4.2 Research sources

- [S] **The Met Costume Institute:** more than 33,000 objects from the 15th century to today, searchable online. The Met Open Access offers about 400k public-domain images (filter "Public Domain"). Watson Library digital collections hold fashion plates from 1790-1939 and French fashions from 1895-1915. https://www.metmuseum.org/departments/the-costume-institute , https://warwick.ac.uk/fac/arts/arthistory/research/visualresources/open
- [S] **V&A** "Explore the Collections" covers about 1.3M objects, filterable by date, place and "with image," and the V&A calls its dress holding the largest in the world. https://collections.vam.ac.uk/ , https://www.vam.ac.uk/collections/fashion
- [S] **Kyoto Costume Institute** has a free digital archive arranged by decade, from before 1700 to the 2020s. https://www.kci.or.jp/en/archives/digital_archives/
- [S] **Primary visual sources:** period photographs, paintings, fashion plates (often in colour) and surviving garments. Photos are often black and white and rarely show backs, so cross-check against real garments. Newspaper photo and display-ad archives and *Godey's Lady's Book* (1830-1898) are also useful. https://www.musee-mccord-stewart.ca/en/blog/costumes-authentic-period-clothing/ , https://library.knox.edu/c.php?g=187487&p=1238777
- [S] Palettes should respect the dyes available at the time, and the silhouette depends on the right undergarments (for example *Pride and Prejudice* 1995 with soft stays). https://review.gale.com/2025/07/01/regency-fashion-in-modern-media/
- [H] For 1859, 1904 and 1940 use **Library of Congress / national archive photographs** of ordinary people (street, workplace) rather than only the fashion plates, because plates show aspiration and not what most people wore.

### 4.3 The 3-5 signal simplification [H]

Per era, choose 3-5 signals that read at thumbnail size, in priority order: **silhouette volume, then headwear, then one garment line, then one prop, then palette**.

| Era | Silhouette | Headwear | Garment line | Prop | Palette |
|---|---|---|---|---|---|
| Rome (1st c. AD), ordinary citizen | knee-length belted tunic, bare forearms | none (or hood) | vertical clavus stripe | wax tablet/stylus | undyed wool, ochre, madder red |
| 1859 (male, middle class) | long frock coat, narrow trousers | top hat | wide lapel plus cravat | pocket-watch chain | black, brown, bottle green |
| 1904 | sack suit, high starched collar | bowler or boater | high collar line | newspaper or bicycle | grey, navy, cream |
| 1940 | broad-shoulder jacket, high-waist wide trousers | fedora | wide tie | ration book or radio | olive, brown, muted blue |

(The table is a starting heuristic. Verify each row against the sources in §4.2 for the specific country and class.)

### 4.4 Avoiding costume-party clichés

- [S] **Vikings in horned helmets** come from Carl Emil Doepler's costumes for Wagner's 1876 *Ring*. The only near-complete Viking-age helmet (Gjermundbu) has no horns. https://en.wikipedia.org/wiki/Carl_Emil_Doepler , https://www.discovermagazine.com/no-vikings-didn-t-have-horns-on-their-helmets-here-s-the-true-origins-of-the-myth-48426
- [S] **Romans in togas everywhere:** the toga was formal wear restricted to citizens and disliked even by them. The tunic was everyday wear for all classes, and tunics are often misidentified as togas. https://en.wikipedia.org/wiki/Clothing_in_ancient_Rome , https://www.britannica.com/topic/dress-clothing/Ancient-Rome
- [S] Deliberate stylised anachronism (*Bridgerton*) is a choice. *Pride and Prejudice* 1995 is the accuracy benchmark. https://review.gale.com/2025/07/01/regency-fashion-in-modern-media/
- [H] **Cliché tests:**
  - Is this the costume-shop version (top hat on everyone in 1859, flapper fringe for every 1920s woman, trench coat for every 1940 man)?
  - Does it match the character's **class, country and occasion**?
  - Is the palette dye-plausible (no neon, no pure black for the poor)?
  - Is there one ordinary-life detail (patches, a worn hem, practical shoes) that a costume party wouldn't have?
- [H] Use the cliché *only* when the joke is the cliché, for example Herodotus commenting on it. Otherwise dress the character as the photo archive shows.

---

## 5. Gaps and open questions

- No primary source gives a numeric "% exaggeration" rule. §1.2 numbers are ours and should be calibrated with cold-viewer naming tests.
- No studio documentation was found for exact crowd base-body counts (Mulan's count is not stated). The 3-5 bodies and 2-3 loops come from perception research plus heuristics.
- Krüger has no first-hand process interview in English. The available descriptions are second-hand gallery and blog material.
- Species-ID research specific to stylised animals is thin. The §3 checklist is heuristic.
