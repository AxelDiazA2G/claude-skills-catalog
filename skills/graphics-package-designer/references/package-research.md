# Graphics package research: documentary, explainer and YouTube series

Research input for the forced `graphics-package-designer` skill. It covers videos drawn in code (fframes or HyperFrames).
Compiled 2026-10-21.

**Labels used throughout:**
- **[S]** means the claim is documented in a cited source: a primary spec, a peer-reviewed study, the studio's own page, or reputable reporting.
- **[H]** means it is a heuristic: craft practice, a third-party convention, or our own inference.

When a number comes from a third-party summary of a spec rather than the spec itself, the entry says so. Vendor and "growth" blogs repeat many caption and thumbnail statistics. Those that could not be traced to a method are marked as such.

---

## 0. What the sources actually document (and what they don't)

| Area | Primary sources found | Gaps |
|---|---|---|
| Caption timing and size | Netflix Timed Text Style Guide; BBC Subtitle Guidelines (via the BBC TTML validator and quoted copies); DCMP Captioning Key; WCAG; Szarkowska & Gerber-Morón 2018 eye-tracking study | No controlled study of *karaoke / word-highlight* captions on retention |
| Safe areas | EBU R95 (16:9); Netflix Titles & Graphics; BBC 9:16 subtitle region; Meta 9:16 safe-zone percentages (quoted by third parties) | TikTok and YouTube Shorts publish no official pixel maps. Every px map is third-party |
| Title design | Art of the Title, ASC (Saul Bass), Pentagram's own case pages, Stash/Art of VFX (Elastic) | No studio publishes its internal type-scale numbers |
| Vox, Johnny Harris, Kurzgesagt, Polyphonic, Lemmino, MKBHD | Style breakdowns, aescripts (Harris maps), font-ID forums | **No official style guides exist publicly.** Font names are community guesses. Treat every "they use X" as [H] |
| Period print | Wikipedia/LAPL on Cheltenham, ATF gothics, Linotype Legibility Group; telegram-form collectors | Exact 1900s column measures come from one secondary source |
| Thumbnails | YouTube's A/B ("Test & Compare") docs via vidIQ/Descript; vidIQ 500-breakout study (2026); MrBeast production doc | No public controlled CTR study on faces or word count. Most "+30% CTR" claims have no traceable method |

---

## 1. The package as a system

### 1.1 What a "package" is
- **[S]** Broadcast and streaming packages are one designed system: main title, end credits, lower thirds and in-film graphics, all made together. Pentagram did the identity, title sequence, end credits and "other motion graphics" for both seasons of Netflix's *Cheer*. They reused the same typography across the director's *Last Chance U: Basketball* and *Wrestlers*, which became "a visual signature" for him. https://www.pentagram.com/work/cheer
- **[S]** Elastic made the main title *and* the in-film graphics for *Slay the Dragon* from one idea, architectural models of city blocks. https://www.stashmedia.tv/slay-dragon-documentary-main-titles-elastic/
- **[S]** Elastic's *A Man Named Scott* separates two text roles with colour alone: the film's credits and Kid Cudi's lyrics. That is a role system expressed in colour. https://www.artofthetitle.com/feature/top-10-title-sequences-of-2021/
- **[S]** Pentagram's identity for the PBS show *Third Rail with OZY* uses two families: a logotype in Ferry and Brandon Text as the secondary face. https://www.itsnicethat.com/news/pentagram-third-rail-with-ozy-graphic-design-050118
- **[S]** Saul Bass carried one fragmented-figure symbol across the *Anatomy of a Murder* title sequence, the poster, the trade ads and the LP sleeve. One idea serves every surface. https://www.artofthetitle.com/title/anatomy-of-a-murder/ · https://theasc.com/article/modern-approach-to-film-titling/
- **[S]** Bass's working rules were reduction and "symbolise and summarise": a title has seconds to set the mood, so anything that doesn't earn its place is noise. https://www.thegraphicdesignschool.com/design-history/saul-bass/
- **[S]** Emily Oberman of Pentagram: "Good titles hint at the story to come without spoiling it or being didactic." https://www.pentagram.com/motion-graphics-film

### 1.2 Type system rules for the skill
- **[H]** Use **two families at most**, for example a period or display face plus a neutral workhorse sans. The display face is for titles, the wordmark and quote cards. The workhorse is for captions, labels, notes and lower thirds. Pentagram's Ferry plus Brandon and the BBC's single-family Reith system follow this pattern ([S] for the examples).
- **[H]** Use a small modular scale with **five to six sizes** at a 1.25–1.333 ratio, locked per role. No ad-hoc sizes.
- **[H]** Cap the package at **six to eight named text styles** in total (family × weight × size × case). Each role gets exactly one style.

**Roles (one style each, [H]):**

| Role | Purpose | Typical face | Case |
|---|---|---|---|
| `caption` | Burned-in speech text | Workhorse sans, medium/semibold | Sentence case |
| `hook` | First 0–2 s statement (often equals the title) | Display or heavy sans | Sentence or caps |
| `label` | Date / place / name / object callout | Workhorse sans, caps or small caps, tracked | Caps |
| `note` | Annotation adding a fact the narration doesn't say | Workhorse italic or condensed | Sentence |
| `lower3` | Name + role of a person | Workhorse: name bold, role regular | Mixed |
| `title` | Episode / chapter / end card | Display face | Per brand |
| `quote` | Quoted words + source line | Serif or display for the quote, workhorse for the source | Sentence |
| `doc` | Period-document text (diegetic) | Period face (outside the 2-family cap because it is "in world") | Period |

