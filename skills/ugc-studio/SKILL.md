---
name: ugc-studio
description: >
  Make Narrow Gate UGC-style short videos (TikTok, Reels, Shorts, TikTok Shop) from an idea and a product,
  backed by data: pick a proven template from a library of 25 real formats with views, likes and units sold;
  make the 4K first frame and fit image; write the timed script and shot plan (takes, camera, words,
  captions, sound); route generation (Seedance for speech, Kling or MiniMax for silent motion, real product
  footage without the owner on camera); edit, finish, QC and test. Use it whenever someone asks for a UGC,
  creator-style or influencer-style clip, try-on, fit or outfit check, GRWM, haul, unboxing, review-style,
  "would you wear this", POV, skit, comment-reply, green-screen or talking-presenter video, a TikTok Shop
  product video, or how real UGC is shot (takes, angles, voice-over, captions, editing), even without the
  word "UGC". Also use it to check whether a UGC idea is honest to make with an AI cast. `narrow-gate-hooks`
  still owns hook research and the 2 s / 6 s loop.
---

# UGC studio

Real UGC looks effortless because it follows a few hard patterns: a propped phone, one continuous take,
speech at 0.0 s, the product worn from frame 0, the print read aloud, a fit fact, one CTA at the end.
This skill turns those patterns, measured on 92 winning clothing clips and the platforms' own rules,
into a repeatable pipeline that our AI cast and real product footage can follow honestly.

Research: `research_notes/UGC craft/2026-10-24/UGC-CRAFT.md` (craft, platforms, law) on top of
`research_notes/Hook investigation/2026-10-24/` (hooks) and `content/video/research/hooks-2026-10/`.

## Read first (every time)

- `RULES.md` §3, especially gates 1–3 (no prices on screen, no dropship cues, no scarcity), 4–5 (print
  correct and honest), 7–9 (cast, speech, look), 10 (one idea, hook event by 0.3 s, no kinetic type), 12
  (music licence), 15 (ad policy, AI toggles), 16 and 18 (formats, finishing).
- `references/compliance.md` before choosing a template. Three facts shape everything:
  1. **The owner is never on camera, face or hands.** Real footage uses a hanger, a table drop, wind or a
     helper's hands. His voice only with his explicit OK.
  2. **The AI cast presents; it never plays a customer, reviewer or founder** (FTC; gate 8).
  3. **TikTok Shop videos** need speech or a person, real motion, no text over the product and no
     off-platform CTA.
- Spend is on hold: quote every price and get the owner's OK for anything that isn't $0.

## The pipeline

### 1. Brief: idea + product → goal
Write `BRIEF.md` in a new shoot folder, `ads/editorial/shoots/<next number>-ugc-<slug>/`:
- product, colour (on sale?), print size and position from `ads/editorial/product-truth/<handle>/truth.json`,
  facts from `brand/HEAVYWEIGHT.md`;
- the idea in one sentence;
- goal and placement: organic reach, search, TikTok Shop link, or a paid test (decides the CTA and rules);
- cast (women-first: Mara, Noa, Grace, Priya lead) or no person.

### 2. Pick a proven template
Open `references/templates.md` and use its "Picking a template" table (big print vs coded print,
Shop vs organic, reach vs search vs shares). Copy into the brief:
- the template ID and its honesty label (✅ CAST, ✅ NARR, ✅ REAL, ⚠ OWNER; never an X card);
- 2–3 proof clips with links, views, likes, date and units sold where known;
- the brief line from `narrow-gate-hooks` §1 plus `Template: Tnn`.

If no card fits, find a new reference through `narrow-gate-hooks` (dataset refresh) and add a card to
the library with its numbers before making anything. Proof bar: ≥ 5× the creator's median views
(organic) or 60+ days live (paid). Keep the mechanism, beat order, shot sizes and text timing; change
the product, cast, place, words and music.

### 3. The 4K still (first frame, references, fit image)
- Every still that feeds a video is 4K first: Nano Banana 2.1 at height 4096 ($0.089), then
  `ads/src/print_fit.py` at 4K, checked at 100% (`video-stills-4k-first`, `ai-prints-never-drawn`).
- Prompts: `prompt-craft` template (e) UGC phone still from a real template photo (vibe only), or (c)
  when the cast needs a blank garment for print_fit; add the camera-preset clause from
  `references/camera-and-takes.md` §3.
- Medium framing, already moving, real lived-in place, neutral light, faces and prints out of the top
  14% and bottom 35%. Make the on-body fit image from the truth kit's real measurements.
- Grade UGC stills with `ads/src/phone_look.py`; routing, references and QC per `narrow-gate-stills`.
- Show the contact sheet before any motion spend.

