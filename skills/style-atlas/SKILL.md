---
name: style-atlas
description: Real-world art, drawing, print, design and lettering styles for inspiration beyond our own taste. A local atlas of 17,000+ styles, periods, movements, techniques and aesthetics (Getty AAT, Wikidata, Agent Field Trip, Neons, Aesthetics Wiki, MK-Styles), a dealer that hands out contrasting picks, a fetcher for real public-domain museum artworks (Art Institute of Chicago, Met, Cleveland), and a free-font picker by mood. Use it whenever a visual job needs fresh direction or real references: a new garment print or drop, poster, ad, video look, illustration, web page, logo or lettering; when the user says inspiration, references, moodboard, "surprise me", "something different", "art style", "drawing style", "illustration technique", "print technique"; or when work keeps landing on the same look or feels generic, AI-made or "big-box". Run it before design-direction, prompt-craft, ng-design-lab or design-taste-frontend settle on a look.
---

# Style Atlas

Our taste skills (design-direction, design-taste-frontend, critique, prompt-craft) tell us how to execute well. This skill supplies **what to execute**: real styles from art history, printmaking, illustration, graphic design and subcultures, plus real example works to look at. The point is to stop falling back on the default look.

Everything lives in this folder:

| File | What it does |
|---|---|
| `data/atlas.jsonl.gz` | 17,395 entries (see SOURCES.md). Each has name, kind, family, era/origin, summary, visual cues, palette, a real example image where available, source and licence |
| `scripts/deal.py` | Deals N contrasting entries. Spread across sources and families on purpose; filter with `--q` (aim), `--not` (avoid), `--kind`, `--era`, `--source`, `--examples-only`, `--seed` |
| `scripts/examples.py` | Real CC0/public-domain artworks for any style or technique, from AIC, the Met and Cleveland. `--download DIR` saves JPEGs so you can look at them |
| `scripts/fonts.py` | Free Google Fonts ranked by genre and mood tags (blackletter, woodtype, distressed, brush, art deco, rugged, vintage…); all OFL/Apache, so fine for apparel |
| `scripts/build_index.py` | Rebuilds the atlas from the raw sources (SOURCES.md says where each comes from) |

Run the scripts with `python3 -I` from this folder. They use the standard library only.

## Workflow

1. **Aim.** Turn the brief into a few search words and an avoid list. Include the look we keep defaulting to. For example, for a hoodie back print: `--q "\b(woodcut|linocut|engrav\w*|poster|lettering|stencil)\b" --not "glossy|3d|chrome|neon"`. Use word boundaries (`\b`): a bare `arch` also matches "architecture".
2. **Deal wide.** `python3 -I scripts/deal.py -n 8 --q ... --not ...`. Run it once with no `--q` as well, to let pure chance in. Change `--seed` for a new hand.
3. **Look at real work before deciding.** For the two or three most promising cards:
   - Search Artnap first (`mcp__artnap__search_artworks`), or run `python3 -I scripts/examples.py "<style or technique>" -n 6 --download <project>/refs/<style-slug>`.
   - Open the images and actually look at them.
   - Prefer the card's own `real example` image when it has one.
   - For Agent Field Trip cards, `https://agentfieldtrip.com/styles/<id>.json` lists its own curated public-domain examples.
   - Results marked "matched on '<word>'" came from a looser fallback search; treat them as near examples.
   - 20th-century styles (for example the Taller de Gráfica Popular) are mostly still in copyright, so the CC0 museums return few of them. Look at them on museum pages as reference only.
   - If the examples don't match the card's description, trust the examples.
4. **Choose and translate.** For each chosen style, write a short card with:
   - **borrow:** mark-making, line weight, texture, palette, composition and lettering, with concrete values taken from the examples;
   - **change:** what changes for our product and audience;
   - **leave out:** what we skip;
   - **sources:** the entry id, source and example URLs.

   Then hand the card to the executing skill: `prompt-craft` or `narrow-gate-stills` for generations, `ng-design-lab` for garment prints, `design-direction` or `design-taste-frontend` for pages, `hyperframes` or `cinematic-camera` for video looks.
