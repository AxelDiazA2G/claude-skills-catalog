# Negative prompting

How to keep things out of an image or clip without inviting them in, per model, with the evidence.

Evidence keys: **[A]** vendor documentation · **[S]** research paper · **[B]** third-party API schema or
reseller docs · **[C]** our own runs (37 images, not a controlled test) · **[D]** practitioner blog ·
**[INF]** inference.

## The short version

1. **Describe the wanted end state first.** "Plain solid seamless bone-white background, one flat
   colour" beats "no busy background". Google, OpenAI and Black Forest Labs all teach this [A].
2. **Remove the cause before excluding the symptom.** Knots came from the word "balloon"; the ghost copy
   came from a motion-blurred reference; sparkles came from "glossy highlights" with no named source [C].
3. **Exclude only real risks**: things the model adds by habit to this kind of image, things a literal
   reading invites, and things that showed up in the last render. One short line at the end, concrete
   nouns, grouped.
4. **Edits carry one or two corrections, each written as the desired state,** plus a keep list.

## Which models have a separate negative field

| Model | Separate negative field | What the vendor says | How we keep things out |
|---|---|---|---|
| Nano Banana 2.1 (Gemini image) | None in the Gemini API [A]. MachGen's `generate_image` exposes a `negative_prompt` field, `edit_image` does not; whether MachGen passes it to Nano Banana is unverified | "Describe what you want, not what you don't": write "an empty, deserted street with no signs of traffic" instead of "no cars" (Vertex AI Gemini image docs; Google Developers Blog, "semantic negative prompts") [A]. Iterate in multi-turn edits [A] | positive constraints in the prompt + a short exclusion line; don't rely on MachGen's field until tested |
| GPT Image 2 | None | State exclusions and invariants explicitly ("no watermark", "no extra text", "no logos"); for edits "change only X" + "keep everything else the same", and repeat the preserve list each iteration (OpenAI cookbook prompting guide) [A] | constraints section at the end; preserve list on every edit |
| Seedance 2.0 / 2.5 | None in the fal API schemas (prompt, duration, resolution, aspect ratio, audio) [B] | ByteDance's prompt guide renders only with JavaScript; not read. Higgsfield skills record that Seedance 2.0 parses negative lists as scene description (empirical, carried to 2.5 by assumption) [C/D]. Practitioners put 3–6 items in one closing line [D] | positive phrasing; exclusions tied to each reference role; one short closing line |
| Kling v1–v3 | Yes: `negative_prompt`, with `cfg_scale` (default 0.5); fal's default value is "blur, distort, and low quality" [B] | official Kling docs not retrieved | use the field for artefacts only (blur, warping, flicker), keep content constraints in the prompt |
| FLUX (Black Forest Labs) | None: "FLUX.2 does not support negative prompts" [A] | describe the positive opposite ("If this thing wasn't there, what would I see instead?"); models focus on the named thing, so "a person without glasses" tends to produce glasses; words placed first get more weight [A] | positive description only |
| Stable Diffusion / SDXL / SD 3.5 (Stability) | Yes: `negative_prompt` on the current Stable Image endpoints (up to 10,000 characters); older v1 used negative-weighted text prompts [B] | — | classic negative field; still keep it short (see research below) |
| MiniMax, HiDream-O1 | not checked | — | positive phrasing in the prompt |

Sources: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/gemini-image-generation-best-practices ·
https://developers.googleblog.com/how-to-prompt-gemini-2-5-flash-image-generation-for-the-best-results/ ·
https://ai.google.dev/gemini-api/docs/image-generation ·
https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide ·
https://docs.bfl.ml/guides/prompting_guide_flux2 · https://docs.bfl.ml/guides/prompting_guide_t2i_negative ·
https://fal.ai/models/bytedance/seedance-2.0/text-to-video · https://fal.ai/learn/tools/seedance-2-0-vs-kling-3-0 ·
https://fal.ai/models/fal-ai/kling-video/v3/standard/text-to-video/api ·
https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters-diffusion-stable-ultra-text-image-request-response.html ·
`~/.claude/skills/higgsfield-seedance-2-5/SKILL.md` (reference roles, positive-phrasing law),
`~/.claude/skills/higgsfield-prompt/SKILL.md` § No Negative Prompts.

## Why naming a thing can make it more likely

- Writing "without a pink elephant" made DALL-E 3 and Stable Diffusion exaggerate the elephant: the
  negated concept becomes a strong prior ("Do not think about pink elephant!", arXiv 2404.15154) [S].
- Even a dedicated negative-prompt field can create the object when it acts early in diffusion
  ("reverse activation"; ECCV 2024, arXiv 2406.02965; small sample: 5 prompts × 10 seeds) [S].
- Negative prompting failed to remove pink elephants, white bears and gorillas in SDXL and SD3
  (arXiv 2410.23054) [S].
- Nano Banana is a multimodal language model rather than a CLIP-text diffusion model, so it probably
  parses "no X" better [INF]. Google still recommends positive description for it [A].

So don't name things that were never a risk ("no elephants" in a hoodie prompt adds an elephant
concept), and phrase every constraint you can as the state you want.

## What actually happened in our round-2 runs [C]

