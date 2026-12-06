# Camera, light and takes

How real UGC is shot, turned into settings for AI generation and for a helper filming the real product. Evidence: `research_notes/UGC craft/2026-10-24/UGC-CRAFT.md` §2–4 (92 measured clips, six talker sheets in `sheets/`).

## 1. Take structure: copy the template's, not a general rule

| Family | Measured | What to generate |
|---|---|---|
| Talking try-on, skit, car selfie | 0 cuts in 20–38 s (S11, S21, S31, S32, S06) | **One unbroken Seedance take**, 12–15 s; trim, don't cut |
| Arm-spread, turn, mirror loop | 0 cuts, 8–21 s | one take |
| Hold-up → wear, transition, before/after | 1–2 cuts | two matched takes, cut on motion |
| POV walk | a cut every 1.3–2.5 s | 4–7 shots of 1.5–2.5 s |
| Flat-lay swap, beat montage | 0.35–1.4 s shots | many short RF shots cut on the beat |
| GRWM, three ways | a cut per action, 1.5–2.5 s | one short clip per action |

Why one take for talkers: the sellers never cut, and the owner rejected cut-together Seedance beats with a continuous voice as "abrupt and AI" (`seedance-ugc-method`).

## 2. How a one take stays alive (copy these into the motion beats)
- **Walk-in close-up:** start full body at 2–2.5 m, walk to about 0.5 m to show the print or cuff, step back. This replaces a punch-in.
- **Product to the lens:** pull the cuff or hem up to the lens for 1–2 s.
- **A turn every 4–8 s:** front → back → front.
- **Busy hands:** hood, hem, drawcords, a mug. Never still for more than about half a second ("keeps shifting weight… never still", REALISM.md).
- **Eye contact while talking, glance away while showing** (VidMob 2020: lens gaze under half the clip gave 1.7× CTR).

## 3. Camera presets (paste the matching capture clause into the still and the motion prompt)

| Preset | Real-world setup | Prompt clause |
|---|---|---|
| **P1 Propped try-on** | back camera 1×, phone propped at chest-to-waist height, 2–2.5 m, vertical, full body, ~10% headroom | "filmed on an iPhone propped on a shelf at waist height, back camera, static frame, full body with a little headroom, small autofocus and exposure shifts, no gimbal" |
| **P2 Selfie talker** | front camera at arm's length, eye level or a little above, chest-up | "selfie video on a phone held at arm's length, eye level, chest-up, natural handheld sway" |
| **P3 Car selfie** | front camera on the dash or in hand, parked, daylight | "phone on the dashboard of a parked car in daylight, chest-up, seat and window behind her" |
| **P4 Mirror selfie** | phone at chest, full-length mirror, real room | "mirror selfie with the phone at chest height, full body in a bedroom mirror, phone casing plain" |
| **P5 Follow-cam** | friend walking behind, handheld at chest height | "a friend's handheld phone at chest height walking a step behind, gentle walk sway" |
| **P6 Top-down** | phone on a stand over a bed or blanket | "top-down phone shot from a stand above a bed, window light from one side" |
| **P7 0.5× outfit** | ultra-wide, low, full outfit in a small room | stills only; avoid on talking faces (warped teeth and hands read as AI) |

Framing numbers: face 6–12% of frame height in full-body try-ons (median 9% across 80 clothing winners); subject ≥ 50% of frame height at 0 s; print sharp at a third to 40% of frame width; keep faces and prints out of the top 14% and bottom 35% (RULES gate 16).

**Mirroring:** front-camera apps and mirrors reverse text. Our prints always read correctly in the final frame: fit the true print unmirrored, or flip the whole frame, and check the hand that holds the phone still looks right.

## 4. First frame for Seedance (4K first)
- Make it at 4K (Nano Banana 2.1, height 4096, $0.089), fit the real print with `print_fit.py` at 4K, check at 100%, then downscale only if the model needs it (`video-stills-4k-first`).
- **Medium framing.** A wide first frame plus close face references made Seedance insert a punch-in cut.
- Already moving: mid-step, arms rising, mid-word mouth shape.
- Light already neutral (see §6), real place, lived-in clutter, an unretouched slightly soft look. Pick the most believable of several stills, not the sharpest.
- The print area flat to the camera when a lettered print must be read (lettered prints only on straight-on garments).
- Prompt: `prompt-craft` template (e) for the still, (c) when the cast needs a blank garment for print_fit, (f) for the motion.

## 5. Motion references
- **Best:** the owner's own phone clip of the move (filmed by a helper; the owner stays off camera), or a mannequin render of a creator move from `content/video/research/mocap/` (tests only until the owner OKs posting, `creator-rigs-tests-only`).
- Never pass creator footage to a posted render without the owner's OK; 035 used muted seller clips and stayed "tests only".
- Exclude from `@video1`: the person, outfit, room and the **garment size and fit** ("NOT its oversized size or fit").
- Blur faces in a talking motion reference and say "mouth only from @audio1" (lip-sync lesson, clip 12).
- Check the reference for hard cuts and stop before them; stretching with setpts is fine.

## 6. Light

| Situation | Real UGC | Prompt clause |
|---|---|---|
| Daytime room | facing a window 1–2 m away, overcast or north light, a white wall opposite | "soft daylight from a window in front of her, neutral 5600K white balance, no colour grading" |
| Home evening | ceiling light + a lamp, mixed warm and cool | "warm ceiling light mixed with blue evening light from the window" |
| Car | daylight through the windscreen | "flat daylight through the car windows" |
| Night outdoors | street or forecourt light, a passing headlight | "sodium street light and a passing car's headlights" |
| Avoid | ring light (circular catchlight = "influencer setup"), golden hour, Portra, teal-orange | — |

A warm first frame passes its warmth into the clip; the house grade guards the garment colour but can't fix a source that is off (finishing skill QC).

## 7. Shooting real product footage (RF, helper or no hands)
- **Who's in frame:** nobody, or a non-founder helper's hands. Never the owner's face or hands (`ads/films/SCALABLE-TIKTOK-FORMATS.md`).
- **Moves that need no hands:** a hanger turning in a gust (fan or open door), a folded hoodie dropped onto a table or stone wall from out of frame, a hood falling, a garment sliding off a chair.
- **Phone:** back camera 1×, 4K30, lock focus and exposure (tap and hold), HDR off, wipe the lens, phone on a stand. Record room tone for 10 s.
- **Light:** window light; no ring light.
- **Frame:** no neck tags, blank labels, supplier names or packaging logos (gate 2).
- **Takes:** 3 per shot; 60–90 s of raw per 15–30 s deliverable; name files by beat (`hook_drop.mov`, `body_fold.mov`).

## 8. Seedance motion prompt checklist
- "ONE single unbroken shot from start to end, no cuts, no punch-in, no reframing."
- The camera preset clause from §3, said first and last.
- Timed beats (0–1 s, 1–n s, n s–end), each one action.
- "Whenever she talks she looks straight into the phone lens… her mouth stays visible"; "blinks naturally and often"; "never still for more than half a second".
- Fit lock: "length, width and sleeve length come ONLY from @ImageN".
- Exact print position spelled out ("7:13 on the OUTER side of the sock").
- 720p when the print is under about 4 in; 480p is fine for big prints, accessories and socks.
- End: a closing action, then hold about 1.5 s after the last word.
