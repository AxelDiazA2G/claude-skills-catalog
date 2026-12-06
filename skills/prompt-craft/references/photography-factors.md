# Photography factors

Everything a real photographer, cinematographer, stylist and retoucher controls that changes the final
image, turned into prompt language. Each row says what the factor does, how to say it, and what goes
wrong in AI images when it is left out. Use it for any photographic still or clip: cast shots, UGC,
frame 0, site gallery, product shots. Artwork renders mostly need only the light, lens and output rows.

Image models read camera settings as a look, not as physics (OpenAI image guide: camera specs are
"interpreted loosely"). So always pair a setting with its visible result: not "f/1.4" alone but "f/1.4,
the background melting into soft shapes, only the eyes sharp".

Deeper references: `lighting-design` (ratios, placement, photometry), `camera-operation` (shot sizes,
height, focus pulling), `cinematic-camera` (depth of field formula, motion blur, finishing chain),
`photoreal-rendering` (CG tells, film emulation), `fashion-editorial-direction` (garment fidelity,
posing, cast consistency), `color-grade` (LUTs and shot matching).

## Contents
1. Exposure and capture · 2. Colour · 3. Focus and lens character · 4. Filters · 5. Sensor and film ·
6. Light quality · 7. Set, props and environment · 8. Wardrobe and styling · 9. Hair and make-up ·
10. Posing, hands, expression, direction · 11. Camera position and framing · 12. Product photography ·
13. Time of day and weather · 14. Post-production · 15. Output · Sources

---

## 1. Exposure and capture

| Factor | What it does | Say it like | AI failure if omitted |
|---|---|---|---|
| Aperture | sets depth of field: f/1.4–2.8 thin focus, f/8–11 everything sharp | "f/8, the whole garment and the room sharp" / "f/2, background softly out of focus" | random blur on prints; creamy blur on phone shots (an AI tell: phones have deep focus) |
| Shutter speed | freezes or smears motion; 1/500 freezes a hair flick, 1/30 blurs a walk | "1/1000 s, hair frozen mid-swing" / "slow shutter, the passing cars streaked, the subject sharp under flash" | motion that looks frozen and rubbery, or blur in the wrong place |
| ISO and noise | high ISO adds grain and lowers colour depth | "ISO 1600 phone shot at night, fine luminance noise in the shadows" | night scenes that look clean and studio-lit, which reads fake |
| Exposure level | where the subject sits between black and white | "exposed for the face, the window behind blown out a little" | everything evenly exposed (HDR mush) |
| Metering and dynamic range | what keeps detail: highlights roll off gently or clip; shadows hold or crush | "highlights roll off softly on the white hoodie, shadows keep detail" / "crushed blacks, contrasty" | white garments clipped to flat white with no knit; black garments as a flat hole |
| Highlight roll-off | film and good sensors fade into white smoothly | "soft highlight roll-off" | hard digital clipping on skin and white fabric |

## 2. Colour

| Factor | What it does | Say it like | AI failure if omitted |
|---|---|---|---|
| White balance | sets neutral; daylight about 5500 K, tungsten about 3200 K | site, PDP and product: "neutral daylight white balance, the bone hoodie reads true bone". Social frames (owner 11-30): one white balance for subject and scene; the garment's truth is checked on a whole-frame white-balanced copy, and the scene's light may tint it ("the warm diner light warms the bone hoodie") | garment colour drifts (orange bone, blue black); on social frames, a person whose neutrals don't match the room (Caleb 12.9 b* bluer than his warm yard: read as pasted; `DEPTH-STUDY.md` §4) |
| Mixed light | two colour temperatures in one frame; real in homes, unfixable in post | "warm tungsten lamp on her face, cool blue daylight from the window behind" | over-uniform light: one of the strongest "staged" tells |
| Colour of light and gels | a deliberate tint from a source | "a magenta gel from the right, a neutral white key on the garment" | gels tinting the product colour |
| Colour accuracy | the product must match the real garment | "true-to-life garment colour matching the reference image" + truth sheet as input | colour drift is a shopper-reported AI tell (`research_notes/Hoodie cost and price/product_photos.md` §4.1) |
| Saturation and grade | one look per set, applied in post | describe capture, grade later to one LUT (`color-grade`) | each frame a different saturation (carousel 26 was twice the others) |

## 3. Focus and lens character