5. **Pair with type.** `python3 -I scripts/fonts.py <mood or genre>` finds lettering that belongs to the style. Check the specimen page before committing.
6. **Show options, don't pick silently.** When the owner is choosing a direction, show visibly different options, each with its real reference images. See memory `benchmark-before-design` and `video-review-process`.

## Rules

- **Real references first.** A style chosen from text alone is a guess. Look at real examples (museum CC0 works, the card's Wikidata image, the external sources below) before generating anything.
- **Borrow the visual grammar, never a specific work.** Use technique, mark-making, palette logic and composition. Do not trace or reproduce a particular artwork, logo or living artist's piece.
- **No living artists' names in prompts.** Describe what you see instead. Historic masters may be studied but are still described rather than named in brand prompts. The house rule bans celebrity names.
- **Mind the licences.**
  - Museum examples here are CC0 or public domain. Check `isPublicDomain` and the licence field anyway.
  - Aesthetics Wiki text is CC BY-SA: attribute it if you reuse the wording.
  - Getty AAT is ODC-By: credit "Getty AAT" if you republish the definitions.
  - Agent Field Trip summaries are AI-written by that site. Verify them against real works.
- **Narrow Gate filters still apply:** see memories `no-ring-overlays`, `no-big-box-designs`, `design-audience-modern-colour`, `blackletter-italic-chosen` and `not-everything-screams-christian`. The atlas widens the options; the brand rules still decide.

## Going wider (live sources, no copy kept here)

| Need | Source | How |
|---|---|---|
| ~290k real public-domain artworks (paintings, drawings, prints, posters) with 2,500 px images, palettes, licences | Artnap MCP (connected 2026-12-06, user scope) | `mcp__artnap__search_artworks {q, color, century, limit}`, then `get_artwork` / `get_license_summary`. Best first stop for real examples; `examples.py` is the fallback without MCP |
| 405 historic styles with palettes, plus live search across Europeana, Smithsonian, Wellcome, NASA and more | Agent Field Trip | `https://agentfieldtrip.com/styles/<id>.json`, `https://agentfieldtrip.com/api/v1/search?q=<words>&tipo=imagen`; MCP `POST https://agentfieldtrip.com/mcp`. Read only; don't sign its guestbook |
| 4,116 style and 679 technique terms on 62k CC0 works | Art Institute of Chicago | `POST https://api.artic.edu/api/v1/artworks/search` (what `examples.py` uses) |
| Prints and drawings by technique | Rijksmuseum, Cleveland | `data.rijksmuseum.nl/search/collection?technique=woodcut&imageAvailable=true`; Cleveland `?technique=linocut&cc0=1&has_image=1` |
| More movements and techniques with dates and a real example | Wikidata and Getty SPARQL | Queries in SOURCES.md |
| Engravings, ornaments, initials, book plates 1510–1900 (1M+, CC0) | British Library Book Images on Hugging Face (`biglam/british-library-book-images`) | Stream it; never download it whole (about 621 GB) |
| Early-1900s comics, cartoons and illustrations (CC0) | Newspaper Navigator on Hugging Face (`biglam/newspaper-navigator`) | Stream; IIIF crops |
| Graphic-design movements (Swiss, Sachplakat, Polish school, psychedelia, punk) | designreviewed.com | Reference only; look, don't copy |
| Web design systems from real sites | Refero Styles | Use the `refero-design-direction` skill |
| Film, camera, colour and score looks | Director's Lookbook | `https://lookbook-mcp.riverroadlabs.workers.dev/search?q=<words>` (examples are AI-made: wording only) |
| Mood → named styles, palette matching | Feeling Search MCP, OMORO | Optional MCPs; ask before adding |
| What's trending right now | treg Pinterest search | `scrapecreators.x.v1-pinterest-search`, about $0.002 a call; copyrighted, so reference only |

Gaps: no big open archive exists for tattoo flash or graffiti. Use the Smithsonian American Art Museum flash sheets, Met and Europeana hits, and treg Pinterest for current work.
