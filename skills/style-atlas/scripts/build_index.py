"""Merge the open style sources into one index: data/atlas.jsonl.gz

Usage: python3 -I build_index.py <src_dir> <out_file>
<src_dir> holds the raw downloads (see SOURCES.md for where each one comes from).
"""
import collections, glob, gzip, json, os, re, sys

SRC, OUT = sys.argv[1], sys.argv[2]
rows = []

def clean(s, n=600):
    s = re.sub(r'\s+', ' ', str(s or '')).strip()
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0] + '…'

def year(v):
    m = re.match(r'-?\d{1,4}', str(v or ''))
    return int(m.group()) if m else None

def add(**r):
    r = {k: v for k, v in r.items() if v not in (None, '', [], {})}
    rows.append(r)

# ---- Neons Style Explorer v2 (MIT) ---------------------------------------------------
tax = json.load(open(f'{SRC}/neons/_taxonomy.json'))
catname = {c['id']: c['name'] for c in tax['categories']}
for f in sorted(glob.glob(f'{SRC}/neons/*.json')):
    if f.endswith('_taxonomy.json'):
        continue
    d = json.load(open(f))
    for s in d['styles']:
        add(id='neons:' + s['id'], name=s['name'], kind='style', family=catname.get(d['category'], d['category']),
            sub=s.get('sub'), summary=clean(s.get('lead')), cues=s.get('parts'), tags=(s.get('tags') or []) + (s.get('traits') or []),
            source='Neons Style Explorer', source_url='https://github.com/Neon-Sparks/ComfyUI-NeonsStyleExplorer', licence='MIT')

# ---- MK-Styles (CC0) ------------------------------------------------------------------
MKFAM = {'artstyle': 'Art styles', 'folk_art': 'Folk art', 'folk_craft': 'Folk craft', 'japan_art': 'Japanese art',
         'old_photoprint': 'Historic photo and print', 'papercraft': 'Papercraft', 'street-art': 'Street art',
         'marc_k3nt3l': 'Print and craft', 'collage': 'Collage', 'misc': 'Misc'}
seen = set()
for f in sorted(glob.glob(f'{SRC}/mk/*.json')):
    key = re.sub(r'^sdxl[-_]styles_', '', os.path.basename(f)[:-5])
    try:
        data = json.load(open(f))
    except Exception:
        continue
    for s in data:
        name = re.sub(r'^(MK|mk)\s+', '', s.get('name', '')).strip()
        if not name or name.lower() in seen or '{prompt}' == s.get('prompt', '').strip():
            continue
        seen.add(name.lower())
        p = clean(s.get('prompt', '').replace('{prompt}', '').strip(' .,'))
        add(id='mk:' + re.sub(r'\W+', '-', name.lower()).strip('-'), name=name, kind='style', family=MKFAM.get(key, key),
            summary=p, avoid=s.get('negative_prompt') or None,
            source='MK-Styles', source_url='https://github.com/K3nt3L/MK-Styles', licence='CC0-1.0')

# ---- Aesthetics Wiki via marso-design (CC BY-SA 4.0) ------------------------------------
BOILER = re.compile(r'^(This page requires improvement|This page is a candidate for deletion|Our community needs more images|'
                    r'This article title is a retrospective|This article is a stub|This page has been)[^.]*\.(\s*[^.]*?(Please|please|help)[^.]*\.)*\s*')
pal = json.load(open(f'{SRC}/marso/palettes.json'))
for a in json.load(open(f'{SRC}/marso/index.json')):
    summ = a.get('summary') or ''
    for _ in range(3):
        summ = BOILER.sub('', summ).strip()
    if summ.startswith(('While you may not find', 'the aesthetic it describes')):
        summ = ''
    colours = [c['hex'] for c in (pal.get(a['slug'], {}).get('colors') or [])][:6]
    add(id='aw:' + a['slug'], name=a['name'], kind='aesthetic', family='Internet aesthetics and subcultures',
        era=a.get('decade_of_origin'), summary=clean(summ), cues=(a.get('key_motifs') or [])[:8], palette=colours,
        related=(a.get('related_aesthetics') or [])[:8],
        source='Aesthetics Wiki (marso-design/aesthetics-wiki)', source_url=a.get('source_url'), licence='CC-BY-SA-4.0')

# ---- Agent Field Trip style atlas (public domain / CC0 per the site) --------------------
AFS = [('grabado', 'Printmaking'), ('impresi', 'Printmaking'), ('cientific', 'Scientific and technical illustration'),
       ('comercial', 'Commercial and vernacular graphics'), ('vernacul', 'Commercial and vernacular graphics'),
       ('digital', 'Retro digital art'), ('oficio', 'Crafts'), ('artesan', 'Crafts'), ('animaci', 'Animation and period film'),
       ('fotograf', 'Historic photography'), ('movimiento', 'Art movements'), ('tipograf', 'Type and lettering'),
       ('arquitect', 'Architecture and interiors'), ('regional', 'Regional styles'), ('editorial', 'Editorial illustration')]
for s in json.load(open(f'{SRC}/afs_estilos.json')):
    cat = s.get('categoria', '').lower()
    fam = next((v for k, v in AFS if k in cat), s.get('categoria'))
    ex = s.get('ejemplos') or s.get('ejemplo_ids') or []
    add(id='afs:' + s['id'], name=s['nombre']['en'], name_es=s['nombre'].get('es'), kind='style', family=fam,
        era=s.get('epoca'), origin=s.get('origen'), rarity=s.get('poco_usado'), palette=s.get('paleta'),
        summary=clean((s.get('resumen') or {}).get('en')), cues=[c for c in (s.get('claves') or []) if c.isascii()][:10],
        source='Agent Field Trip', source_url=f"https://agentfieldtrip.com/styles/{s['id']}.json", licence='public domain / CC0 (per agentfieldtrip.com)')

