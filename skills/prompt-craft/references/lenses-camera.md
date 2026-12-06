# Lenses and camera

Focal length, distance, height and focus decide how big things look, how flat they are and what stays
sharp. Image models read lens words as a look rather than an exact optical spec (OpenAI image prompting
guide: camera specs "interpreted loosely"), so pair every lens with the visible result you want
("85 mm, straight-on, everything in focus"). Numbers and moves in depth: `camera-operation` §4–5,
`cinematic-camera` §2–4, `higgsfield-camera` (named moves).

## Focal lengths (full-frame equivalent)

| Lens | What it does | Narrow Gate use | Prompt phrase |
|---|---|---|---|
| 13 mm (phone 0.5x) | strong stretch at the edges, near things huge | occasional low full-body street shot (look bible), never for prints | "phone ultra-wide 0.5x from knee height" |
| 24–26 mm (phone main camera) | wide, space reads, slight stretch near the edges | UGC, frame-0 hooks, fit checks in a room | "iPhone rear camera at 26mm, propped on a shelf at about 1 m, aimed up about 2 degrees, deep focus as on a phone's main camera" (look bible "phone daylight", with a placement instead of "eye level" and without "mild HDR": Phone placements below; house rule 14) |
| 35 mm | natural room view, mild depth | lifestyle in real places, full body with surroundings | "35mm, full body, the street visible behind" |
| 50 mm | close to how the eye sees, no distortion | **site** gallery waist-up shots, site back-print heroes, front + back pairs | "50mm at chest height, waist-up, her back facing the camera" (site and PDP only; social frames use Phone placements) |
| 85 mm | flattering faces, flattens depth, separates subject | 3D type and objects (round-2 standard), portraits, campaign | "85 mm lens, straight-on, everything in focus" (proven) |
| 100 mm macro | true detail with no distortion | print close-ups, embroidery, fleece texture, cuff details | "100mm macro, the print filling the frame, the knit visible" |
| 135 mm + | strong compression, isolates | campaign portraits, a figure against a far city | "135mm from across the street, background compressed" |
| Orthographic / very long lens | no perspective: parallel edges stay parallel | flat graphic art, print files, exact geometry | "flat orthographic front view, no perspective" (Blender: `ng3d.camera()` ORTHO, 15 × 17 in canvas) |

**Perspective comes from distance, not focal length** (`camera-operation` §4). A wide lens close to a
face enlarges the nose; a long lens from further away is respectful. Choose the distance first, then the
lens that gives the size.

**For garments:** a wide lens close to the body bends a back print and makes it look smaller at the edges.
Site and PDP print heroes use 50–85 mm, straight-on, at chest height (ghost-mannequin practice puts the camera at chest
level for tops; shooting from higher tapers the garment). That is a product-page rule. In social frames the
print panel faces the phone and the phone sits where its rig puts it (Phone placements, below).

## Depth of field and aperture

| Want | Say | Avoid |
|---|---|---|
| everything sharp (artwork, print heroes, products) | "everything in focus", "deep focus, every letter equally sharp", "f/8–f/11" | shallow-focus words on lettering |
| subject sharp, background soft (people) | "the back of the hoodie in sharp focus, background softly out of focus", "f/2.8". **Campaign and site portraits only, never a phone frame** | "bokeh" (summons fairy lights; stills-light-and-film.md) |
| phone look | "everything in focus as on a phone's main camera; her outline is not cut out: background light blends a little into the edge of her hair and sleeves" (phones have deep focus) | creamy background blur on a phone shot: an AI tell. Also a subject sharper than the room at her own depth (HP-3, Caleb: p94, read as pasted), "sharp", "crisp" or "detailed" about the person, and "HDR" (models read it as shadowless) (`DEPTH-STUDY.md` §4–5) |

Round 2 asked "everything in focus" on every artwork and got clean sharp letters. A motion-blurred
reference (ref 10) brought blur back as a ghost copy; drop references with blur when the output must be
sharp.

## Camera height and angle