| Factor | What it does | Say it like | AI failure if omitted |
|---|---|---|---|
| Focus point | where the eye lands | "focus on the back print", "focus on her near eye" | focus on nothing in particular; sharp background, soft face |
| Focus falloff | how quickly sharpness fades | "the print sharp, the arms beginning to soften, the room soft" (site and campaign); phone frames stay deep focus | a cut-out look: sharp subject pasted on blur |
| Outline softness | a real photo's subject edge is 3.5 px [2.0–6.0] wide at 1080, about as soft as background edges at the same depth | social frames: "her outline is not cut out: background light blends a little into the edge of her hair and sleeves" | a 1.5–2 px cut-out outline (6 of our 9 frames; it comes from the model, `DEPTH-STUDY.md` §4); never "sharp", "crisp" or "detailed" about the person |
| Distortion | wide lenses bend lines and enlarge near things | "50mm, no distortion, straight door frames" | warped prints, stretched hands at frame edges |
| Compression | long lenses flatten depth | "135mm from across the street, the city stacked behind her" | flat backgrounds that don't match the lens |
| Vignetting | darker corners from the lens | add in post if wanted; in artwork say "no vignette" (P02, P09a got one) | unwanted dark corners on plain grounds |
| Chromatic aberration | colour fringes on high-contrast edges | usually leave out; a slight fringe adds phone realism | overly perfect edges on "phone" shots |
| Flare | light hitting the lens: veiling glare, streaks | "a little veiling flare from the low sun at the top-left" (photos only) | "lens flare" in artwork prompts adds rainbow streaks; exclude it there |
| Bokeh shape | out-of-focus highlights take the aperture shape | "soft round background highlights from the street lights" | the word "bokeh" summons fairy lights (stills-light-and-film.md) |

## 4. Filters

| Filter | What it does | Say it like | Note |
|---|---|---|---|
| Circular polariser | cuts glare from non-metal surfaces (glass, water, paint, leaves, fabric sheen); deepens blue sky; does nothing on chrome or mirrors | "shot with a polariser: no glare on the shop window, deep blue sky" | strongest at 90° to the sun; costs 1–2 stops |
| ND filter | allows slow shutter or wide aperture in bright light | "wide open in bright sun, background melted" or "long exposure, water smoothed" | invisible on its own; describe the effect |
| Diffusion (Black Pro-Mist and similar) | blooms highlights, lowers contrast, softens skin | "a light diffusion filter: soft glow around bright highlights, gentle contrast" | too much reads as dreamy AI glow; keep "light" |

## 5. Sensor and film

| Look | Say it like | Note |
|---|---|---|
| Phone | "shot on a phone, slightly wide, everything in focus as on a phone's main camera; phone exposure: highlights in the lamp clipped, the shadow side of her stays dark" | then `ads/src/phone_look.py`. "Natural HDR" retired 11-30: read as shadowless (SKILL.md rule 14) |
| Point-and-shoot film | "35mm point-and-shoot on Kodak Gold 200, fine grain, slightly underexposed, a little missed focus" | look bible series |
| Compact digital flash | "compact digital camera, direct on-camera flash, 28mm, ISO 400, 1/60" | look bible night series |
| Medium format | "medium format, shallow depth, very fine grain" | premium lookbook |
| Grain | add in finishing, not as a prompt word | "film grain" softens the whole frame |
| Halation | red-orange glow round bright highlights on film | add in finishing (`cinematic-camera` §6) |

Portra 400 and golden hour are retired (look bible: AI signatures).

## 6. Light quality