# ---- Getty AAT (ODC-By 1.0) ----------------------------------------------------------------
def getty(path, kind, fam):
    if not os.path.exists(path):
        print('missing', path, file=sys.stderr); return {}
    by = {}
    for r in json.load(open(path)):
        aat = r['c'].rsplit('/', 1)[-1]
        if aat in by:
            continue
        by[aat] = dict(id='aat:' + aat, name=r['label'], kind=kind, family=fam, sub=r.get('parentLabel'),
                       summary=clean(r.get('note')), aat=aat, source='Getty AAT',
                       source_url='http://vocab.getty.edu/page/aat/' + aat, licence='ODC-By-1.0')
    return by
gstyles = getty(f'{SRC}/auth/getty_styles.json', 'style or period', 'Styles and periods (Getty AAT)')
gtech = getty(f'{SRC}/auth/getty_techniques.json', 'technique', 'Processes and techniques (Getty AAT)')
# keep visual and making techniques; drop lab, conservation-science and industrial processes
NOISE = re.compile(r'physicochemical|analysis and testing|measuring|spectro|cleaning|dating|microscop|radiograph|beamhouse|'
                   r'hide process|destruction|exploring|temperature|condition chang|restorative|protective|fastening|'
                   r'chromatograph|thermal analysis|surface or structural changes|separating|agricult|food|brewing|'
                   r'mining|medical|surgical|military|accounting|managing|business', re.I)
gtech = {k: v for k, v in gtech.items() if not NOISE.search(v.get('sub') or '') and not NOISE.search(v['name'])}

# ---- Wikidata (CC0) -------------------------------------------------------------------------
def qid(u): return u.rsplit('/', 1)[-1] if u else ''
ex = {}
p = f'{SRC}/auth/wd_movement_examples.json'
if os.path.exists(p):
    for r in json.load(open(p)):
        ex[qid(r['movement'])] = (int(r['works']), r.get('exampleImage'), r.get('exampleWork'))
wd = {}
for name, kind, fam in (('movements', 'movement', 'Art movements (Wikidata)'), ('styles', 'style', 'Art styles (Wikidata)')):
    p = f'{SRC}/auth/wd_{name}.json'
    if not os.path.exists(p):
        print('missing', p, file=sys.stderr); continue
    for r in json.load(open(p)):
        q = qid(r['item'])
        if q in wd or re.fullmatch(r'Q\d+', r.get('itemLabel', '')):
            continue
        works, img, work = ex.get(q, (0, None, None))
        s, e = year(r.get('inception')), year(r.get('ended'))
        wd[q] = dict(id='wd:' + q, name=r['itemLabel'], kind=kind, family=fam, summary=clean(r.get('itemDescription')),
                     era=(f'{s}–{e}' if s and e else (f'from {s}' if s else None)), start=s, end=e, origin=r.get('country'),
                     aat=r.get('aatId'), wikidata=q, example_image=img or r.get('image'), example_work=work, works=works or None,
                     source='Wikidata', source_url='https://www.wikidata.org/wiki/' + q, licence='CC0-1.0 (data); images per Commons file')
p = f'{SRC}/auth/wd_techniques.json'
if os.path.exists(p):
    for r in json.load(open(p)):
        q = qid(r['tech'])
        if q in wd or re.fullmatch(r'Q\d+', r.get('techLabel', '')):
            continue
        wd[q] = dict(id='wd:' + q, name=r['techLabel'], kind='technique', family='Techniques on real works (Wikidata)',
                     summary=clean(r.get('techDescription')), aat=r.get('aatId'), wikidata=q, works=int(r['works']),
                     example_image=r.get('exampleImage'), example_work=r.get('exampleWork'),
                     source='Wikidata', source_url='https://www.wikidata.org/wiki/' + q, licence='CC0-1.0 (data); images per Commons file')

# merge Wikidata into Getty where they share an AAT id: Getty keeps the definition, Wikidata adds dates + example
for q, w in list(wd.items()):
    g = gstyles.get(w.get('aat')) or gtech.get(w.get('aat'))
    if g:
        for k in ('era', 'start', 'end', 'origin', 'wikidata', 'example_image', 'example_work', 'works'):
            if w.get(k) and not g.get(k):
                g[k] = w[k]
        g['also'] = w['source_url']
        del wd[q]
for r in list(gstyles.values()) + list(gtech.values()) + list(wd.values()):
    add(**r)

# ---- write ----------------------------------------------------------------------------------
ids = collections.Counter(r['id'] for r in rows)
dupes = [k for k, v in ids.items() if v > 1]
uniq = {}
for r in rows:
    uniq.setdefault(r['id'], r)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
with gzip.open(OUT, 'wt', encoding='utf-8') as fh:
    for r in uniq.values():
        fh.write(json.dumps(r, ensure_ascii=False) + '\n')
c = collections.Counter(r['source'] for r in uniq.values())
k = collections.Counter(r['kind'] for r in uniq.values())
print(len(uniq), 'entries;', 'dupe ids dropped:', len(dupes))
for s, n in c.most_common():
    print(f'  {n:6d}  {s}')
print('kinds:', dict(k))
