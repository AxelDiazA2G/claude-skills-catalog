# Light, flash and film looks for stills

Describe the physical source: what it is, where it is, how big, what colour, what shadow it
throws. Paste one fixed lighting clause per location into every prompt of that location, then
add one per-shot line. Mood words ("moody", "cinematic") do nothing; sources do.

## Light recipes

| Name | Prompt clause | Shadow | Use |
| --- | --- | --- | --- |
| Open shade | "in open shade beside a building on a bright day, soft even light from the sky, no direct sun on the model" | Soft, low contrast | Lookbook, true colour of garments |
| Overcast | "flat overcast daylight, soft shadowless light, slightly cool" | None | Lookbook, Fear-of-God neutral |
| Hard noon sun | "hard midday sun directly overhead, short black shadows under the brow and chin, bright concrete" | Hard, short | Graphic streetwear, strong colour |
| Golden hour | "low late-afternoon sun from the left at about 10 degrees, long hard shadows across the steps, warm but not orange" | Long, hard | Church steps, warm faith mood. Always write "not orange" or it oversaturates |
| Backlit golden | "sun low behind the model, rim of light on hair and shoulders, face in soft shade lifted by reflected light from the pavement" | Rim | Walk-away, silhouettes with print readable |
| On-camera flash night | "direct on-camera flash at night, hard frontal light, bright subject, background falling to near black, hard flash shadow on the wall behind" | Hard, behind subject | Street candids, Corteiz/early Supreme |
| Flash + ambient (dragged shutter) | "on-camera flash mixed with a slow shutter at dusk, subject sharp, city lights behind streaked into short trails" | Hard + blur | Energy, nightlife |
| Window | "large window to the right, soft directional light, deep shadow on the left side of the face" | Soft, directional | Indoor portrait, detail |
| Single hard spot | "one hard light from high left, everything else in shadow, 8:1 contrast" | Very hard | Dramatic campaign, monolith look |
| Stained glass / church interior | "coloured light from a stained-glass window falling across the floor, the model in soft shade" | Soft + coloured patches | Faith brands; keep colour patches off the print |

Contrast in words: "soft, low contrast (2:1)" for catalogue; "medium contrast (4:1)" for
editorial; "high contrast, deep shadows (8:1)" for drama.

## Film and camera looks

| Look | Clause | Brand fit |
| --- | --- | --- |
| Portra 400 | "shot on 35mm Kodak Portra 400, natural warm skin, soft pastel highlights, fine grain" | Warm editorial, faith, golden hour |
| Tri-X 400 B&W | "black and white 35mm Kodak Tri-X 400, deep blacks, visible grain, high contrast" | Monochrome campaign, archive feel |
| Fuji 400H / Superia | "35mm Fujifilm, slightly green shadows, cool highlights" | Street, overcast |
| Point-and-shoot flash | "compact point-and-shoot film camera with built-in flash, slight vignette, date-stamp free" | Candids, Y2K street |
| Medium format | "medium format 6x7, shallow depth of field, creamy background, very fine grain" | Premium lookbook, Fear of God |
| Phone / UGC | "shot on a phone, natural HDR, slightly wide, real room" | UGC, fit checks |
| Digital clean | "full-frame digital, crisp, neutral colour" | E-commerce on-model |

Rules:
- Grain, halation and vignette are better added in finishing (cinematic-camera finishing chain)
  than as bare prompt words; a bare "film grain" softens the whole frame. Naming a film stock is
  fine because it implies a full colour response.
- Keep one look per shoot. Mixing Portra warm frames with cold digital frames breaks a carousel.
- Grade the set afterwards to one LUT (color-grade skill) so AI drift in white balance is
  removed.

## Depth of field
- "Background softly out of focus" works; "bokeh" summons fairy lights.
- For back-print heroes keep the whole torso sharp: "the back of the hoodie in sharp focus,
  background softly blurred".
