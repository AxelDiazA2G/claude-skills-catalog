"""Pick free Google Fonts by genre or mood (Google Fonts tag scores, 0-100). All fonts are OFL/Apache: fine for apparel.

python3 -I fonts.py blackletter            # tag substring, e.g. woodtype, distressed, brush, art deco, vintage, rugged
python3 -I fonts.py "rugged" "vintage" -n 12   # several tags: fonts must carry all, ranked by the summed score
python3 -I fonts.py --tags                 # list every tag
"""
import argparse, collections, csv, gzip, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('tags', nargs='*')
ap.add_argument('-n', type=int, default=10)
ap.add_argument('--tags', dest='list_tags', action='store_true')
a = ap.parse_args()

score = collections.defaultdict(dict)
with gzip.open(os.path.join(HERE, '..', 'data', 'font_tags.csv.gz'), 'rt', encoding='utf-8') as fh:
    for fam, _axes, tag, val in csv.reader(fh):
        if tag.startswith('/'):
            try:
                score[fam][tag] = max(score[fam].get(tag, 0), float(val))
            except ValueError:
                pass
alltags = sorted({t for d in score.values() for t in d})
if a.list_tags or not a.tags:
    print('\n'.join(alltags))
    sys.exit()
want = []
for t in a.tags:
    hits = [x for x in alltags if t.lower() in x.lower()]
    if not hits:
        sys.exit(f'no tag matches "{t}". Try --tags.')
    want.append(hits)
ranked = []
for fam, d in score.items():
    parts = [max((d.get(h, 0) for h in hits), default=0) for hits in want]
    if all(p > 0 for p in parts):
        ranked.append((sum(parts), fam, parts))
ranked.sort(reverse=True)
print(f"{len(ranked)} families match {[w[0] if len(w) == 1 else '|'.join(w) for w in want]}\n")
for s, fam, parts in ranked[: a.n]:
    print(f"{fam:32s} score {s:5.0f}   https://fonts.google.com/specimen/{fam.replace(' ', '+')}")