| Angle | Reads as | Use |
|---|---|---|
| Straight-on, lens at the middle of the object | neutral, graphic, readable | lettering and hoodie-back art (artwork), site and PDP back-print heroes. On people in social frames "face-on" means the print panel faces the phone, not that the person sits at the frame centre (memory `ai-prints-never-drawn`, `camera-not-centred`) |
| Very slight high angle (5–10°) | shows top surfaces, adds volume | inflated 3D type (P02, P05b, P09b) |
| About 20° high | stacked depth visible | stacked or layered round objects (R12) |
| Top-down (90°) | map, disc, plate | ripples, discs, flat lays (R09 chrome ripple door) |
| Eye level | equal, honest | product pages; rare in real UGC (write it only when the phone really is at eye level) |
| Waist or table prop, 0 to +2° up | a phone left on a dresser, counter or table | fit checks, kitchen and sofa skits, door transitions |
| Floor prop, up to +10° | a phone leaning on the skirting or a bag | outfit checks, comedy, walk-past (cap +10° on print shots) |
| Friend's hand at head height, −4 to −7° | someone filming you | most skits (63% of real staged skits), POV, reactions |
| Selfie arm, −6° or lower | front camera above the eye line | talkers, car |
| Slightly low (chest height) | confident, taller | lifestyle full body, campaign |
| Low wide (0.5x from knee height) | street energy | occasional full-body street shot |

Angled lettered prints look weak and distort the letters: keep the print panel within 10° of facing the
**phone** (10–20° only when measured and fitted with `print_fit.py --turn`; social budget PENDING owner), and
drop 3/4 and turned shots when the print has words. Off-centre is not angled: a back square to the line of
sight is legible anywhere in the frame (4.5° off-axis at 40/60% of the width, 7.4° at the third lines, 13.1°
at 20/80% on 1×; `CAMERA-RULES-DRAFT.md` §3). Logo-only prints can be shot at any angle.

## Distortion, sensor and film look

- **Barrel distortion** from wide lenses curves straight lines; avoid it on prints and architecture.
- **Phone look (UGC):** "shot on a phone, slightly wide, everything in focus as on a phone's main camera;
  phone exposure: highlights in the lamp clipped, the shadow side of her stays dark; her outline is not cut
  out", plus the placement clause (what holds the phone, height, pitch, angle across the room, lens,
  subject x %; Phone placements below) and the scene-source light clause (lighting.md, "Social frames"),
  then `ads/src/phone_look.py` in post (owner-approved grade). "Natural HDR" is retired (owner 11-30,
  house rule 14): models read it as shadowless light; the replacement wording is untested, so pilot one
  take. "A little tilted and off-centre" on
  its own lost to the square-back words in the same prompt every time (`CAMERA-RULES-DRAFT.md` §1.2). The front camera: "front
  camera selfie at arm's length, slightly wide, the phone visible in a mirror" only for mirror-selfie
  formats (flip rule decided per set).
- **Film looks:** use the look bible's series (phone daylight, point-and-shoot Kodak Gold 200, compact
  digital night flash). Portra 400 is retired. Add grain, halation and vignette in finishing rather than
  as prompt words; "film grain" softens the whole frame (stills-light-and-film.md).
- **3D renders:** "Cinema 4D and Octane look, raytraced reflections, ambient occlusion" (proven). Don't
  add film or phone words to artwork.

## Phone placements (social stills, frame 0 and clips with people)

Owner 2026-11-29: "the camera is always extremely centered, even on skits on TikTok that's not how is
done." Measured: 12 of 12 of our clips and stills sat within ±5% of centre, dead level, against 26% of 116
real staged skits (`research/reels-proposals-1129/CAMERA-STUDY.md` §2). A real phone sits where something
holds it, so describe that thing, not a studio camera. House rule 12; full rules `ANTI-AI-LOOK.md` §12.

**Who holds the phone sets height, pitch and roll** (CAMERA-STUDY §4 rules 3–4; `CAMERA-RULES-DRAFT.md` §2.1):

| Rig | Lens height | Pitch | Roll (fixed lean) | Use |
|---|---|---|---|---|
| Propped on a shelf, counter, table or bag | 0.7–1.1 m (horizon at hip or chest) | 0 to +2° up | 0.7–2.5° | fit checks, kitchen and sofa skits (20% of real skits) |
| Propped on the floor | 0.1–0.4 m | up, capped at +10° on print shots | 0.7–2.5° | outfit checks, comedy, walk-past |
| A friend's hand | head height (horizon at head or chest) | −4 to −7° | 0.3–1.5° | most skits (63%), POV, follow-cam, reactions |
| Selfie arm | head level or above | −6° or lower | a few degrees | talkers, car (17%); a back print is impossible, use a mirror |
| Tripod or clamp | chest, 1.2–1.4 m | about 0° | 0.3–1.5° | outfit series, same-spot cuts |