Source: `research_notes/Design lab/designs/2026-10-24-img2/PROMPTS.md` (37 Nano Banana 2.1 images). Every
brief ended with an "Exclude:" line and had strong positive constraints (one idea, plain seamless ground,
named softbox). Effects can't be separated, but the pattern is clear.

| Constraint | Result | Reading |
|---|---|---|
| "no sparkles, no stars, no glow, no halos, no lens flare" on every call | no sparkle or glow clutter in any of the 8 picks; "every round-1 failure named in the brief is gone" | worked; naming them did not bring them back |
| "no drop shadow", "no shadow cast on the background" | P02 still had a drop shadow; the rest were clean | mostly worked |
| background "no gradient" without "no vignette" | P02 and P09a got a vignette; P09b added "no vignette" and it was gone | a specific named exclusion fixed a specific habit |
| "no outline stroke" (P03c); edit "remove the thin white outline" (R09b) | P03c clean; R04b, R06, R09a, P10b got a thin white outline; R09b kept a faint one | a model habit: exclusions reduce it, retouching finishes it |
| "no drips, no floating droplets" (R04a); "no zips, no labels" (P06b) | none appeared | worked |
| "no box, no walls, no clamps" for a word "squeezed into a slot" (P10a) | no literal box | pre-empting a literal reading worked |
| "no eyes, no faces, no balls" after P01a's cartoon eyes (R12, R13) | no eyes | worked, but the real fix for the letters was a new construction (P01b) |
| ghost copy of the word (P06a) | fixed in P06b by dropping ref 10 plus "one single sharp layer of lettering only: no duplicate, no blurred copy, no echo" | remove the cause; the positive phrase states the end state |
| balloon knots (P02), party foil (P07), garland (R10) | not fixable by exclusion; the nouns "balloon", "foil", "spheres" carried them | change the noun ("sculpture", a garment material) |
| "FIND IT" came out "FIND'IT" (P05a) | fixed in P05b by naming the word space and banning punctuation | positive + negative pair |
| "seven rings", "twisting", "perfect circle", "word width about 74%" | 4 rings, no twist, ovals, 92% width | positive numeric and geometric constraints are ignored; fix in edit, code or padding |

## Positive conversions

| Instead of | Write |
|---|---|
| no busy background | plain solid seamless bone-white background, one flat colour |
| no blur | everything in sharp focus, every letter equally sharp |
| no extra words | only the word "FEW", nothing else in the image |
| no duplicate text | one single sharp layer of lettering only |
| no oval | a perfect circle with an even round outline |
| no plastic-looking chrome | hard near-black and bright reflection bands, crisp white highlights |
| no party balloon | an inflated vinyl sculpture with welded seams |
| no clutter | one object centred with generous empty margin |
| not dark | bright, evenly lit, flat overcast daylight |
| no people (plates) | completely empty |
| no logos on shoes | plain unbranded white sneakers |
| no AI skin | natural skin texture with visible pores and a few flyaway hairs |
| no shaky camera (video) | static locked-off camera on a tripod |
| no cut (video) | one single unbroken shot from start to end |

## How to write an exclusion line when you need one

- **Position:** the last line, after every positive slot. Never inside the subject sentence.
- **Form:** `Exclude: <3–10 concrete nouns>`, grouped: light effects (sparkles, stars, glow, halos,
  lens flare) · extra content (extra words or letters, figures, props) · marks (logos, watermark) ·
  surface habits (drop shadow, vignette, outline stroke).
- **Concrete nouns only.** "no cheap look", "no AI feel", "nothing ugly" do nothing.
- **Tie reference exclusions to the role,** in the same sentence: "@image2 is ONLY for the matte latex
  finish. Do not copy its letters, words, people or colours." For Seedance: "@video1 is motion only; NOT
  its outfit, NOT its oversized size or fit" (memory `seedance-garment-fit-lock`).
- **Seedance audio:** never put "no music" inside the `()` music bracket; it reads as a music cue
  (`higgsfield-seedance-2-5`).
- **Separate negative field** (Kling, SDXL): artefacts only ("blur, warping, flicker, extra fingers"),
  not content.

## Feedback loops when editing

- Use `edit_image` with the last good task as `source`. Re-anchor on the master, never on a drifted
  frame; stop after 2–3 chained edits (fashion-editorial-direction workflow step 8).
- Write the edit as **keep + change + end state**:
  `Refine this render, keeping the same <material>, <lighting>, <camera> and <background>. Change only:
  <one or two corrections, each described as the finished state>. Keep everything else exactly the same.`
- **Good (R09b, PICK 6):** "remove the thin white outline around the disc so its edge is just a soft
  rolled chrome rim; make seven evenly spaced, perfectly round, smooth ripple rings ...; make the arched
  doorway at the centre deeper, with a clear flat threshold, straight sides and a perfect round top." Each
  change names the result. (The ring count was still ignored.)
- **Bad:** "the door is wrong, it's oval, too many rings, the outline is ugly, make it better." A list
  of complaints names every unwanted thing and none of the wanted states.
- **Know when to stop.** R04c would not change its oval silhouette and R08b kept 4 rings: the model
  doesn't fix geometry or counts in edits. Move that fix to code, Blender or retouching.
- **Repeat the preserve list every time** (OpenAI guide [A]); identity, print area, colour and framing
  drift otherwise.
