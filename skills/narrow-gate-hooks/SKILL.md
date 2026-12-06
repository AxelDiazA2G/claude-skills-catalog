---
name: narrow-gate-hooks
description: Make Narrow Gate short-form videos (TikTok, Reels, Shorts) that hook in the first 2 seconds, built from proven top niche videos rather than taste. Covers picking a reference video, copying its hook structure and in-camera action (never its footage or words), generating frame-0 stills and clips (MachGen routing), voice-over (Eleven v4 with tags, narrator Chris O.), captions, independent QA, posting as tagged tests and reading 2 s / 6 s retention to double down on winners. Use whenever asked to make, script, remake or test a Narrow Gate video, hook, ad or voice-over, or to "do more like the top videos".
---

# Narrow Gate hooks: data-based video pipeline

Every video starts from proof. Follow these steps in order. The background is in `content/video/research/hooks-2026-10/`: `PLAYBOOK.md`, `dataset/FINDINGS.md`, the reference clips' `ANALYSIS.md` and the 9 research reports.

## 0. Read first
- `RULES.md` §3 gates. These matter most:
  - **4** (verse correct at 100% in every frame)
  - **8** (cast speech only via Seedance; narration only via Eleven v4; never as a customer, reviewer or founder)
  - **10** (print or verse readable and a hook line from frame 0)
  - **12** (music licence; TikTok paid = Commercial Music Library only)
  - **15** (never imply the viewer's religion; no scripture over a face staring into the lens)
- `content/video/research/hooks-2026-10/PLAYBOOK.md` §2–3: targets and first-2-second rules.
- The latest `dataset/FINDINGS.md`. Refresh it weekly (step 7).

## 1. Brief line (nothing is generated without it)
`Reference: <account, views, URL> · Visual family: <A native phone / B cinematic verse / C one take> · Hook structure: <pattern> · In-camera action: <what happens 0–2 s> · Product/verse in frame 0: <what>`

**Visual families** (`content/video/research/hooks-2026-10/VISUAL-ANALYSIS.md`):
- **A, native phone:** cut every 1.2–2.8 s, visibly handheld, real light, one POV line on screen throughout, ends on the print full-frame plus "wearnarrowgate.com" or "link in bio".
- **B, cinematic verse:** letterboxed inside 9:16, dark and desaturated, slow or locked camera, centred quote, narration or verse text.
- **C, one continuous take:** 8–15 s, no cuts, steady phone, single label.

Generation length and camera follow the family: A = several short handheld takes; B = dusk or night letterboxed takes; C = one 10–15 s take.

**Hook structures**, from the spoken and on-screen first lines of the niche top 50 (`dataset/raw/transcripts/`):

| Pattern | Reference | Our form |
|---|---|---|
| Reference-first | savedcore 4.2M "Jesus says in Matthew chapter 6…" | "Jesus says in Matthew chapter seven, verse thirteen…" then KJV |
| Myth correction / contrarian | godsworkclothes 5.3M; nomads 3.4M | "The narrow gate isn't about being exclusive…" |
| Number-first | ganif280 8.3M "6:07. Anybody heard that?" | "Seven thirteen. Most people have walked right past it." |
| Wisdom line + reason | oursaviorking 20.7M | "Sometimes the right road is the one with almost nobody on it…" |
| Rhetorical question | clemens.aep 5.4M | "If a gate is wide enough for everyone… why…?" |
| Numbered list | daily____prayers 6.8M | "Three verses about the narrow way." |
| Call-out | kingdommantra 4.5M | Careful: no viewer-religion claims (gate 15) |
| POV text line (silent) | covnt 5.7M, saintlyguard 433K | "POV: wearing MT 7:13 through …" + follow-cam |
| Print claim (silent) | lagarmeropa 3.7M | Print fills the frame + claim label |
| Plan vs reality skit (silent) | heis_energy 1.4M | Confident stride, then stuck in the narrow gap |
| Objection → reveal (silent) | godsworkclothes 3.7M | Folded hoodie snapped open to the print |

**Rules that held across the winners:**
- Speech or the visual event starts at 0:00.
- The first sentence is complete and specific (a number, a reference or "you").
- Scripture or product comes **second**.
- 24 of 26 open with on-screen text.
- Subject or print is large in frame 0.

**Out:** first-person testimonial lines spoken by a narrator or the cast ("my favorite hoodie"), faked stranger reactions, Bible props.

## 1b. Remake rules that convert
Sources: `10-ai-creator-workflows.md`, `11-ai-remakes-that-convert.md`.
- **Pick the winner by proof:**
  - **Organic:** at least 5× its creator's median views.
  - **Paid:** live 60+ days, or 8–12 live variants of one concept.
- **Keep:** hook mechanism, beat order, shot sizes, text placement and timing, offer.
- **Change:** product (always ours), cast, setting, words, music.
- **Prefer demo structures:** print push, fold reveal, fit check, POV walk, back reveal. Ipsos/Syracuse 2026: AI remakes of simple demos matched or beat the originals on sales, while jokes and emotional ads lost.
- **Never trust a generated print.** Verify it at 100%; patch from a verified source (DF3 or the print files) or composite it in post. End on a still, legible print frame.
- **It must not look like AI.** Disguised AI beat everything and obvious AI lost to everything (369M impressions).
  - Run the post chain on every clip: upscale, light blur, grain, grade, 30 fps export, real ambient bed.
  - Avoid glossy, oversaturated or symmetric frames.
- **Use real proof:** about 3 s of real product footage (the owner's phone) in every winner beats render quality. Real people make the hero ad; AI makes the test volume.
- **Motion reference:** prefer the owner's own phone clips (a walk-behind, a hoodie shake) as the motion driver, not other creators' footage.
- **Disclosure:** turn on the platform AI labels; never present an AI customer or testimonial (FTC up to $53,088 per violation).

## 2. Frame 0 (stills)
**Gate 20, strict (owner 2026-10-29: "The extreme closeup zooms and matching we are doing to verify that everything is aligned, is a strict rule").** Every generated or edited image with a print, logo, embroidery or garment edit is verified before anyone sees it:
- **Placement** is measured from the garment's own lines: the centre line at the garment's lean (from the hem, seams and collar; ribs and cuff on beanies; the centre seam on caps), never from the body pose.
- **The print's angle** is read from its own straight edges or stems (`print_fit --tilt` + = top to the viewer's RIGHT).
- **Size and offset** match the approved photos of the same product and the Printify mockup.
- **The whole image and a 1:1 zoom** are viewed with the measured lines drawn on.
- **No over-editing:** check with `fabric_check_1029.py`; skin keeps its pores; no halos or pushed colour. Fixes reduce processing, never add.
Record it with `ads/posts/bold-2026-10/optionb/verify_gate.py` (`qc/verify/F.json`, tied to the file's sha1). The publisher refuses anything without one. Full text: RULES.md gate 20.
Use `narrow-gate-stills` (Nano Banana Pro 2K, 9:16, $0.079) with the phone-daylight capture.
- **Composition clause:** the subject fills at least half the frame height; the print is sharp at a third to 40% of frame width; the top quarter is open for text; nothing important in the bottom fifth.
- **Print references:**
  - black back: DF3 task `38ed1dab-…`
  - bone back: P2 task `5cbb2b00-…`
  - never P1, which reads "BNTCC YS IN"
- **QC:** every print at 100%; faces against `ads/editorial/cast-packs/`.

## 3. Motion (MachGen; quote the price first)
| Shot type | Model | Cost |
|---|---|---|
| Single subject, product, back view, b-roll | MiniMax-H3-Turbo 768p 6 s | $0.06 |
| Crowds, acting, comedy beats, fit checks | Kling-v3 720p 5 s | $0.40 |
| Any cast speech | Seedance (2.5, else 2.0) only | quote first |
| Any still feeding a video (first/last frame, refs, fit image) | Nano Banana 2.1 at **4K** (height 4096, $0.089), print_fit at 4K, before the video step (owner rule 10-24, memory `video-stills-4k-first`) | quote first |
| Folded → open reveals | MiniMax first-and-last frame (2 sources) | $0.06 |

Prompts describe only the change: one action in three beats, one camera behaviour, plus a keep-clause for the print. Shoot 015's `PLAN.md` and `clips/queue.tsv` are the worked example.

## 4. Voice-over (only when the format needs it)
- **Model and voice:** Eleven v4 with tags, narrator **Chris O.** (`O25OBJSCm417f6WHn13t`), stability 0.4, similarity 0.8. Speed and style are ignored on v4. Tags: `[curious] [thoughtful] [softly] [serious] [matter-of-fact] [short pause] [exhales]`.
- **No leading tag pause:** speech must start before 0.15 s, so measure it with `silencedetect`.
- **Scripture** is KJV, word for word.
- **API:** the MCP key lacks some permissions, so call `https://api.elevenlabs.io/v1/text-to-speech/<voice_id>` directly with the key read from `~/.claude.json`. Never print the key.
- **Logging:** save to `ads/sound/vo/<shoot>/` with `SOURCE.txt` and `SCRIPTS.md`.

## 5. Edit (the edit only helps)
- **Picture:** each spoken line gets a shot that *shows* it, with cuts on phrase pauses.
- **Captions:** burned in (A9) and inside the safe zone.
- **Builders to reuse:** `content/video/tests/hook-001/build.py` (labels, music bed at bar 25, loudness −14 LUFS / ≤ −1.5 dBTP with a final limiter) and `printpatch.py`, which fixes garbled or upscaled prints by lettering from DF3.
- **Timing:** labels use frame-index timing.

## 6. QA, then post as a tagged test
- **Independent physical QA** by an agent that isn't the maker, for obvious defects only (owner 2026-10-21): a 1× watch plus about 1 frame per second, zooming only where the print, a face, hands or the action visibly break. Keep the report to one short table. Record it in `ads/posts/APPROVED.csv`.
- **Tag each post** with its reference and pattern in the scheduler log.
- **Variants** must differ in their first frame. Never put two posts with the same hook shot in the same week.
- **Ask before posting.** Public posting and deleting scheduled posts need the owner's OK each time.

## 7. Read the numbers and loop
- **48 h after posting:** read 2 s and 6 s retention, average % watched, and shares and saves in TikTok Studio. Never judge on likes.
  - **Targets:** organic 2–3 s hold ≥60–70%.
  - **Paid floor:** 20% at 2 s, 12% at 6 s.
- **Double down:** each winning pattern gets 5 new scripts or shots in the same structure. Losers are dropped.
- **Weekly:** refresh the dataset with treg (about $0.15; the method is in `FINDINGS.md` §1) to catch new hooks.
- **Paid** (when spend resumes): measured winners only, with a views or traffic goal and Commercial Music Library audio.
