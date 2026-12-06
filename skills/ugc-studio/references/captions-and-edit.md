# Captions, text and the edit

Evidence: `research_notes/UGC craft/2026-10-24/UGC-CRAFT.md` §7–8 and §10; text specs and safe zones in `content/video/research/hooks-2026-10/06-text-voice-sound.md` §1.3–1.4. House specs win where they differ: RULES gates 10, 16, 18 and A9, `narrow-gate-finishing`.

## 1. What real UGC puts on screen

| Clip type | On-screen layer | Seen in |
|---|---|---|
| Silent reveal / try-on | one sticker line, top third, held the whole clip (or swapped once at 8.5–9.5 s to the product line) | GLO S03, S12, S20; Covnt, scarepane |
| Talker | TikTok auto-captions: white, dark outline, 3–5 words, above the head or lower-middle | S11, S21, S40 |
| Fit check | a spec block: "147 lbs / Size / XSmall" centred on the body; "Color / Size: True to Size (L)" top-left | S18, S34 |
| Reply | the platform reply bubble at frame 0 | Forty-Six Ten, S36 |
| POV | a POV bar held the whole clip | Covnt, Saintly Guard |
| Outfit reveal | about a third use **no text**: the reveal is the hook | `reveal-graphics/GRAPHICS.md` |

## 2. Our caption system (house versions of the above)
- **Font and style:** TikTok Sans Bold, white with a black stroke (7% of size) and a soft shadow; NG style via `render_overlay.py` (72 px, y ≈ 0.16 for the hook line). Minimum 44 px.
- **Safe box:** x 120–960, y 285–1400 (gate 18). Nothing over the print, and on TikTok Shop nothing over the product at all ("Do not overlay any text or stickers on the product").
- **Hook line:** ≤ 7 words, up at 0.0 s, held ≥ 1.5 s, different from the spoken line, written with the search phrase ("Matthew 7:13").
- **Speech captions (A9):** static phrase chunks of 3–5 words that change on phrase boundaries, timed from the whisper word timestamps. **No karaoke, bounce, pop-by-word or highlight templates** (gate 10 bans kinetic type and templates), even though CapCut presets are the trend.
- **Placement for talkers:** above the head or in the upper-middle band, so the print (chest or back) stays clean and the UI doesn't cover them.
- **Spec block:** garment truth only ("Size L · 24.5 in chest flat · 13.5 oz"), never invented body numbers for an AI person.
- **Count:** one hook line plus at most two later cards in a 10–15 s film (System1: many words cut emotion 7–12%).
- **No AI tag on screen** (gate 15); disclosure goes in the platform toggle and the post caption (see compliance.md).

## 3. Edit order (CapCut-era practice, done in our own tools)
1. Lay the take(s); for one-take templates keep the take whole.
2. Trim the head so motion or speech starts by 0.15–0.3 s; trim the tail to voice end + 1.5 s.
3. Cut Seedance ad-libs at word boundaries (short jump cuts are fine, the owner OK'd them).
4. Captions on, so pacing is visible.
5. Hook line, then the later cards.
6. B-roll only where a beat needs proof (fabric, cuff, back print), 0.8–2 s each, on cuts.
7. Foley on visible events (fabric, a clap on a swap, a drop), synced to the frame.
8. Punch-ins only if the template has them: 5–8% scale on one hero word, ≥ 8 s apart, ≤ 6 a minute; never on one-take talkers (the walk-in already does it).
9. Music bed and mix, then `narrow-gate-finishing`.

## 4. Cuts and transitions that belong to UGC
- **Cut on motion:** the shake of a hanger, a step, a spin, a clap. The cut hides inside the movement.
- **Hand swipe / cover the lens:** two takes, identical framing; cut inside the motion blur of the hand.
- **Jump on the beat:** same spot, outfit A → B on the downbeat.
- **Beat cuts for swaps:** 0.33–0.5 s at the start, then 1–2 s (measured on Travisdrake S04/S08).
- **No:** whooshes, risers, zoom-blur or glitch presets, kinetic type (gate 10); speed ramps on AI footage (Seedance judders in fast motion).

## 5. Sound in the edit
- **Voiced:** the speaker's own voice, phone-real EQ, room or street ambience 12–18 dB under, music 18–24 dB under or none. `ng_finish.py --audio voiced`.
- **Silent reveal:** one cleared track; the hit on the payoff; for TikTok uploads the silent track can be replaced with an in-app CML sound. `--audio silent` or `--audio music --song`.
- **Licensing:** RULES gate 12. TikTok paid = Commercial Music Library only; Meta business = Sound Collection or cleared Pixabay p-tracks; never another creator's sound or voice.
- **Series:** one track per series (GLO used one song across six winners).
- **Sonic mnemonic:** a frame-0 transient (latch click, fabric thud) helps attention and brand recall (06 report §4.2).

## 6. CTA in the edit
- Last 3–5 s, one CTA, said and shown, then the warm close or the held print.
- **TikTok Shop video:** "tap the cart" / point down-left; no URL, handle, "link in bio", DM or QR code anywhere in the video, caption or bio prompts (redirection is prohibited).
- **Organic (not Shop-linked):** "wearnarrowgate.com" on the last frame and in the caption, or "link in bio".
- **Paid:** keep the line in the safe box; the platform CTA bar covers the bottom.
- **Never** a price on screen (gate 1), a date, "out now" or scarcity (gate 3).

## 7. Endings
- Talkers: warm close, then 1.5 s hold.
- Reveals: hold the print still and sharp for 1.5 s; the music resolves.
- Loops: last frame matches the first.
- The owner watches once in a player, so every film needs a real ending (`video-review-process`).

## 8. Cross-posting
- Export once at 1080×1920 through `narrow-gate-finishing`, never re-upload a TikTok download (watermarked Reels are ranked down; Instagram also ranks down borders and mostly-text Reels).
- Rewrite the caption per platform; keep "Matthew 7:13" in the first line; 4–5 hashtags, the phrase tag first.
- A 4:5 copy only for Meta feed placements; check nothing important is cut.
