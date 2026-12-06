# Checklists

Tick every box in order. A failed box means fix or regenerate, never ship. The finishing QC itself lives in `narrow-gate-finishing` (QC before packaging); this file covers the UGC-specific checks around it.

## 1. Brief (before any spend)
- [ ] Product and colour are on sale (gate 6); facts pulled from `truth.json` and `brand/HEAVYWEIGHT.md`.
- [ ] Template picked from `templates.md`, with 2–3 proof links and their numbers copied into `BRIEF.md`.
- [ ] Proof passes the remake bar: ≥ 5× the creator's median views (organic) or 60+ days live (paid), and posted within about 24 months.
- [ ] Honesty label is ✅ (or ⚠ with the owner's written OK in the chat). No X-card format.
- [ ] Goal and placement written: organic reach / search / TikTok Shop link / paid test.
- [ ] Brief line written: `Template · Reference (account, views, URL) · Family · Hook · In-camera action 0–2 s · Product/verse in frame 0 · Route · Price`.
- [ ] Price quoted (4K stills $0.089 each, Seedance per second, Kling per 5 s); the owner OK'd anything that isn't $0.
- [ ] This week's other posts don't open on the same shot or first line.

## 2. Stills (first frame, references, fit image)
- [ ] Every still that feeds a video was made or finished at **4K** (`video-stills-4k-first`).
- [ ] Built from a real template photo (vibe only, not its place) for UGC frames (`stills-from-real-templates`), prompt-craft (e) / (c).
- [ ] Garment blanked, real print fitted with `print_fit.py` at mockup scale and garment angle; checked at 100% (letters, size ±10%, centring, tilt, ink mix).
- [ ] Lettered prints only on straight-on garments; mirror frames read correctly.
- [ ] On-body fit image at true fit from the truth kit, same room.
- [ ] Medium framing; subject already moving; faces/prints out of the top 14% and bottom 35%.
- [ ] Real lived-in place; neutral light; no logos, readable signs or gibberish text; plain unbranded shoes; no crosses or Bible props.
- [ ] Face matches the cast master (no drift).
- [ ] Contact sheet shown to the owner before motion (`video-review-process`).

## 3. Script
- [ ] Word count fits the length (presenter 3.0–3.6 words/s, narrator 2.5).
- [ ] First line 3–8 words, speaks at 0.0, no greeting, no brand name; CTA locked; one CTA.
- [ ] Presenting lines only for the cast; no ownership, review or body claims.
- [ ] "Matthew 7:13" spelled out; KJV exact; theology check for explainers.
- [ ] No price on screen, no scarcity, no dropship cues, no viewer-religion claims.
- [ ] TikTok Shop version: no URL or "link in bio".
- [ ] Beat sheet complete: time, picture, words, on-screen text, sound, product state.

## 4. Generation
- [ ] Seedance for any speech; one unbroken take; eye-contact, blink and mouth-visible lines; fit lock; print position spelled out.
- [ ] 720p if the print is under about 4 in.
- [ ] Motion reference checked for hard cuts; faces blurred if it talks; creator-derived material marked "test".
- [ ] Every task id, price and file logged in the shoot's `tasks.tsv` / `log.md`.

## 5. Clip QC (before the edit)
- [ ] `seedance_dejudder.py` run on every Seedance clip.
- [ ] Transcript (mlx-whisper medium) matches the script; repeats jump-cut, dropped lines re-rendered.
- [ ] Physical QA sheet at 5 fps over every hand–garment span plus 2 fps over the whole clip: no garment wrapping two limbs, no self-finishing garments, no print sliding or mirroring, no dark-blur drops.
- [ ] Print correct at 100% in motion (6 fps crops); no garbled letters mid-turn.
- [ ] Fit matches the fit image (no dress-length hoodies).
- [ ] Lip-sync offset measured; eyes on the lens while talking.

## 6. Edit
- [ ] Take structure matches the template (one take stays one take).
- [ ] Speech or the visual event starts by 0.15–0.3 s; ends voice + 1.5 s or on a held print.
- [ ] Hook line at 0.0 s, ≤ 7 words, ≥ 1.5 s, in the safe box, not over the print or product.
- [ ] Speech captions burned in (A9), static phrase chunks, no kinetic templates.
- [ ] Sound: own voice + room tone / one cleared track; hit on the payoff; licence per gate 12.
- [ ] CTA in the last 3–5 s only.
- [ ] `ng_finish.py` run (voiced / music / silent); the finishing skill's QC passed; watched on a phone.

## 7. Compliance (sign-off line in `BRIEF.md`)
- [ ] No owner face or hands; owner voice only with his OK.
- [ ] No fabricated reactions, reviews, comments or purchases.
- [ ] AI toggles planned for each platform; caption line "AI-generated cast · real hoodie · real print" when AI cast appears.
- [ ] Paid + AI cast + New York reach → owner decision recorded (compliance.md §4).
- [ ] TikTok Shop rules if product-linked (compliance.md §5).
- [ ] Independent physical QA by someone other than the maker, logged in `PHYSICAL-QA.md`; score ≥ 4 on every QUALITY-BAR line in `APPROVED.csv`.

## 8. Review package for the owner
- [ ] The actual file(s) sent, not a description.
- [ ] Variants are visibly different ideas (different first frames), compared side by side.
- [ ] One line per file: template, proof link + numbers, what is AI and what is real, cost.
- [ ] Ask before posting; posting, scheduling and deleting each need his OK.

## 9. Test plan (after posting as a tagged test)
- [ ] Tag: template ID, reference, hook pattern, cast, product, platform, post time.
- [ ] Read at 48 h in TikTok Studio / IG Insights / YT Studio, never on likes:
  - 2–3 s hold ≥ 60–70% organic (paid floor 20% at 2 s, 12% at 6 s)
  - average % watched 50–60% for 10–15 s cuts
  - shares and saves per view vs our median; profile visits; product-link clicks / Shop views
  - search share of views (we're at 0.2%; the phrase rule exists to raise it)
- [ ] Compare against the template's proof (like rate, completion) and against our own best (01: 3.9 s average hold).
- [ ] Winner → 5 new variants in the same template with different first frames; loser → drop the template for this product, note why in the template's evidence.
- [ ] Paid only for measured winners, when spend reopens: views goal first, then site visits; CML audio on TikTok.
- [ ] Log the result back into `templates.md` (add a line "Ours: …" under Proof) so the library learns.
