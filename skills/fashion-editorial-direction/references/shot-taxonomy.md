# Stills shot taxonomy

Each shot type is a recipe: what it sells, framing, lens (35 mm full-frame equivalent), camera
height, light, aspect ratio, and the prompt phrase that reliably produces it. Framing numbers
follow camera-operation practice (headroom by size, never crop at a joint).

## Framing basics (apply to every shot)

| Size | Bottom edge of frame | Headroom | Use |
| --- | --- | --- | --- |
| Full length (FL) | Below the shoes, 5-8% floor visible | 8-12% | Fit, silhouette, lookbook |
| Knee / cowboy | Mid-thigh | 6-10% | Attitude, layering |
| Mid (MS) | Just below the belt / hem | 5-8% | Top garment + face |
| Medium close (MCU) | Mid-chest | 3-5% | Face + collar/hood |
| Close (CU) | Collarbone | 0-3% (may crop top of hair) | Face, beanie, cap |
| Detail / macro | Garment only | n/a | Print, fabric, stitching, rib |

- Never crop at a joint (wrist, elbow, knee, ankle); crop between joints.
- Eyes on the upper third line in MS and closer.
- For 9:16 go one size tighter than you would in 4:5 and stage in depth (foreground, subject,
  background), because the frame is narrow.
- Keep the subject inside the centre 56% of width if the image will also be cut to 1:1 or 4:5.
- Leave lead room on the side the model looks or walks toward.

## Lens and height vocabulary

| Lens | Look | Use |
| --- | --- | --- |
| 24-28 mm | Wide, environment, slight stretch, close to subject = energy | Street candids, low angle hero, groups in place |
| 35 mm | Documentary, natural, "phone-but-better" | Street, friends, Corteiz-style lo-fi |
| 50 mm | Neutral, honest proportions | Lookbook full length, mid shots |
| 85 mm | Flattering compression, soft background | Portrait, MCU, editorial |
| 105-135 mm | Strong compression, background as a wash | Fashion editorial, isolating a model in a busy street |
| 100 mm macro | Texture | Print, fleece, rib knit, embroidery |

| Camera height | Reads as |
| --- | --- |
| Low, hip or knee height, angled up | Power, stature, streetwear swagger; makes garments look longer |
| Eye level | Neutral, honest, lookbook default |
| Chest height | Slightly flattering, catalogue |
| High, looking down | Vulnerable, candid, "found moment"; good for sitting on steps |
| Overhead | Flat-lay, group lying down, graphic |

## The shot types

### 1. Lookbook full length (front / back / three-quarter)
Sells: fit and silhouette. FL, 50 mm (or 85 mm from further back), eye level or hip height,
plain or architectural background (concrete wall, stairwell), soft directional light (large
window, overcast, or open shade). 4:5. Neutral stance, weight on one leg. Back version is the
**back-print hero** (type 2) when the garment has a back print.
Phrase: "full-length shot, head to shoes with a little floor, 50mm lens at hip height, model
standing three-quarter to camera".

### 2. Back-print hero
Sells: the graphic. Model faces away, walking or standing, print centred and square to the lens.
MS or knee size (print large enough to read), 50-85 mm, camera at chest height so the print is
not keystoned. Light skims across the back from one side (shows fleece texture) or backlight with
fill. 4:5 or 9:16. QC the lettering at full size.
Phrase: "seen from behind, the back print square to camera and fully legible".

### 3. Flash street candid
Sells: culture, night, energy (Corteiz, early Supreme). 28-35 mm, eye level or low, direct
on-camera flash at night or dusk: hard frontal light, bright subject, dark falloff, hard shadow
behind, slight motion blur in background lights, red-eye-free. Mid or FL, slightly tilted or
off-centre framing is fine. 4:5 or 9:16.
Phrase: "shot on a compact point-and-shoot with direct on-camera flash at night, hard flash
shadow on the wall behind, background city lights slightly streaked".

### 4. Environmental / place portrait
Sells: the world of the brand (church steps, concrete arch, rooftop, alley). Model small to
medium in frame, 35 mm, architecture doing the composition (leading lines, door frames,
symmetry). Natural light, golden hour or open shade. 4:5, 9:16, 16:9.

### 5. Sitting / steps / ground
Sells: ease, belonging. Model seated on steps or a kerb, knees up, forearms on knees; camera
slightly high or at seated eye level, 35-50 mm. Great for hoodies and caps. 4:5.

### 6. Group shot (2-5 people)
Sells: community. Staggered depth (not a police line-up), different poses, one person looking at
another, at most one looking into lens. 28-35 mm, eye level, FL or knee. Each person in a
different SKU or colourway. 4:5 or 16:9. Keep to <= 5 people for consistency.

### 7. Portrait / MCU with accessory
Sells: caps, beanies, collars, hood details, face of the brand. 85 mm, eye level, soft key with
hard edge light, background separated. 4:5.

### 8. Detail / macro
Sells: quality. Print texture, puff or crack, fleece, rib cuffs, embroidery, woven label, hand
pulling a cuff. 100 mm macro, raking side light. 1:1 or 4:5. Often the swipe-2 slide.

### 9. Motion still (frozen action)
Sells: life. Walking toward/away, mid-stride, hood being pulled up, jacket mid-swing. Shutter
implied ("slight motion blur in the hands only"). Good start frame for image-to-video.

### 10. Flat-lay / still life (no model)
Sells: the set. Overhead, garments folded with intent, props from the brand world (Bible with a
worn cover only if the brand allows it, keys, film camera). 1:1 or 4:5. Catalogue and carousel
end slides.

### 11. Keyable plate (green screen)
Sells: flexibility. The same look can go on any background later (brand colours, location photos,
type behind the subject, seasonal sets) and into motion via image-to-video. Full length with
space around the figure, 50mm, even light. Prompt clause: "seamless, evenly lit chroma-key green
backdrop (#00B140) filling the frame including the floor, lit separately with no shadows; soft
key front-left and white rim lights from behind separating hair and garment edges; no green
spill". Works with bone, black, grey and red garments. Key with a green-dominance matte
(g - max(r, b)) plus despill, not a YUV chroma key: YUV keys eat dark shoes and hair. Add a soft
contact shadow when compositing.

## A balanced 8-frame set (template)

1 environmental FL (place), 2 back-print hero, 3 MS front with attitude, 4 detail macro,
5 flash candid, 6 sitting on steps, 7 group, 8 portrait with accessory. Vary lens:
35 / 85 / 50 / 100 macro / 28 / 35 / 35 / 85. No two consecutive frames share size and angle.
