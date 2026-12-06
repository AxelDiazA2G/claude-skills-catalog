# Voice and script

Evidence: `content/video/research/hooks-2026-10/ugc-speech/REPORT.md` (114 transcripts), `shop-sellers/HOOKS.md` (18 voiced sellers), `research_notes/UGC craft/2026-10-24/UGC-CRAFT.md` §6. Written scripts that the owner approved on video: `ads/sound/vo/023-batch/SCRIPTS.md` → shoot 035.

## 1. Who may speak

| Voice | Allowed | Never |
|---|---|---|
| Cast presenter (Seedance only, gate 8) | presenting the product: "look at the back", "this one says", "it comes in black", true facts | "I bought", "mine", "I've washed it", "obsessed", "changed my life", body or fit claims about themselves, faith testimony |
| Narrator (Eleven v4, Chris O. `O25OBJSCm417f6WHn13t`) | explainers, reading the print, comment replies, KJV | posing as the founder or a customer |
| Owner (⚠ only with his explicit OK) | the maker's honest voice: "we printed", "I made this", replies to real comments | appearing on camera (face or hands) |

Cast presenter voices (023-batch): Mara = Lyan `OHbs18UsFunlwffsTLNn`, Noa = Lauren B `EQymf553LnGArWPRBol1`, Grace = Hallie `jpICOesdLlRSc39O1UB5`, Priya = Nicole `54FMJGnzgRE67pxXGHg4`, Eli = Kai `hfqsl1OMbiWsgPpht3el` (Young Jamal `6OzrBCQf8cjERkYgzSg8` was the owner's pick in shoot 019), Caleb = Nixon `x0zyVzEOyBsW5ZIYSbLe`. Settings there: v4, stability 0.35, similarity 0.75. Never clone a real creator's voice (the plugin skill `make-ugc` does; we don't).

## 2. Word budgets

| Speaker | Rate | 8 s | 12 s | 15 s | 20 s |
|---|---|---|---|---|---|
| Creator / presenter (measured) | 3.0–3.6 words/s | 24–28 | 36–42 | 40–50 | 55–65 |
| Narrator VO (broadcast norm, 150 wpm) | 2.5 words/s | 18–20 | 28–30 | 35–38 | 45–50 |

- Leave 1.5 s after the last word (trim rule) and about 1 s of action before the CTA.
- Count spoken words: "Matthew seven thirteen" is 3 words; "wearnarrowgate.com" is 4–5.
- Seedance renders up to 15 s per take; longer seller formats get compressed, not extended.

## 3. The script patterns

**P-SELL (talking try-on, T09/T10).** The measured seller order:
1. Hook, 0–2 s: 3–8 words, a stakes or curiosity line, no greeting, no brand name ("Okay, the back of this hoodie though.").
2. Read the print, 3–6 s: "It says *Enter ye in*. Matthew seven thirteen."
3. One clause of meaning (optional): "Strait means narrow."
4. Two features, each said while shown: "Thirteen and a half ounces, all cotton." (thumb on fabric)
5. A true fit or colour fact: "It comes in bone and black." / "It's boxy, it hits at the hip."
6. CTA, last 3–5 s: "Link's right below." (Shop: "It's in the cart below.")
7. Warm close (optional): "Okay, bye."

**P-READ (T11, T24).** Print words at 0.0 → reference → one meaning line → why we printed it → CTA.

**P-REPLY (T13).** Answer the comment in sentence 1 → show it → KJV line → one reason → CTA.

**P-SKIT (T15).** "Wait, what's on your back?" / "Matthew 7:13." / "What does it say?" / the verse / a reaction line. The joke is about the print, never a product claim.

**Paid-UGC frame for reference:** hook (0–3 s) → problem (3–8 s) → solution/demo (8–20 s) → proof → CTA (last 3–5 s). For apparel the "problem" is fit doubt or styling, and our "proof" can only be facts we can show.

## 4. Lock vs ad-lib
- Lock the first line and the CTA word for word (they carry the hook and the compliance).
- Write the middle as natural speech with glue words ("okay", "like", "so", "honestly"), sentences of about 8 words, a restart allowed. The owner rejected fragment lines ("Seven thirteen. Feel that.") as nonsense.
- Slang belongs in on-screen text, not in the mouth.
- One concrete detail per sentence.

## 5. Facts and wording rules
- Facts only from `ads/editorial/product-truth/<handle>/truth.json`, `brand/HEAVYWEIGHT.md` and the live product page. Colours only if on sale (gate 6).
- Say "Matthew 7:13", never "MT 7:13", in speech, captions and the post caption (search phrase rule, `tiktok-search-phrases`).
- KJV word for word for any verse; "strait", not "straight".
- No scarcity, dates, "out now", "selling out" (gate 3). No "made to order", "print on demand" or supplier names (gate 2). Returns wording only from `brand/RETURNS.md` (gate 14).
- No claims about the viewer's religion ("If you love Jesus…" was cut from 023 for this reason; gate 15). Talk about the verse, the garment or "we".
- **Prices:** gate 1 bars prices on screen and in captions. The owner approved spoken prices in the 035 batch; ask before speaking a price in a new video.

## 6. Recording the voice line
- Eleven v4 via the direct API (key from `~/.claude.json`, never printed). One light tag at the start at most (`[casual]`, `[warm]`); no leading pause: speech must begin by 0.15 s (check with `silencedetect`).
- Two takes per line; transcribe each locally (mlx-whisper medium); pick the one with all words present and no words more than 8 dB under the median.
- Save to `ads/sound/vo/<shoot>/` with `SOURCE.txt` (voice id, settings, phrase timings) and `SCRIPTS.md`.
- Clean 48 kHz voice in; degrade to phone sound only after generation.

## 7. After Seedance renders speech
1. Transcribe the render (mlx-whisper medium) and diff it against the script.
2. Repeated phrase → a short jump cut at word boundaries. Dropped line → re-render.
3. Mouth-to-voice offset: measure and shift if needed (clip 12 needed +0.58 s).
4. Phone-real audio (REALISM.md): high-pass about 130 Hz, −6 dB at 250 Hz, +4 dB at 3 kHz, light compression, a real room or street ambience 12–18 dB under the voice, distance gain when the speaker is far. Then `ng_finish.py --audio voiced`.

## 8. Script deliverable format (one per video)

```
# <shoot>-<nn> · Template T09 · Mara · MT 7:13 Hoodie, Bone
Proof: S11 3.10M (link) · S21 2.19M (link) — one take, read the print by 5 s
Goal: TikTok organic, search "matthew 7:13 hoodie" · Length 14 s · Words 44

| t (s) | Picture (camera P1) | Spoken (locked = **bold**) | On screen | Sound | Product |
|---|---|---|---|---|---|
| 0.0–2.0 | mid-step toward lens, smiling | **Okay, the back of this hoodie though.** | THE BACK THOUGH (top third) | room tone | worn, front arch |
| 2.0–5.5 | turns, back to lens, arms out | It says enter ye in. Matthew seven thirteen. | speech chunks | — | back print flat |
| 5.5–9.0 | walks in, pulls cuff to lens | It's thirteen and a half ounces, all cotton… | speech chunks | — | cuff close-up |
| 9.0–12.0 | steps back, half-turn | It comes in bone and black. | speech chunks | — | full body |
| 12.0–14.0 | points down | **Link's right below.** | — | — | print visible |
| 14.0–15.5 | smile, hold | — | — | — | — |
```