| Factor | What it does | Say it like | AI failure if omitted |
|---|---|---|---|
| Hard vs soft | small source = crisp shadow edge; large source = soft wrap | "one bare flash, hard shadow edge" / "large window, soft wrap" | "studio lighting" mush: no source, no shadow direction |
| Direction | front flattens, side carves texture, back rims | "light from the left at 45 degrees and slightly above" | shadows that point different ways (a classic composite tell) |
| Falloff and inverse square | light drops fast near a source, slowly far away | "the lamp close to her face, the room behind falling off to dark" | evenly lit rooms with no falloff |
| Catchlights | reflections of the source in the eyes | "a soft window catchlight in both eyes" | dead or mismatched catchlights |
| Shadow edge | defines the light's size | "soft-edged shadow under the chin" | missing contact shadows; floating subjects |
| Contact shadows | where the body touches the world, the light makes a shadow | "a soft grey shadow under her palm and fingertips from the pendant above" / "a dark line where his soles meet the concrete" | a floating hand on a counter (HP-3); checked by eye |
| Practicals | lights inside the frame (lamp, lantern, sparkler, fire, window behind) | say what each one lights on her: "the sparkler throws warm orange light up onto his right hand and wrist" | practicals that light nothing: the person reads as a studio subject pasted in (Caleb, `DEPTH-STUDY.md` §4) |
| Light wrap | a bright background bleeds round the subject's edge | "the window behind wraps round the left edge of her hood in a thin bright rim" | a clean dark edge against a bright window (D6) |
| Bounce and negative fill | white card lifts shadows; black card deepens them | site, studio and product: "a white wall bouncing light into the shadow side" / "black flag on the right for deeper shadow". Social frames: no bounce as a fill line and never a fill "behind the phone" (it flattened HP-3 to torso modelling 0.006); a wall bounces only a named source, from the side it sits on | flat 1:1 light everywhere |
| Flags and cutters | block spill, shape pools of light | "a slice of light across the wall, the rest in shade" | light spilling everywhere |

Setups and ratios: `lighting.md`.

## 7. Set, props and environment

| Factor | What it does | Say it like | AI failure if omitted |
|---|---|---|---|
| Real place | proves it's real | "a lived-in bedroom: unmade bed, a phone charger on the floor, scuffed skirting" | staged, empty, too-clean sets (owner rejected courtyards and a clean kitchen) |
| Lived-in imperfection | clutter, wear, randomness | "a half-drunk iced coffee, keys, a jacket over the chair" | symmetric tidy rooms |
| Props | give the person something to do | "holding a spoon mid-lick", "car dome light on, seatbelt across" (owner-approved fixes) | empty hands, posed stares |
| Background separation | brightness, colour or depth difference between subject and background (use at least one) | "the bone hoodie against a darker green hedge" | subject merging into the background |
| Signs and text | real places have signs; AI writes gibberish | "unmarked surfaces" or plan an inpaint pass | gibberish signs and fake logos (scan and inpaint) |

## 8. Wardrobe and styling

| Factor | What it does | Say it like | AI failure if omitted |
|---|---|---|---|
| Fit | true size on the body | "hem at the hip bone, sleeves to the wrist, fit exactly as in the fit image" | oversized or dress-length (memory `seedance-garment-fit-lock`) |
| Steaming | site, PDP and product shoots steam the garment: no fold lines, crumples or wear; it looks brand new | the fresh-garment clause (materials.md §8): "brand new and freshly steamed, the panels hang smooth with no creases, crumples or packing fold lines" | crumpled, storage-creased fabric (owner 2026-10-26: sets the wrong expectation), or the opposite: vacuum-smooth plastic |
| Social frames: new but worn (owner 11-30) | still new (no crumples or packing lines), but with the drape of a body moving in it | "brand new, worn for an hour: soft drape folds at the elbows, waist and where the arm bends, the fleece's own texture" (materials.md §8, social variant); de-crease relaxed to drape and shape ≥ 0.9 of raw | "paper" garments: smooth panels plus front light (de-crease took 20–35% of the drape, `DEPTH-STUDY.md` §4) |
| Drape folds | the only folds: a few large soft ones from the fabric's own weight where the body bends | "only a few large soft drape folds inside the elbows and just above the waistband" | wrinkle-free plastic panels (shopper-reported AI tell). Never write "creases", "wear" or "natural wrinkles": the model crumples the fabric |
| Black garments | keep knit and fold shading | "the black fleece keeps its knit and fold shading, darkest only in the folds" | a flat black hole (RC2: shading −40% after a subject-only gain) |
| Lint and pilling | real fleece picks up both; product shots remove lint, keep texture | "clean fabric, visible knit texture" | either impossible perfection or dirty fabric |
| Tagging and labels | brand tags, size stickers, care labels | "no visible tags", or the truth kit's neck tape | other brands' tags or invented labels |
| Pinning and clamping | stylists pin fabric behind the body for fit | "a neat tailored fit at the back" (never describe the clamps) | baggy back that hides the print, or visible clips |
| Styling and accessories | own props, not the template's | "her own bag, jewellery and shoes, unbranded" (say "unbranded", not "plain") | copied template outfit; branded shoes (AF1, Vans traits leak) |
| Drawcords, zips, cuffs | small details that must match L/R and across images | "flat drawcords with nickel eyelets, both ends the same length" | mismatched aglets, missing eyelets |

## 9. Hair and make-up

