# Sources, licences and how to rebuild

Built 2026-12-06. The research checked about 80 candidate sources, each for its real count, licence and AI-crawler policy. The atlas keeps only sources that may be copied.

| Source | Entries | Licence | Raw data |
|---|---:|---|---|
| Getty Art & Architecture Thesaurus: Styles and Periods (aat:300015646) | 6,086 | ODC-By 1.0. Attribution: "Getty Art & Architecture Thesaurus" | SPARQL `https://vocab.getty.edu/sparql.json` |
| Getty AAT: Processes and Techniques (aat:300053001), lab/industrial branches removed | 1,777 | ODC-By 1.0 | same |
| Neons Style Explorer v2 | 5,870 | MIT (licenses/neons-style-explorer-MIT.txt) | `raw.githubusercontent.com/Neon-Sparks/ComfyUI-NeonsStyleExplorer/main/styles_v2/<category>.json` |
| Wikidata: art movements (Q968159 tree), art styles (Q1792644), techniques used on paintings/prints/drawings | 1,950 after merging with Getty by AAT id | CC0. Example images follow their own Commons licence | `query.wikidata.org/sparql` |
| Aesthetics Wiki via marso-design/aesthetics-wiki | 1,201 | Text CC BY-SA 4.0 (licenses/aesthetics-wiki-CC-BY-SA.md); code MIT | `raw.githubusercontent.com/marso-design/aesthetics-wiki/main/data/index.json`, `palettes.json` |
| Agent Field Trip style atlas | 405 | The site says everything is public domain or CC0 and may be kept and reused. Credit appreciated | `https://agentfieldtrip.com/data/estilos.json` |
| MK-Styles (folk, print, craft and Japanese art files) | 106 | CC0 (licenses/mk-styles-CC0.txt) | `raw.githubusercontent.com/K3nt3L/MK-Styles/main/Categories/*.json` |
| Google Fonts tags (data/font_tags.csv.gz) | 1,950 families × 74 tags | From the google/fonts repo. The fonts are OFL or Apache | `raw.githubusercontent.com/google/fonts/main/tags/all/families.csv` |

**Looked at but not copied:**

| Source | Why not copied |
|---|---|
| WikiArt | Not open |
| clio-style-preview | Unlicensed text that names living artists |
| jtreminio/artist-styles | No licence |
| MidJourney Styles & Keywords | No licence; AI renders |
| Midlibrary | Licence by email only |
| Refero | Robots blocks AI crawlers; paid MCP |
| Fooocus styles | GPL |
| ComfyUI_PromptStylers, comfyui-styles-all, SDXL-A1111-Styles | Mostly artist names or filler |
| Are.na | Blocks AI crawlers |
| Letterform Archive | Offline; all rights reserved |
| Fonts In Use | Its terms ban bots |
| Sakugabooru | Copyrighted; marked reference only |

## Rebuild

```bash
python3 -I scripts/build_index.py /Volumes/OWCEnvoyUltra/GitHub/style-atlas-src data/atlas.jsonl.gz
```

`scripts/fetch_authorities.py <src>/auth wd` refetches the Wikidata lists. Getty is fetched with the two fast queries below and joined into `auth/getty_styles.json` and `auth/getty_techniques.json`. Neons, MK-Styles, Aesthetics Wiki and Agent Field Trip are plain downloads from the URLs in the table. Our own raw copy is at `/Volumes/OWCEnvoyUltra/GitHub/style-atlas-src`.

## Getty queries

These are the fast form: labels and definitions are fetched in separate queries, then joined.

```sparql
PREFIX gvp: <http://vocab.getty.edu/ontology#>
PREFIX aat: <http://vocab.getty.edu/aat/>
PREFIX xl: <http://www.w3.org/2008/05/skos-xl#>
SELECT ?c ?label ?parentLabel WHERE { ?c gvp:broaderExtended aat:300015646 ; a gvp:Concept ;
  gvp:prefLabelGVP/xl:literalForm ?label .
  OPTIONAL { ?c gvp:broaderPreferred/gvp:prefLabelGVP/xl:literalForm ?parentLabel } } LIMIT 10000
```

```sparql
PREFIX gvp: <http://vocab.getty.edu/ontology#>
PREFIX aat: <http://vocab.getty.edu/aat/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX dct: <http://purl.org/dc/terms/>
SELECT ?c ?note WHERE { ?c gvp:broaderExtended aat:300015646 ; a gvp:Concept ;
  skos:scopeNote [ dct:language aat:300388277 ; rdf:value ?note ] } LIMIT 10000
```

For techniques, use `aat:300053001` instead. Useful sub-roots:

| AAT id | Hierarchy |
|---|---|
| aat:300053167 | drawing techniques |
| aat:300199635 | printing processes |

## API notes (checked 2026-12-06)

- **Met:** use `/public/collection/v1.1/search` (v1 search was retired 2026-10-01). Only works with `isPublicDomain: true` are CC0.
- **Rijksmuseum:** the old `/api/en/collection` is gone (410). Use `data.rijksmuseum.nl`, which needs no key.
- **Art Institute of Chicago:** a plain `q=` only re-ranks results. Use the POST search with `term`/`match` filters, which is what `examples.py` does.
