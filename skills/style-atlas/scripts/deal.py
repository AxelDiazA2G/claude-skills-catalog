"""Deal N real, contrasting styles from the atlas.

python3 -I deal.py [-n 5] [--kind style technique movement aesthetic "style or period"]
                   [--q "woodcut|poster"] [--not "glossy|3d|neon"] [--family print] [--era 1850-1950]
                   [--source getty wikidata ...] [--examples-only] [--seed 7] [--json] [--atlas PATH]

Picks are spread on purpose: no two from the same family, and none that share most cue words with
an earlier pick. Use --q to aim, --not to steer away from the look you always fall back on.
"""
import argparse, gzip, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('-n', type=int, default=5)
ap.add_argument('--kind', nargs='*')
ap.add_argument('--q', help='regex that must match name/summary/cues/family')
ap.add_argument('--not', dest='neg', help='regex that must NOT match')
ap.add_argument('--family', help='regex on family/sub')
ap.add_argument('--era', help='YYYY-YYYY: keep entries whose start year (or era text) falls inside')
ap.add_argument('--source', nargs='*', help='substring of source names, e.g. getty wikidata neons mk aesthetics "field trip"')
ap.add_argument('--examples-only', action='store_true', help='only entries that carry a real example image')
ap.add_argument('--seed', type=int)
ap.add_argument('--json', action='store_true')
ap.add_argument('--atlas', default=os.path.join(HERE, '..', 'data', 'atlas.jsonl.gz'))
a = ap.parse_args()

rows = [json.loads(l) for l in gzip.open(a.atlas, 'rt', encoding='utf-8')]


def text(r):
    return ' '.join([r.get('name', ''), r.get('family', ''), r.get('sub', ''), r.get('summary', ''),
                     ' '.join(r.get('cues') or []), ' '.join(r.get('tags') or [])])


def era_ok(r, lo, hi):
    y = r.get('start')
    if y is None:
        m = re.search(r'(1[0-9]{3}|20[0-9]{2})', str(r.get('era', '')))
        y = int(m.group()) if m else None
        if y is None:
            m = re.search(r'(\d{4})s', str(r.get('era', '')))
            y = int(m.group(1)) if m else None
    return y is not None and lo <= y <= hi


pool = rows
if a.kind:
    pool = [r for r in pool if r.get('kind') in a.kind]
if a.source:
    pool = [r for r in pool if any(s.lower() in r.get('source', '').lower() for s in a.source)]
if a.family:
    pool = [r for r in pool if re.search(a.family, r.get('family', '') + ' ' + r.get('sub', ''), re.I)]
if a.q:
    pool = [r for r in pool if re.search(a.q, text(r), re.I)]
if a.neg:
    pool = [r for r in pool if not re.search(a.neg, text(r), re.I)]
if a.era:
    lo, hi = (int(x) for x in a.era.split('-'))
    pool = [r for r in pool if era_ok(r, lo, hi)]
if a.examples_only:
    pool = [r for r in pool if r.get('example_image')]
pool = [r for r in pool if r.get('summary') or r.get('cues')]   # nothing to work from = skip
if not pool:
    sys.exit('No styles match those filters. Loosen --q / --kind / --era.')

rnd = random.Random(a.seed)
# round-robin across sources so one big source (e.g. 5,870 Neons entries) cannot crowd out art history
by_src = {}
for r in pool:
    by_src.setdefault(r.get('source'), []).append(r)
for v in by_src.values():
    rnd.shuffle(v)
order = list(by_src)
rnd.shuffle(order)
mixed, i = [], 0
while any(by_src.values()):
    s = order[i % len(order)]
    if by_src[s]:
        mixed.append(by_src[s].pop())
    i += 1
pool = mixed
STOP = set('the a an and of with in on for to by as or from its into very style art'.split())


def words(r):
    return {w for w in re.findall(r'[a-z]{4,}', text(r).lower()) if w not in STOP}


picked, fams = [], set()
for r in pool:
    fam = (r.get('family'), r.get('sub'))
    if fam in fams and len(pool) > a.n * 3:
        continue
    w = words(r)
    if any(len(w & p_w) / max(1, min(len(w), len(p_w))) > 0.35 for _, p_w in picked):
        continue
    picked.append((r, w))
    fams.add(fam)
    if len(picked) == a.n:
        break

out = [r for r, _ in picked]
if a.json:
    print(json.dumps(out, ensure_ascii=False, indent=1))
    sys.exit()
print(f'{len(out)} of {len(pool)} matching entries (atlas: {len(rows)})\n')
for i, r in enumerate(out, 1):
    head = f"{i}. {r['name']}"
    meta = ' · '.join(x for x in [r.get('kind'), r.get('family'), r.get('sub'), r.get('era'), r.get('origin')] if x)
    print(head)
    print('   ' + meta)
    if r.get('summary'):
        print('   ' + r['summary'][:420])
    if r.get('cues'):
        print('   cues: ' + '; '.join(r['cues'][:8]))
    if r.get('palette'):
        print('   palette: ' + ' '.join(r['palette'][:6]))
    if r.get('avoid'):
        print('   avoid: ' + r['avoid'][:160])
    if r.get('example_image'):
        print('   real example: ' + r['example_image'] + (f"  ({r.get('works')} works tagged)" if r.get('works') else ''))
    print(f"   source: {r.get('source')} ({r.get('licence')}) {r.get('source_url', '')}")
    print()
print('Next: python3 -I scripts/examples.py "<name>" to pull real artworks for one of these.')