| Factor | Say it like | AI failure if omitted |
|---|---|---|
| Skin texture | "natural skin texture with visible pores" (look bible) | airbrushed beauty-filter skin |
| Flyaways | "a few flyaway hairs catching the light" | helmet hair |
| Grooming | "natural grooming, no glamour make-up, minimal jewellery" (look bible cast rules) | influencer ring-light look |
| Hair over the print | "hair tied up, off the back print" or fix with `print_fit.py --protect-dark` | hair cutting letters |

## 10. Posing, hands, expression and direction

**Product-page model shots follow `ads/editorial/POSES.md`.** The owner said on 2026-10-26: "i dont want a boring brand".
- Copy the brands' boldest frames, not their average. The median brand pose is the boring catalogue stance.
- Bold brands (Edikted, Princess Polly, I.AM.GIA, Hellstar) win on attitude: eyes to the lens 80%, lips parted 25%, a real hip pop 53%.
- They add styling statements (oversized black sunglasses, chunky gold, legs out) and one or two editorial frames per gallery.
- Use the named moves: hip pop, over-shoulder look, hood frame, low sit, hair push, shrug, walk, lean-in pair.
- Check with `ads/src/pose_check.py`.

| Factor | What it does | Say it like | AI failure if omitted |
|---|---|---|---|
| Action, not pose | one action caught mid-motion | "adjusting her hood, weight on one leg, mid-step" (look bible) | stiff A-pose or catalogue stance |
| Hands | most-watched AI defect | "both hands visible, one in the pocket, the other gripping the hood" | extra or fused fingers; hands hidden awkwardly |
| Expression | neutral or a faint smile; feeling rises over time | "neutral face, lips closed, a faint smile starting" | held stock smile from frame 0 |
| Gaze | sets who the picture talks to | "looking away to the left" / for talking video: "whenever she talks she looks straight into the phone lens" | random gaze; off-lens talking (rejected video 04) |
| One lens-look per set | the hero frame | "never more than one person looks into the lens" | everyone staring at camera |
| Direction cues | how a photographer directs | "turn your shoulders toward the window, chin slightly down" | generic poses |

## 11. Camera position and framing

| Factor | Say it like | AI failure if omitted |
|---|---|---|
| Height and angle psychology | eye level = equal; slightly low = confident; high = vulnerable (`lenses-camera.md`) | random angles that change the meaning |
| Subject distance | "photographed from about 2 metres with a 50mm" | wide lens too close, big noses and hands |
| Headroom | "eyes about a third from the top, a little space above the head" | heads cramped at the top or floating low |
| Lead room | "space in front of her in the direction she walks" | subject walking out of frame |
| Crop points | crop mid-thigh, mid-forearm, mid-chest; never at knees, elbows, wrists, ankles; whole hands or none | amputated-looking crops at joints |
| Level horizon | studio, site and product shots: "level horizon". Phone frames: never write it; a propped phone leans 0.7–2.5°, a friend's hand 0.3–1.5°, set in the 4K crop (lenses-camera.md, Phone placements) | accidental tilt in studio shots; a dead-level 0.0° phone frame reads AI (all 9 of ours measured 0.0–0.27°) |
| Phone placement (social frames, frame 0) | "propped on the counter at about 1 m, aimed up about 2 degrees, angled about 20 degrees across the room, her spine about 62% from the left" (SKILL.md rule 12, templates.md e2) | dead-centre, eye-level, wall-square frames: 12 of 12 of ours within ±5% of centre vs 26% of real skits |

## 12. Product photography

| Factor | What it does | Say it like | AI failure if omitted |
|---|---|---|---|
| Ghost mannequin | garment shaped as if worn, body removed; a composite of outside and inside shots | "floating as if worn by an invisible body, the inside back neck visible through the neckline" | flat or warped garment, missing inner neck |
| Flat lay | garment laid flat, shot from above | "freshly steamed and laid flat, shot straight down, panels smooth with no creases or fold lines, sleeves laid in neat soft curves" | perspective skew, crooked folds, crumpled panels |
| Camera height | chest level for tops, hip level for bottoms | "camera at chest height of the garment" | tapered, misleading shape |
| Even light | two lights at about 45° each side, feathered to overlap | "even soft light, no hotspot on the fabric" | hotspots, one dark side |
| White-balance card | a grey card or ColorChecker in the first frame sets true colour | for AI: pass the truth sheet and say "colour exactly as the reference" | colour drift |
| Colour accuracy | the image must match the garment the buyer receives | compare against the Printify mockup | returns and distrust; TikTok Shop bans changing colour, size or material |
| Print legibility | the print is the product | slot 1 print ≥ 45% width (composition.md); print fitted with `print_fit.py` | unreadable or misspelt prints |
| Pins and clips | invisible on set, removed in post | not prompted; check for leftovers | visible clamps |

