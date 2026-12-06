# Compliance: who may appear, what may be said, what must be disclosed

Our rules come first (RULES.md §3 and the memory rules); the platform and legal layers below explain why they exist and add what our rules don't cover. Sources and grades: `research_notes/UGC craft/2026-10-24/UGC-CRAFT.md` §12.

## 1. People on camera

| Who | Rule | Source |
|---|---|---|
| The owner | **Never on camera: no face and no hands.** Real-product footage uses a hanger, a table drop, wind, or a non-founder helper's hands | RULES gate 8 ("the founder never appears"); `ads/films/SCALABLE-TIKTOK-FORMATS.md` F4; coordinator note 2026-10-24 |
| The owner's voice | Only with his explicit OK for the format and the script; then he speaks as the maker, honestly | owner instruction for this skill |
| AI cast | Frozen cast only (gate 7); may present or play a character; speech only in Seedance (gate 8); never a customer, reviewer or founder; max two people, one looking at the lens (gate 9) | RULES; `cast-speech-seedance-only` |
| Helpers / friends | Hands or full presence are fine with their consent; a written OK if their face is shown; they may only say what is true for them | FTC; common practice |
| Strangers | Never staged or AI-generated reactions. Real strangers only with a release and only their own words | FTC fake-review rule; X3 |

**Supersedes:** HOOK-LIBRARY cards B4, B5 and E2 and parts of `07-creator-ugc-founder.md` §7 that put the owner's hands on camera. Use the helper / hanger / drop versions (templates T13, T20, T21).

## 2. Words

| Never | Why |
|---|---|
| AI cast saying "I bought", "mine", "I've washed it", "obsessed", "my order", "it changed my life" | FTC: endorsements must reflect a real user's experience; "You can't talk about your experience with a product you haven't tried"; virtual influencers count as endorsers (2023 Guides) |
| Reviews, star ratings, review counts we don't have | FTC 2024 rule on fake reviews and testimonials "by someone who does not exist" |
| "Selling out", "back in stock", "out now", dates, countdowns | RULES gate 3 |
| "Made to order", "print on demand", Printify, blanks, supplier names | RULES gate 2 |
| Prices on screen or in captions | RULES gate 1 (spoken prices only with the owner's OK; 035 had them) |
| "If you love Jesus…", "Christian girls:", anything that asserts the viewer's religion | RULES gate 15; Meta personal-attributes policy |
| Returns wording other than `brand/RETURNS.md` | RULES gate 14 |
| Fit numbers for an AI body | the person doesn't exist; TikTok Shop forbids AI changes to size |
| Comments we wrote ourselves | gate 3 / FTC; reply only to real comments |

## 3. Product truth
- The garment reference is the truth sheet `ads/editorial/product-truth/<handle>/sheet-<colour>.jpg`; prints are never drawn by the model (blank + `print_fit.py`); fit comes from the on-body fit image (RULES gate 5; `product-truth-kits`, `ai-prints-never-drawn`, `seedance-garment-fit-lock`).
- TikTok Shop's AI rules (2026-09-02) say the same thing as law of the shop: AI may not change size, colour, material, quantity, accessories or features, animate a static product into something it isn't, or show results the product can't deliver.
- Only products and colours on sale (gate 6). Print method honest: flat DTG/DTF, no puff (gate 5).

## 4. Disclosure, by layer

| Layer | What to do | Notes |
|---|---|---|
| AI label, TikTok organic | "AI-generated content" toggle ON for every post with AI cast or AI footage | Seedance C2PA is stripped by our finish, so the auto-label won't fire |
| AI label, TikTok ads | Ads Manager "contains AI-generated content" toggle per ad; re-check after duplicating a campaign | Spark Ads inherit the organic post's label |
| AI label, TikTok Shop | the toggle, or on-screen text / sticker / description note; "especially" for synthetic faces and voices | false disclosure is also a violation |
| AI label, Meta | "AI info" self-disclosure on upload and in Ads Manager | photoreal AI people may get the label beside "Sponsored" |
| AI label, YouTube Shorts | "Altered or synthetic content" toggle | auto-label since 2026-05 if undisclosed |
| Our caption line | "AI-generated cast · real hoodie · real print" in the post caption (not on screen: gate 15) | HOOK-LIBRARY house rules |
| Commercial label, own brand | TikTok content disclosure "Your brand" → "Promotional content" | **unverified whether required for our organic posts; owner decision** |
| Helper or creator paid in product or money | TikTok "Paid partnership" / Meta "Paid partnership" / YouTube branded content, plus "ad" said and shown at the start | FTC: "Don't assume that a platform's disclosure tool is good enough" |
| Paid ads with an AI person shown in New York | GBL §396-b (in force 2026-06-09): the ad must "conspicuously disclose" a synthetic performer; $1,000 / $5,000 | **conflicts with gate 15's "no AI tag on screen"; owner decision + legal check before paid AI-cast ads** |
| EU audiences | AI Act deep-fake disclosure from 2026-08-02 | the platform label plus the caption line is the minimum |

Never strip AI markers on purpose (`-map_metadata -1` is banned in the finishing skill).

## 5. TikTok Shop video rules (when a video carries a product link)
- **No off-platform redirection:** no URL, handle, "link in bio", DMs, QR codes, phone numbers. CTA = the cart.
- **No still-frame content:** no static images, screenshots, or slideshows without original narration; "content without live speech or human presence" counts as low quality; aim for ≥ 3 s of dynamic content with no stills or loops.
- **No text or stickers over the product.**
- **Each post unique;** no reposting old content. Posting caps apply (US 2026: about 30 shoppable videos a day; five non-interactive shoppable posts in seven days can trigger a cap).
- **Show the product properly:** at least one full-angle view (front, side, back), close-ups plus long shots, real-life use.
- **AI:** allowed when disclosed and accurate; no impersonation or false endorsement; never in LIVE (no AI voices or pre-recorded clips in LIVE).

Practical read: Shop-linked videos should be talking templates (T09–T12) or REAL footage with a narrator, with the AI toggle on. Silent music-only reveals stay organic (no product link) unless a person is clearly present and moving.

## 6. Music and other people's material
- RULES gate 12 for every track. TikTok business and paid = Commercial Music Library; Meta paid = cleared tracks or Sound Collection.
- Never reuse another creator's footage, audio, face, voice or words in a posted video. Study copies stay in the research folders.
- Duet / stitch uses another person's clip inside ours: owner decision per case.
- Creator-derived motion rigs: tests only until the owner OKs posting (`creator-rigs-tests-only`).

## 7. Posting
- Every public post, schedule or delete needs the owner's OK (`owner-autonomy-hooks`, `narrow-gate-hooks` §6).
- Spend (generation above the quoted amount, any paid boost) needs the owner's OK (`spend-on-hold`).
- Record the template ID, references and pattern in the scheduler log; log QA in `ads/posts/APPROVED.csv` / `PHYSICAL-QA.md`.