- **[H]** Period documents are *props*, not package text. Their faces don't count against the two-family cap. Package text never mixes into them.

### 1.3 Safe areas and grid

**16:9 broadcast**
- **[S]** EBU R95 sets action-safe at 3.5% per edge (93% box) and graphics-safe at 5% per edge (90% box). https://tech.ebu.ch/docs/r/r095.pdf
  - At 1920×1080, graphics-safe = 96 px left/right and 54 px top/bottom. Action-safe = 67 px and 38 px.
- **[S]** Netflix has no strict requirement but recommends Title Safe at 90% and Action Safe at 93% of 16:9. Moving text only needs to be readable inside safe action "at some point". Graphics canvas must be UHD (3840 wide). Common HDR text guidance is 100–400 nits. https://partnerhelp.netflixstudios.com/hc/en-us/articles/360034536253-Titles-Graphics-Requirements-Best-Practices
- **[S]** The older SMPTE convention is action 90% and title 80%. https://en.wikipedia.org/wiki/Safe_area_(television)

**Caption region**
- **[S]** BBC online 16:9: subtitles stay inside the central 90% vertically and the central 75% horizontally. That is ≥240 px from each side at 1920 wide.
- **[S]** BBC 9:16: the region is reversed, central 75% vertically and 90% horizontally. That is ≥240 px top and bottom and ≥54 px each side at 1080×1920.
- BBC sources (third-party copy of the guidelines plus the BBC's own validator):
  - https://broadcastwriter.com/2024/12/12/bbc-subtitle-style-guide-2024/
  - https://github.com/bbc/ttml-validator/discussions/10

**9:16 social**
- **[S, third-party quoting Meta]** Meta's unified 9:16 safe zone: keep text out of the top 14% (269 px), the bottom 35% (672 px), and 6% each side (65 px) at 1080×1920. https://www.cinerads.com/blog/meta-ads-video-creative-best-practices
- **[H]** TikTok and Shorts have no official px maps. Third-party maps disagree:
  - TikTok: top 108–130, bottom 320–484, right 120–164, left 60.
  - Shorts: top 110–120, bottom 300–420, sides 48–140.
  - Sources: https://postplanify.com/blog/social-media-safe-zones-2026-complete-guide · https://www.xyla.ai/tools/social-media-sizes/ · https://blitzcutai.com/blog/best-caption-placement-short-form-video
- **[H]** The conservative cross-platform box is a centred **900×1400** text area. The strictest third-party version is 900×1160. https://syllaby.io/blog/aspect-ratios-safe-zones-shorts-reels-tiktok/
- **[H] Lint 9:16 safe rect = x 90–990, y 270–1250** (the intersection of Meta's percentages and the TikTok/Shorts maps). Captions sit around y 1050–1250, which keeps them above the bottom UI band and below faces.

**Grid**
- **[H]** 16:9: a 12-column grid inside the 90% box, with a baseline of 1080/60 = 18 px. All text aligns to it.
- **[H]** 9:16: a 6-column grid inside the safe rect, same baseline.
- **[H]** Lower thirds always sit at one fixed anchor, for example bottom-left of graphics-safe, x=96 and baseline y≈1080−54−caption band. Labels attach to subjects, not to the grid.

### 1.4 Motion behaviour per role
- **[S]** Broadcast practice: lower thirds stay on long enough to read twice, typically 3–6 s.
  - School of Motion: "at least 3–6 seconds"; read it twice before pulling it.
  - Frame.io: read every word twice.
  - UNO's brand guide: ≥6 s.
  - Sources: https://schoolofmotion.com/blog/sports-lower-thirds · https://blog.frame.io/2017/12/04/create-lower-thirds-titles-that-dont-suck/ · https://www.unomaha.edu/office-of-strategic-marketing-and-communications/online-brand-guide/photography-and-videography/lower-third-id-graphics.php
- **[H]** Lower thirds animate in and out over 8–15 frames, and come in a beat after the person starts speaking. https://wpsauce.com/bottom-third-what-a-bottom-third-is-in-video-production-how-lower-third-graphics-work-and-how-to-design-effective-on-screen-information/
- **[S]** The Vox house style renders graphics at 12 fps inside a 24 fps edit for a hand-made stutter. It uses a yellow highlighter sweep on quotes and kinetic type timed to the narration (third-party breakdown, not Vox). https://earnedits.com/how-vox-style-edits-are-built/
- **[H]** Each role has one motion signature, so the viewer learns the grammar. Default timings:

| Role | In | Hold (min) | Out | Easing | Notes |
|---|---|---|---|---|---|
| caption | cut or 2-frame fade | per CPS (see §2) | cut | — | Never bounce or scale per word |
| hook | 6–10 f | ≥ read-time ×1.5, within 0–2 s it must be *legible by frame 12* | 6 f | ease-out | One per video |
| label | 8–12 f (leader draws, then text wipes) | max(1.5 s, words×0.3 s + 0.5 s) | 6–8 f | ease-out in / ease-in out | One at a time |
| note | 10–14 f | max(2 s, chars/15 s) | 8 f | ease-out | Reads as handwritten or typed: no pop |
| lower3 | 10–15 f | 3–6 s | 8–12 f | ease-out | Re-show after long absence |
| title / end card | 18–36 f | 2–4 s | 12–24 f | slow ease | Bespoke per show |
| quote | 12–20 f | words/3 per s + 1 s | 12 f | linear-ish | Source line appears with or after the quote, never before |

- **[H]** Out is faster than in (about 0.6–0.75×). Nothing exits with the same "pop" it entered with.

### 1.5 Colour roles
- **[S]** Elastic separated credit text from lyric text by colour alone (see 1.1).
- **[S]** The Vox style uses a limited flat palette with one accent highlighter. https://earnedits.com/how-vox-style-edits-are-built/
- **[H]** Define each role as a token:
  - `ink`: primary text.
  - `paper`: text box or plate.
  - `accent`: one colour for emphasis or highlight, or the active caption word.
  - `muted`: secondary lines such as roles and sources.
  - `alert`: stamps only, used rarely.
  - The accent covers ≤10% of the text area on any frame.
- **[H]** The colour meaning never changes within a show. If accent means "the word being spoken" in captions, it can't also mean "a place" in labels.

### 1.6 Sister shows
- **[S]** Pentagram kept "the same elegant typography" across three Netflix docuseries by one director. The *system* (type, motion) is the signature, and the subject imagery varies. https://www.pentagram.com/work/cheer
- **[H]** What sister shows share and what they swap:

| Shared (the "house") | Swapped per show |
|---|---|
| Workhorse family | Display face |
| Grid and safe areas | Accent colour |
| Caption style | Paper/texture |
| Lower-third geometry | Title-card motif |
| Motion timings | Wordmark |
| Lint thresholds | Period-document set |

- **[H]** Rule of thumb: a viewer should identify the network or house from the captions and lower thirds, and the show from the title card and accent.

---

## 2. Captions

### 2.1 Reading speed and chunking
- **[S]** Netflix English:
  - 42 characters per line, at most 2 lines.
  - 20 CPS for adult programmes, 17 for children's.
  - Minimum event duration 5/6 s (833 ms), maximum 7 s.
  - Spaces and punctuation count.
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide
- **[S]** BBC:
  - 160–180 wpm, about 15 CPS (third-party conversion).
  - 37 characters per line for Teletext. Online the limit is a width rule: 68% of a 16:9 frame, 90% of a 9:16 frame.
  - At most 2 lines in 16:9; vertical may use 3.
  - https://broadcastwriter.com/2024/12/12/bbc-subtitle-style-guide-2024/ · https://meetwave.io/blog/subtitle-reading-speed
- **[S]** DCMP Captioning Key:
  - ≤130 wpm for lower-level educational media, ≤140 middle, ≤160 upper.
  - Lines ≤32 characters.
  - Open captions in a medium-weight sans with a border or rim shadow.
  - https://dcmp.org/learn/captioningkey/601 · https://dcmp.org/learn/5-captioning-guidelines-for-the-dcmp
- **[S]** Szarkowska & Gerber-Morón (2018, PLoS ONE), with 74 viewers:
  - 12, 16 and 20 CPS made **no difference to comprehension**.
  - Slow 12 CPS subtitles caused *more re-reading and frustration*.
  - Viewers can keep up with 20 CPS.
  - https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0199331
- **[S]** Above 20 CPS (a 28 CPS condition), viewers skip short words and skim. https://wrap.warwick.ac.uk/id/eprint/188188/1/Szarkowska_final+locked.pdf
- **[H] Social burned-in chunks are shorter than subtitle events.** 2–5 words (≤ ~24 characters) per chunk on one line in 9:16, or ≤ 2 lines × 32 characters in 16:9. Chunks break at phrase boundaries, never between an article or adjective and its noun.
- **[H] Lint:**
  - 9:16: CPS ≤ 17 target, 20 hard cap; ≤ 24 characters per line; ≤ 2 lines.
  - 16:9: ≤ 37–42 characters per line (use 37 for the BBC-like look); ≤ 2 lines.
  - Each chunk is held ≥ 0.83 s (Netflix floor) and ≤ 7 s.

### 2.2 Size
- **[S]** The BBC's TTML validator expects font size ≈ 6.667% of render height for landscape, or 3.75% for vertical.
  - Both work out to **72 px** at 1080p landscape (1080 × 0.0667) and at 1080×1920 vertical (1920 × 0.0375).
  - These are TTML cell/line sizes, so the actual glyph cap height is smaller.
  - https://github.com/bbc/ttml-validator/discussions/10
- **[H]** Third-party creator guides recommend 60–75 px for Shorts captions at 1080×1920. https://blitzcutai.com/blog/best-caption-size-youtube-shorts-2026
- **[H] Lint size floors:**

| Role | 1920×1080 font-size (px) | 1080×1920 font-size (px) |
|---|---|---|
| caption | 48–64 (x-height ≥ 24) | 60–80 (x-height ≥ 30) |
| hook | 96–160 | 110–180 |
| label | 32–44 (caps, tracked +40–80) | 40–56 |
| note | 34–44 | 42–56 |
| lower3 name / role | 48 / 32 | 56 / 40 |
| quote body / source | 56–72 / 30–36 | 64–84 / 36–44 |
| title card | 120–220 | 140–260 |
| **absolute floor any text** | **28 px** | **36 px** |

### 2.3 Position and no-go zones
- **[S]** Netflix and BBC put subtitles bottom-centre and move them up when they would cover on-screen text or key information (Netflix style guide; BBC guidelines as above).
- **[S]** Netflix treats burned-in subtitles in the primary video as a QC error, because they clash with localised subs. Textless versions are required. For any streaming deliverable, keep captions on a separate layer and render a textless master. https://partnerhelp.netflixstudios.com/hc/en-us/articles/216360938-Burned-In-Subtitles
- **[H]** Captions must never cover:
  - a face's mouth or eyes;
  - a label or note currently on screen;
  - the lower third (the caption moves up, or the lower third waits);
  - a document line being quoted;
  - the 9:16 platform UI bands;
  - the bottom-right thumbnail/duration badge zone on 16:9 YouTube end screens.

### 2.4 Contrast treatments
- **[S]** WCAG 1.4.3 requires 4.5:1 for text, or 3:1 for "large" text (≥24 px regular or ≥18.66 px bold in CSS px). 1.4.6 AAA requires 7:1 and 4.5:1. https://webaim.org/articles/contrast/
- **[S]** WCAG 1.2.2 (Level A) requires captions for prerecorded audio. https://www.w3.org/WAI/WCAG21/Understanding/captions-prerecorded.html
- **[S]** DCMP: open captions use a border or rim shadow (above).
- **[H]** Over video, the background changes every frame, so WCAG ratios are measured against the **worst-case local background**. In practice that means one of these treatments:

| Treatment | Use when | Note |
|---|---|---|
| Solid or 75–85% opaque box (plate) | Busy, unknown footage; most accessible | Netflix and BBC broadcast style. Radius 0–4 px; padding 0.25–0.4 em |
| Stroke / outline (2–4 px at 1080, outside) | Social 9:16 | Thin strokes alias. Use ≥ 0.06 em |
| Soft shadow (blur 8–16 px, 60–80% black) | Calm, dark-ish plates | Alone it fails on white skies |
| Paint-out / local darkening (gradient scrim under text) | Drawn-in-code scenes where you control the art | Best for "designed" feel |

- **[H]** In code-drawn shows you own the background, so the cleanest fix is often a *layout* fix: reserve a quiet caption band in the art direction.

### 2.5 Word highlighting
- **[S]** No controlled study shows that karaoke or word-highlight captions improve retention.
  - The one academic paper found evaluates six word-highlighting strategies for Deaf/HoH AR reading: https://arxiv.org/pdf/2501.02233
  - An accessibility critique says word-by-word *reveal* can outrun slow readers and overload working memory: https://www.disabled-world.com/disability/accessibility/karaoke-captions.php
- **[H]** If you highlight, use **"karaoke within a stable chunk"**: the whole chunk is visible and only the active word changes colour or weight. Don't use "build/pop" one word at a time. No per-word scale bounce. Accent colour only.

### 2.6 What retention research says
- **[S]** Verizon Media / Publicis survey (2019, n=5,616 US, ages 18–54):
  - 69% watch with sound off in public.
  - **80% of respondents said** they're more likely to finish a video with captions. This is self-report, not measured completion, and is often misquoted as "80% more likely".
  - https://www.forbes.com/sites/tjmccue/2019/07/31/verizon-media-says-69-percent-of-consumers-watching-video-with-sound-off/
- **[S]** Facebook's internal tests (around 2016): captioned video ads increased view time by 12% on average. https://www.socialmediatoday.com/social-business/facebook-adds-automated-captions-video-ads-offers-tips-improve-video-performance
- **[S]** Discovery Digital Networks: captioned YouTube videos had +7.32% views overall (+13.48% in the first 14 days). This is an older study reported by 3Play. https://www.3playmedia.com/blog/studies-find-captions-improve-engagement/
- **[S]** Google/Kantar (2021, n=11,000 ads): ads following the ABCDs (Attention, Branding, Connection, Direction) showed about 30% lift in short-term sales likelihood. Attention means "get to the heart of the story faster". https://support.google.com/google-ads/answer/14783551
- **[H]** The "hook in the first 2–3 s" norm comes from Meta's 3-second Hook Rate metric (third-party reporting). https://adlibrary.com/posts/meta-ads-creative-best-practices
- **[H] Hook text rule:**
  - On screen and legible by frame 12 (0.5 s).
  - ≤ 7 words.
  - Says the stake or question, not the channel name.
  - Shares the frame with no other text.

---

## 3. Labels, notes, annotations

- **[S]** The Vox and Johnny Harris maps work this way: a decluttered map, an accent-filled region, then callout lines and labels that "appear on cue". https://aescripts.com/learn/post/how-johnny-harris-makes-maps · https://easy-peasy.ai/blog/how-to-make-vox-style-videos-with-ai
- **[S]** Harris's documented structure is "visual evidence, then context". The label annotates evidence that is already on screen. https://aescripts.com/learn/post/how-johnny-harris-makes-maps
- **[H] Leader lines:**
  - 1.5–2 px at 1080, in the same ink as the label.
  - A dot or tick terminates on the subject.
  - One elbow at most, at 0°, 45° or 90° only.
  - The line draws first (6–10 f), then the label wipes in.
  - The line never crosses a face or another label.
- **[H] Labels appear one at a time.**
  - At most **one new label per 1.5 s**.
  - At most **two labels visible** together (for example place + date).
  - At most **three text elements on screen** in total, captions included.
- **[H] Labels never repeat the narration.** If the VO says "Paris, 1914", the label isn't "Paris, 1914". Instead:
  - drop the label, or
  - use it for the fact the VO omits (for example "Gare de l'Est · 2 Aug 1914").
  - Lint: token overlap between label text and the VO line within ±2 s should be ≤ 50%.
- **[H] Minimum read time:**
  - Label: max(1.5 s, 0.3 s × words + 0.5 s).
  - Note: max(2 s, characters / 15 s).
  - Both satisfy the "read twice" broadcast norm (§1.4).
- **[H] Format:**
  - Date label: `2 AUG 1914`.
  - Place: `PARIS · FRANCE`.
  - Name (first appearance only): `NAME` + muted role line.
  - Use the same format everywhere, in tabular figures.

---

## 4. Period documents in code (1900–1950)

### 4.1 What the type actually was
- **[S]** Cheltenham was designed by Goodhue and Kimball in the late 1890s and bought by ATF in 1902. Morris Fuller Benton expanded it:
  - Bold 1903; Bold Condensed 1904; Extra Condensed 1906.
  - The New York Times adopted it for headlines in 1906.
  - Front pages mixed Cheltenham with Latin Extra Condensed, News Gothic, Century Bold Italic and Bookman.
  - https://en.wikipedia.org/wiki/Cheltenham_(typeface) · https://lapl.org/collections-resources/blogs/lapl/bertram-grosvenor-goodhue-part-ii-designing-cheltenham-century-old
- **[S]** ATF condensed grotesques: Alternate Gothic No. 1–3 (1903), News Gothic (1908, plus condensed versions), Bodoni revival (1909–11). https://en.wikipedia.org/wiki/List_of_typefaces_designed_by_Morris_Fuller_Benton
- **[S]** Linotype Legibility Group body faces (Chauncey Griffith):
  - Ionic No. 5 (1925; over 3,000 papers within 18 months), Excelsior (1931), Paragon and Opticon (1935), Corona (1940–41).
  - Low contrast and open counters, built to survive stereotyping on cheap newsprint.
  - Before 1925, body text was thinner, higher-contrast "modern" faces.
  - **So a 1910 paper must not be set in an Ionic/Excelsior look.**
  - https://en.wikipedia.org/wiki/Legibility_Group · https://luc.devroye.org/fonts-33550.html
- **[S]** Column measure was historically about 2 in (12 picas). Banner headlines ran the full width of a page that was conventionally 8 columns. Column rules were vertical hairlines. Headlines could stack many "decks" (Hyde, 1915, notes up to 20). http://nwscholasticpress.pbworks.com/w/file/fetch/49043927/2.1%20Typography.pdf · https://en.wikipedia.org/wiki/Headline
- **[S]** Telegrams:
  - Teleprinter output was capitals only, printed on tape strips pasted onto a yellow form about 8 × 5.5 in.
  - Some offices used "=" between sentences and "+" at the end.
  - "STOP" stood in for punctuation.
  - The Western Union logo is a hand-tooled Goudy variant.
  - Price was 5¢ a word in 1920.
  - http://asmrb.pbworks.com/Pulp+Telegram+Forms · https://acornabbey.com/blog/?p=24871 · https://www.nbcnews.com/id/wbna11147506

### 4.2 Building a believable newspaper in code
**[H] unless noted.**

**Page and columns**
- Broadsheet proportion ≈ 1 : 1.5–1.6 (for example 15 × 22.75 in).
- 7–8 columns of ~12–12.5 pc with ~1 pc gutters.
- Hairline column rules (0.5 pt) and a heavier cut-off rule under the masthead.
- Use an Oxford rule (thick-thin) or a double rule under the nameplate and dateline.

**Masthead and dateline**
- Masthead: blackletter or a wide modern serif, centred. Ears (weather, price) in small caps at left and right.
- Dateline bar: `VOL. LXIII … NO. 20,512 … NEW YORK, MONDAY, AUGUST 3, 1914 … ONE CENT`, separated by rules.

**Headlines**
- Pre-1920: stacked decks in condensed gothic or Cheltenham Bold Condensed, all caps, centred, separated by short dashes.
- Banner across all columns only for big news.

**Body type**
- About 7–8 pt equivalent: on screen, a 1920 frame shows the paper zoomed, so render the body at true scale and *crop*.
- Justified, tight leading, hyphenated, with occasional rivers.
- Pre-1925: higher-contrast modern serif. Post-1925: Ionic/Excelsior-like.

**Ink and paper**
- Ink: never pure black. Use ~#1b1a17 with per-glyph opacity 85–100% and slight ink spread (0.2–0.4 px dilate), plus random under-inking on some letters, line ends and a few broken sorts.
- Halftone photos use a coarse dot (65–85 lpi equivalent).
- Paper: newsprint tone (light warm grey-beige, about L*88–92), *not* orange.
  - Add fine fibre noise, slight show-through of the reverse page (2–5% mirrored), and fold creases.
  - Yellowing is uneven, stronger at the edges.

**Telegram**
- Yellow form, printed header, uppercase mono tape strips with slight misalignment (±1°) and visible strip edges.

**Letter**
- Laid or wove paper, handwriting *or* typewriter (pica 10 cpi, uneven strike density, ribbon fade).
- Letterhead in engraved style.

**Textbook**
- Book paper (whiter than newsprint), 1-column, generous margins, running head, folio, figure captions in italic, Century/Scotch-Roman-style body.

### 4.3 Avoid "parchment" clichés [H]

| Cliché | Instead |
|---|---|
| Burnt edges | Clean trim, slight wear |
| Orange-brown tea stain | Newsprint grey-beige, uneven edge yellowing |
| Fake script fonts on typed documents | Match the document's technology: Linotype, typewriter, teleprinter, hand |
| Torn-paper overlay on everything | Torn edges only when the story says torn |
| Sepia over the whole frame | Grade the frame; keep the doc's own colour |
| Uniform "grunge" texture | Wear follows physics: folds, thumb zones, edges |
| A modern font such as Trajan or Papyrus as "old" | Era-checked faces (§4.1) |

### 4.4 Quoting honestly
- **[S]** Netflix localisation guidance: burned-in on-screen text and quotes must be translated or given forced narratives. Viewers must be able to read and verify the text. https://partnerhelp.netflixstudios.com/hc/en-us/articles/360000119507-Localization-Best-Practices-Features-Series
- **[H] Honesty rules for the lint:**
  1. A **real quote** uses the source's exact words, with ellipses for cuts. The source line gives publication or author, date, and archive or page where possible.
  2. A **reconstructed document** that shows a real article must carry the real headline and text, or be visibly generic (lorem-like filler set *out of focus*), with only the quoted line sharp. Never invent sharp, readable text inside a "real" newspaper.
  3. **Invented or illustrative props** carry a small `ILLUSTRATIVE` or `RECONSTRUCTION` label, or are fictional titles that are clearly not real papers (no real mastheads).
  4. The highlighter or circle may only mark words that are actually on the document.

---

## 5. The "template / AI overlay" trap

**Symptoms [H]:**
- Pill or badge shapes behind every label.
- Drop shadows on everything.
- Glassmorphism blur cards.
- Emoji as icons.
- A different font, colour or radius per element.
- Gradient text.
- Text placed over the busiest part of the frame.
- Every element entering with the same scale-pop with overshoot.
- Many elements animating at once.
- Caption words bouncing.

**Why it reads as cheap:** it has no system. Nothing tells the viewer what *kind* of information each element is, which is the opposite of the professional examples, where style signals role (Elastic colour roles, Pentagram's shared typography, Bass's single idea; §1.1, [S]).

**Professional fixes [H]:**
1. **Role before style.** Every text element declares a role. The role determines font, size, colour, position and motion, and nothing is styled ad hoc.
2. **Containers are the exception.** Plain type on a quiet area is the default. Use a plate only for captions over unknown footage. No pills unless the pill *is* the brand device.
3. **One shadow model.** Usually none. If needed, a single soft scrim. Never stacked shadow + stroke + glow.
4. **No emoji or stock icons.** Icons are drawn in the show's line weight, or omitted.
5. **Place text where the picture is quiet.** In code-drawn scenes, compose the shot with a reserved text zone.
6. **Choreograph, don't spray.** One element moves at a time. Stagger 4–8 frames. Each role has its own verb (wipe, draw, type, cut). Overshoot only on the stamp device.
7. **Restraint budget per frame:** ≤ 3 text elements, ≤ 2 type families, ≤ 1 accent colour, ≤ 1 thing animating its entry.

**Comic devices**
- **Stamps:** rotated −6° to −12°, single colour (`alert`), slam in 3–4 frames with one overshoot and a 1-frame shake, ink texture, ≤ 1 per minute.
- **Inserts:** a circular or rectangular magnified detail with a thin leader to its source.
- **Split screens:** hard 4–8 px gutter in `paper` colour, both halves on the same grid, labels on each half using the label role.

All of these are rationed, so they keep their punch.

---

## 6. Thumbnails

- **[S]** YouTube's A/B test (formerly "Test & Compare"):
  - Picks winners by **watch-time share**, not CTR.
  - Up to 3 variants; tests take days to 2 weeks.
  - Not available for Shorts.
  - https://vidiq.com/blog/post/youtube-launches-new-thumbnail-testing-tool/ · https://www.descript.com/blog/article/how-to-ab-test-on-youtube-for-better-video-performance
  - Implication: a clickbait thumbnail that lowers watch time can lose.
- **[S]** MrBeast's production document starts every video with title and thumbnail. The video must deliver what the thumbnail promises, or AVD drops. https://simonwillison.net/2024/Sep/15/how-to-succeed-in-mrbeast-production/
- **[S]** vidIQ's 2026 study of 500 breakout videos across 30 niches:
  - A face appears in 69% (80% of the top 50).
  - Only ~5% used an exaggerated face.
  - 72% had text, with a **median of 5 words**.
  - 28% had no text; 1–3 words was the next most common bucket.
  - There is **no control group**, so this shows convention, not causation.
  - https://vidiq.com/research/youtube-thumbnail-study/
- **[S, secondary]** 1of10 (Nate Curtiss) analysed 300k+ videos and found faces vs. no faces perform similarly on average. It depends on niche. https://1of10.com/blog/the-psychology-behind-high-ctr-thumbnails/
- **[H]** Claims of "+30% CTR with a face" or "<4 words +30%" have no traceable method. Don't encode them.
- **[S, third-party]** Size and placement:
  - Upload at 1280×720 (16:9), or larger.
  - Display can be as small as ~168×94 (desktop sidebar) and 116–120 px wide on mobile lists.
  - The duration badge covers the bottom-right.
  - https://www.thumbnailcreator.com/specs/youtube-thumbnail-dimensions · https://postfa.st/sizes/youtube/thumbnail
- **[H] Composition rules:**
  - One focal subject, filling ≥ 30–40% of the frame.
  - Face or emotion when the story has a person. For history, a period face or portrait with a clear expression works.
  - A 1–3 word hook (≤ 5 max) that *adds* to the title, not repeats it.
  - Text in the upper or left two-thirds, nothing in the bottom-right 20% × 25%.
  - Luminance contrast between subject and background ≥ 3:1. Text ≥ 4.5:1 against its local background.
  - Must pass a **grayscale check**.
- **[H] 160 px test:** downscale to 160×90. Readable means:
  - the hook text is at least ~9 px cap height at that size, which is ≥ 72 px cap height at 1280;
  - the focal subject is recognisable;
  - there are ≤ 3 distinct shapes.
- **[H] Series consistency:**
  - Shared position of text and wordmark corner, the same hook typeface (the package `hook` role), and the accent colour.
  - Vary the subject.
  - The wordmark is small or absent. Viewers click on subjects, not logos.

---

## 7. Measurable checks for the lint

Thresholds are [H] syntheses of the [S] sources above unless marked.

| # | Check | Threshold (fail if violated) | Basis |
|---|---|---|---|
| L1 | Font size per role | See §2.2 table. Any text < 28 px @1080p or < 36 px @1080×1920 fails | BBC 6.67%/3.75% [S], DCMP [S], WCAG large text 24 px [S] |
| L2 | Caption characters per line | 16:9 ≤ 42 (target 37); 9:16 ≤ 24 | Netflix 42 [S], BBC 37 [S] |
| L3 | Caption lines | ≤ 2 (9:16: ≤ 2, never 3 for burned-in social) | Netflix/BBC [S] |
| L4 | Caption CPS | target ≤ 17, hard ≤ 20 | Netflix 20 [S]; Szarkowska 2018 [S] |
| L5 | Caption duration | 0.83 s ≤ d ≤ 7 s | Netflix [S] |
| L6 | Contrast (text vs. worst-case local background, sampled per frame under the glyph bbox + 4 px) | ≥ 4.5:1 body/caption/label; ≥ 3:1 for text ≥ 48 px bold display; captions target 7:1 | WCAG 1.4.3/1.4.6 [S] |
| L7 | Distinct type styles in the episode | ≤ 8 (family×weight×size×case), ≤ 2 families outside `doc` props | [H] / Pentagram, BBC examples [S] |
| L8 | Safe area 16:9 | All package text inside 5%/5% graphics-safe (x 96–1824, y 54–1026); captions inside central 75% width (x 240–1680) | EBU R95 [S], BBC [S] |
| L9 | Safe area 9:16 | All text inside x 90–990, y 270–1250 (Meta 14/35/6% ∩ TikTok/Shorts maps) | Meta [S-third-party], others [H] |
| L10 | Simultaneous text elements | ≤ 3 on screen (caption counts); ≤ 2 labels | [H] |
| L11 | Label cadence | ≤ 1 new label per 1.5 s; one entering at a time | [H] |
| L12 | Minimum hold / read time | label ≥ max(1.5 s, 0.3 s × words + 0.5 s); note ≥ max(2 s, chars/15); lower3 ≥ 3 s (target 4–6); quote ≥ words/3 + 1 s | read-twice norm [S-industry] |
| L13 | Narration echo | label/note token overlap with VO within ±2 s ≤ 50% | [H] |
| L14 | Hook | text present and legible by frame 12; ≤ 7 words; no other text in frame | Google ABCD Attention [S], Meta hook rate [S-third-party] |
| L15 | Overlap | no text bbox intersects another text bbox, a tracked face bbox, or the caption band while a caption is live | [H] |
| L16 | Motion sameness | ≤ 40% of entrances share the same easing+transform; no per-word scale on captions; overshoot only on `stamp` | [H] |
| L17 | Accent budget | accent-coloured text area ≤ 10% of the text area per frame | [H] |
| L18 | Effects | no backdrop-blur, no gradient text, no emoji glyphs, ≤ 1 shadow model per episode | [H] |
| L19 | Period docs | era check: face/tech must predate the depicted date (e.g. Ionic/Excelsior look not before 1925); quoted text is flagged `real` (with a source line) or `illustrative` (with a label) | Legibility Group dates [S] |
| L20 | Thumbnail | ≤ 5 words (target 1–3); passes the 160×90 downscale test (hook cap height ≥ 9 px at 160 w); nothing in the bottom-right 20%×25%; grayscale subject/background contrast ≥ 3:1 | vidIQ [S], display sizes [S-third-party], rest [H] |
| L21 | Deliverables | textless master and separate caption track for streaming; graphics canvas ≥ UHD for Netflix | Netflix [S] |

---

## Sources (consolidated)

**Specs and standards**
- EBU R95 safe areas: https://tech.ebu.ch/docs/r/r095.pdf
- Netflix Titles & Graphics: https://partnerhelp.netflixstudios.com/hc/en-us/articles/360034536253-Titles-Graphics-Requirements-Best-Practices
- Netflix English Timed Text: https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide
- Netflix Burned-in Subtitles: https://partnerhelp.netflixstudios.com/hc/en-us/articles/216360938-Burned-In-Subtitles
- Netflix Localization: https://partnerhelp.netflixstudios.com/hc/en-us/articles/360000119507-Localization-Best-Practices-Features-Series
- BBC subtitle guidelines (copies and validator): https://broadcastwriter.com/2024/12/12/bbc-subtitle-style-guide-2024/ · https://github.com/bbc/ttml-validator/discussions/10
- DCMP Captioning Key: https://dcmp.org/learn/captioningkey/601 · https://dcmp.org/learn/5-captioning-guidelines-for-the-dcmp
- WCAG contrast: https://webaim.org/articles/contrast/

**Research**
- Szarkowska & Gerber-Morón 2018: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0199331
- Warwick replication: https://wrap.warwick.ac.uk/id/eprint/188188/1/Szarkowska_final+locked.pdf
- Verizon/Publicis 2019 (Forbes): https://www.forbes.com/sites/tjmccue/2019/07/31/verizon-media-says-69-percent-of-consumers-watching-video-with-sound-off/
- Facebook 12%: https://www.socialmediatoday.com/social-business/facebook-adds-automated-captions-video-ads-offers-tips-improve-video-performance
- 3Play roundup: https://www.3playmedia.com/blog/studies-find-captions-improve-engagement/
- Google ABCDs: https://support.google.com/google-ads/answer/14783551
- Word-highlight AR study: https://arxiv.org/pdf/2501.02233
- Karaoke critique: https://www.disabled-world.com/disability/accessibility/karaoke-captions.php

**Title design**
- Saul Bass: https://www.artofthetitle.com/title/anatomy-of-a-murder/ · https://theasc.com/article/modern-approach-to-film-titling/
- Pentagram: https://www.pentagram.com/work/cheer · https://www.pentagram.com/motion-graphics-film · https://www.itsnicethat.com/news/pentagram-third-rail-with-ozy-graphic-design-050118 · https://www.printmag.com/typography/pentagram-partner-matt-willey-and-team-designed-title-sequences-and-custom-typography-for-hbos-landscapers/
- Elastic: https://www.stashmedia.tv/slay-dragon-documentary-main-titles-elastic/ · https://www.artofthetitle.com/feature/top-10-title-sequences-of-2021/

**Creator styles (all unofficial)**
- Vox: https://earnedits.com/how-vox-style-edits-are-built/
- Johnny Harris: https://aescripts.com/learn/post/how-johnny-harris-makes-maps · https://motionarray.com/learn/premiere-pro/edit-documentary-in-premiere-pro/
- Lemmino (DIN, older videos): https://www.dafont.com/forum/read/275869/lemmino-s-top-10-font-used-in-his-videos
- Kurzgesagt (Montserrat guess): https://wordscr.com/what-font-does-kurzgesagt-use/
- MKBHD (DIN Condensed guess): https://www.dafont.com/forum/read/158032/mkbhd-font
- Polyphonic: no reliable typography source found.

**Period type**
- https://en.wikipedia.org/wiki/Cheltenham_(typeface)
- https://en.wikipedia.org/wiki/List_of_typefaces_designed_by_Morris_Fuller_Benton
- https://en.wikipedia.org/wiki/Legibility_Group
- https://luc.devroye.org/fonts-33550.html
- http://nwscholasticpress.pbworks.com/w/file/fetch/49043927/2.1%20Typography.pdf
- https://en.wikipedia.org/wiki/Headline
- http://asmrb.pbworks.com/Pulp+Telegram+Forms
- https://acornabbey.com/blog/?p=24871

**Thumbnails**
- https://vidiq.com/research/youtube-thumbnail-study/
- https://vidiq.com/blog/post/youtube-launches-new-thumbnail-testing-tool/
- https://simonwillison.net/2024/Sep/15/how-to-succeed-in-mrbeast-production/
- https://www.thumbnailcreator.com/specs/youtube-thumbnail-dimensions
- https://1of10.com/blog/the-psychology-behind-high-ctr-thumbnails/

**Safe zones (third-party)**
- https://www.cinerads.com/blog/meta-ads-video-creative-best-practices
- https://postplanify.com/blog/social-media-safe-zones-2026-complete-guide
- https://blitzcutai.com/blog/best-caption-placement-short-form-video
- https://syllaby.io/blog/aspect-ratios-safe-zones-shorts-reels-tiktok/