- Pitch is inferred from keystone with a 26 mm lens. Never 0.0° roll; vary its direction per post. Image
  models don't hold a 1° roll reliably, so set roll and x in the 4K crop (`ANTI-AI-LOOK.md` §12.11).
- Lens: 1× (26 mm) by default; 9:16 frame at distance d is 0.778·d × 1.385·d. Full body at 2.0–2.5 m,
  knees-up about 1.4 m, waist-up 0.9–1.0 m. 0.5× keeps the print and face inside the centre 50% of the
  width. 2× from 4–5 m for a bigger back print (`CAMERA-RULES-DRAFT.md` §2.2).

**Where the subject sits** (CAMERA-STUDY §4 rules 1, 2, 5–7):
- Give it as a number: "her spine about 62% from the left". Skits: at most 3 in 10 within 45–55%, about 4
  at 35–45% or 55–65%, about 3 beyond, all inside 20–72%. Outfit: about half within ±5%, the rest 3–10% off.
- Look and lead room on the side she faces or walks (3/4 face 55–60% of the width in front, profile
  60–70%, walking 65–70%).
- About 40% of skit frames let an elbow, shoulder, bag or second person leave the frame, cut between joints,
  never through the print (≥ 4% margin). About 1 in 4 has a soft foreground edge in the bottom or side
  10–20%.
- Two-person skits: main subject at 38–45%, partner at ≤ 36% or ≥ 62%, staged in depth, not side by side.
- In clips the subject moves at least 0.10 of the width; the frame never re-centres on her.

**When centre is allowed** (name it in QC): direct address to the lens, mirror selfies, 0.5×, same-spot
series. **Site and PDP 4:5 gallery shots, product, flat and floating shots and artwork are exempt and stay
centred on purpose** (composition.md §2); never centre-crop a site master into a social frame.

**Banned in camera and placement lines** (about the person, the camera or the room; `CAMERA-RULES-DRAFT.md`
§4.6): "centred", "centered", "in the middle of the frame", "symmetric", "symmetrical", "both shoulder
blades equally visible", "spine down the middle", "straight on", "square to the lens", "square to the
camera", "parallel to the bottom edge", "wall square to the lens", "level horizon", "level" as a pitch, and
"eye level" unless the phone really is at eye level. **Allowed for the garment:** "her back faces the phone
squarely", "within 10° of facing the phone". Exempt formats keep their wording.

Fill-in clauses per format: templates.md (e). QC: `research/reels-proposals-1129/camera-study/check.py`
(checklist.md).

## Video camera vocabulary

One camera behaviour per clip: locked off, or a friend's handheld phone, never both moving (look bible).

| Move | Say | Use / risk |
|---|---|---|
| Locked off | "static locked-off camera on a tripod" | product reveals, fold-open; safest for prints |
| Handheld phone | "a friend's handheld phone at head height, aimed a few degrees down, slow natural sway" | UGC; one continuous take |
| Push-in / dolly in | "slow push-in landing at a medium close-up by 1 second" | hooks: approach and looming capture attention (Hook investigation `ANY-CATEGORY-HOOKS.md` §5) |
| Pull-out / dolly out | "slow pull-back revealing the room" | endings, context |
| Truck (sideways) | "camera tracks sideways alongside her walk" | walking shots |
| Follow-cam walk-behind | "camera follows behind at shoulder height as she walks, the back print growing in frame" | back-print reveals (Bvo was our strongest unmeasured opener) |
| Orbit | "slow orbit around the subject" | avoid with prints: letters warp mid-turn (look bible) |
| Pedestal / crane | "camera rises from waist to eye level" | reveal a garment top to bottom |

Print-safe subject motion: walk toward the camera and stop, weight shift, hood adjust, glance away and
back. Avoid 180° turns and arms across the print (look bible). The subject should be moving at 0.0 s and
coming toward the lens, not walking away (`OUR-VIDEOS-FRAME-ANALYSIS.md` §2–3).