### 4. Script and shot plan
Write `script.md` in the beat-sheet format of `references/voice-and-script.md` §8: time, picture
(camera preset), spoken words (hook and CTA locked), on-screen text, sound, product state.
- Take structure copies the template (`camera-and-takes.md` §1): one-take formats stay one take.
- Word budget: presenter 3.0–3.6 words/s (40–50 words in 15 s); narrator 2.5 words/s.
- Pattern: P-SELL, P-READ, P-REPLY or P-SKIT (`voice-and-script.md` §3). Presenting lines only.
- Captions and CTA per `references/captions-and-edit.md`; Shop videos CTA to the cart, never a URL.

### 5. Generate
| Need | Route | Rules |
|---|---|---|
| Any speech (presenter, skit) | Seedance 2.5, one unbroken take, ≤ 15 s; 480p ≈ $2.1–2.6, 720p ≈ $4.8–5.8 per 15 s | `higgsfield-seedance-2-5` dialect; `prompt-craft` (f); voice bound as `@audio1`; eye contact; fit lock; 720p for prints under ~4 in |
| Silent acting, crowds, two people | Kling v3, $0.40 per 5 s | one action in three beats; keep clause for face and print |
| Single-subject product or back shots | MiniMax-H3-Turbo, $0.06 per 6 s | prints hold; fold reveals failed twice, don't use MM for them |
| Real product proof | phone, helper or no hands, $0 | `camera-and-takes.md` §7 |
| Voice line | Eleven v4: cast voices in `ads/sound/vo/023-batch/SCRIPTS.md`, narrator Chris O. | `voice-and-script.md` §6 |

Motion references: the owner's own phone clips (filmed by a helper) or mannequin rigs; creator-derived
material is tests only. After every Seedance render: `ads/src/seedance_dejudder.py`, mlx-whisper
transcript vs script, jump-cut ad-libs, trim to voice end + 1.5 s, physical QA sheet
(`references/checklists.md` §5). Log every task and price in the shoot's `tasks.tsv`.

### 6. Edit and captions
Follow `references/captions-and-edit.md`: keep one-take templates whole, hook line at 0.0 s, static
phrase-chunk captions (no kinetic templates), nothing over the print or product, foley on visible events,
one CTA in the last 3–5 s, a real ending. Reuse `content/video/tests/hook-001/build.py` and
`content/video/research/hooks-2026-10/reveal-graphics/render_overlay.py` (style NG).

### 7. Finish
Run `narrow-gate-finishing` (`ads/src/ng_finish.py video … --audio voiced|music|silent`) and its full
QC. Watch the preview on a phone.

### 8. QC, review and test plan
- `references/checklists.md` §5–8: clip QC, edit, compliance sign-off, independent physical QA,
  `APPROVED.csv` scores ≥ 4.
- Send the owner the actual files with one line each: template, proof link and numbers, what is AI and
  what is real, cost. Variants must be visibly different ideas.
- Post only with his OK, as a tagged test, with the AI toggles on. Read 2 s / 6 s hold, % watched,
  shares, saves and link or Shop clicks at 48 h (`checklists.md` §9), then double down or drop, and
  write the result back under the template's Proof.

## Reference files

| File | Read when |
|---|---|
| `references/templates.md` | choosing the format (step 2); 25 makeable templates + 5 never-fake, each with proof, shots, script, captions, sound, edit, CTA |
| `references/camera-and-takes.md` | first frame, motion prompt, camera preset, light, a real-footage shoot |
| `references/voice-and-script.md` | who may speak, voices, word budgets, script patterns, the beat-sheet format |
| `references/captions-and-edit.md` | captions, text, cuts, transitions, sound mix, CTA, endings, cross-posting |
| `references/compliance.md` | people on camera, banned lines, product truth, AI and commercial disclosure, TikTok Shop rules |
| `references/checklists.md` | brief, stills, script, generation, clip QC, edit, compliance, review, test plan |

## Related skills (link, don't copy)

- `narrow-gate-hooks`: hook research, dataset refresh, first-2-second rules, 2 s / 6 s loop.
- `prompt-craft`: every still and motion prompt (templates c, e, f; checklist).
- `narrow-gate-stills`: MachGen routing, cast packs, still QC.
- `narrow-gate-finishing`: grade, interpolation, audio chain, text specs, export, physical QA sheet.
- `higgsfield-seedance-2-5`: Seedance reference roles and beats.
- `fashion-editorial-direction`, `camera-operation`, `lighting-design`, `on-camera-performance`: craft depth.
- `make-ugc` (plugin): its trend pull and three stop points are useful; don't use its presenter cloning
  or voice cloning of real creators, or its unrestricted route for real faces.