## 13. Time of day and weather

| Condition | Say it like | Effect |
|---|---|---|
| Overcast | "flat overcast daylight" | true colour, soft |
| Mid-morning sun | "hard mid-morning sun from the left, crisp short shadows" (look bible) | graphic, bright |
| Blue hour | "just after sunset, deep blue sky, warm shop lights coming on" | moody, mixed light |
| Night | "night, street lights and phone flash" | candid, native |
| Rain / wet | "wet pavement after rain, reflections of street lights" | texture and reflection |
| Wind | "a light breeze lifting her hair and the hood string" | life and motion |

Weather must agree with the clothes, the light and the shadows. Hard shadows under an overcast sky are
an instant fake.

## 14. Post-production

| Step | What real retouchers do | For us |
|---|---|---|
| Retouching | remove temporary blemishes, lint, pins; keep moles, pores, asymmetry | AI faces are already too clean: add nothing smoother. Run `ads/src/skin_realism.py` on every still with people (narrow-gate-stills §6): it adds texture back, lowers the shine and adds tone |
| Frequency separation | fix colour and tone on a blurred layer, keep the texture layer sharp | principle: never blur texture. Don't use face upscalers that smooth skin (Real-ESRGAN rejected) |
| Dodge and burn | local lightening and darkening at low opacity to shape form | fine for artwork and products; keep subtle on faces |
| Colour grading | one LUT for the whole set | `color-grade`; the house grade in `narrow-gate-finishing`. Social frames: whole-frame only, never a colour move on the person or garment alone (owner 11-30) |
| Integration | match the subject's edge, light and colour to the plate | social frames: outline softness, light wrap and whole-frame colour on the 4K master (`narrow-gate-finishing`, "Social stills: integration"); QC with `depth_study.py qc` |
| Sharpening | output sharpening for the medium | one light pass (`unsharp 3:3:0.3` after Apple SR); never stack |
| Noise and grain | real noise in shadows, uniform grain | add in finishing; per-frame grain hurts compression (finishing skill) |
| Print fixes | patch the real print, not the AI one | `print_fit.py`, `composite_print.py` |

## 15. Output

| Item | Spec |
|---|---|
| Aspect | 4:5 site and feed; 9:16 Reels/TikTok/Stories; 1:1 TikTok Shop and Meta catalog |
| Resolution | site 1600 × 2000; posts 1080 × 1920 and 1080 × 1350; print files 4500 × 5100 at 300 dpi |
| Colour space | sRGB with the profile embedded; print PNGs sRGB, transparent, no stray pixels |
| Generation size | Nano Banana 2.1 at 2K (2048 height) for concepts; regenerate finals at 4K when needed |

## Sources
- OpenAI, GPT Image prompting guide: https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide
- Polariser behaviour: B&H Explora, https://www.bhphotovideo.com/explora/photography/tips-and-solutions/why-and-how-to-use-a-circular-polarizer-filter ; Have Camera Will Travel, https://havecamerawilltravel.com/polarizer-filter-effect/
- Crop points and headroom: Skylum, https://blog.skylum.com/portrait-cropping-rules-to-follow-for-a-better-composition/ ; The Lens Lounge, https://thelenslounge.com/cropping-portraits-rules/
- Retouching: DIY Photography, https://www.diyphotography.net/skin-retouching-technique-frequency-separation/ ; PHLEARN, https://phlearn.com/tutorial/advanced-portrait-retouching-photoshop/
- Apparel and ghost mannequin practice (vendor guides, use as practice notes): https://www.dreampixelforge.com/blog/clothing-photography ; https://photofixal.com/blog/ghost-mannequin-photography-guide ; https://orbitvu.com/blog/mastering-ghost-mannequin-photography-comprehensive-guide-e-commerce-success
- In-house: `ads/editorial/LOOKBIBLE.md`; `research_notes/Hoodie cost and price/product_photos.md` §4–6; memory notes `stills-from-real-templates`, `seedance-voiced-batch-lessons`, `seedance-garment-fit-lock`, `house-grade`.
