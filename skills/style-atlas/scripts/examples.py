"""Pull REAL artworks for a style, movement or technique from open museum APIs (CC0 / public domain only).

python3 -I examples.py "woodcut" [-n 8] [--museums aic cma met] [--download DIR] [--json]

Museums (no key needed):
  aic  Art Institute of Chicago  - style_title / technique_titles / classification, CC0 public-domain works, IIIF images
  cma  Cleveland Museum of Art   - full-text + technique, cc0=1
  met  The Met (v1.1 search)     - full-text, isPublicDomain only
--download saves 843 px JPEGs into DIR so you can open and look at them before deciding anything.
"""
import argparse, json, os, re, sys, time, urllib.parse, urllib.request

UA = 'style-atlas/0.1 (personal creative research)'
ap = argparse.ArgumentParser()
ap.add_argument('query')
ap.add_argument('-n', type=int, default=8)
ap.add_argument('--museums', nargs='*', default=['aic', 'cma', 'met'])
ap.add_argument('--download')
ap.add_argument('--json', action='store_true')
a = ap.parse_args()


def get(url, data=None, timeout=40):
    req = urllib.request.Request(url, data=data, headers={'User-Agent': UA, 'Accept': 'application/json',
                                                          **({'Content-Type': 'application/json'} if data else {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


STOP = set('a an and the of in on for to by with from de del la las los el y e et du des le les der die das und di da do dos'.split())


def keywords(q):
    return ' '.join(w for w in re.findall(r"[\w'-]+", q) if w.lower() not in STOP)


def aic(q, n):
    q = keywords(q)
    body = {'query': {'bool': {'must': [{'term': {'is_public_domain': True}}, {'exists': {'field': 'image_id'}},
                                        {'multi_match': {'query': q, 'minimum_should_match': '2<75%',
                                                         'fields': ['style_title^3', 'style_titles^2', 'technique_titles^3',
                                                                    'classification_titles^2', 'title', 'term_titles',
                                                                    'artist_display', 'place_of_origin']}}]}},
            'fields': ['id', 'title', 'artist_display', 'date_display', 'style_title', 'technique_titles', 'image_id'],
            'limit': n}
    d = get('https://api.artic.edu/api/v1/artworks/search', json.dumps(body).encode())
    out = []
    for r in d.get('data', []):
        out.append(dict(museum='Art Institute of Chicago', title=r.get('title'), artist=(r.get('artist_display') or '').split('\n')[0],
                        date=r.get('date_display'), style=r.get('style_title'), technique=', '.join(r.get('technique_titles') or [])[:80],
                        licence='CC0 (public domain)', image=f"https://www.artic.edu/iiif/2/{r['image_id']}/full/843,/0/default.jpg",
                        page=f"https://www.artic.edu/artworks/{r['id']}"))
    return out


def cma(q, n):
    d = get('https://openaccess-api.clevelandart.org/api/artworks/?' + urllib.parse.urlencode(
        {'q': q, 'cc0': 1, 'has_image': 1, 'limit': n, 'fields': 'id,title,creators,creation_date,technique,images,url'}))
    out = []
    for r in d.get('data', []):
        img = ((r.get('images') or {}).get('web') or {}).get('url')
        cr = (r.get('creators') or [{}])
        out.append(dict(museum='Cleveland Museum of Art', title=r.get('title'), artist=(cr[0] or {}).get('description', '') if cr else '',
                        date=r.get('creation_date'), technique=r.get('technique'), licence='CC0', image=img, page=r.get('url')))
    return out


def met(q, n):
    d = get('https://collectionapi.metmuseum.org/public/collection/v1.1/search?' + urllib.parse.urlencode(
        {'q': q, 'hasImages': 'true', 'offset': 0, 'limit': max(n * 4, 20)}))
    ids = d.get('objectIDs') or [x.get('objectID') for x in (d.get('results') or d.get('data') or []) if isinstance(x, dict)]
    out = []
    for oid in (ids or [])[: n * 4]:
        try:
            o = get(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{oid}')
        except Exception:
            continue
        if not o.get('isPublicDomain') or not o.get('primaryImageSmall'):
            continue
        out.append(dict(museum='The Met', title=o.get('title'), artist=o.get('artistDisplayName'), date=o.get('objectDate'),
                        technique=o.get('medium'), style=o.get('period') or o.get('culture'), licence='CC0 (Open Access)',
                        image=o.get('primaryImageSmall'), page=o.get('objectURL')))
        if len(out) >= n:
            break
        time.sleep(0.05)
    return out


FUN = {'aic': aic, 'cma': cma, 'met': met}
per = max(2, -(-a.n // len(a.museums)))
res, errs = [], []


def run(q):
    out = []
    for m in a.museums:
        try:
            out += FUN[m](q, per)
        except Exception as e:
            errs.append(f'{m}: {e}')
    return out


res = run(a.query)
# Long names (a collective, a period) often match nothing: retry with the last two meaningful words,
# which are usually the medium or technique ("... linocut", "... woodblock print").
kw = keywords(a.query).split()
for fallback in ([' '.join(kw[-2:])] if len(kw) > 2 else []) + ([w for w in kw[::-1] if len(w) > 4][:2] if len(kw) > 1 else []):
    if len(res) >= max(2, a.n // 2):
        break
    extra = run(fallback)
    seen = {r.get('page') for r in res}
    res += [dict(r, matched=fallback) for r in extra if r.get('page') not in seen]
res = res[: a.n] if len(res) > a.n else res

if a.download:
    os.makedirs(a.download, exist_ok=True)
    for i, r in enumerate(res, 1):
        if not r.get('image'):
            continue
        fn = os.path.join(a.download, f"{i:02d}-{re.sub(r'[^a-z0-9]+', '-', (r.get('title') or 'work').lower())[:40]}.jpg")
        try:
            req = urllib.request.Request(r['image'], headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=60) as fh, open(fn, 'wb') as w:
                w.write(fh.read())
            r['file'] = fn
        except Exception as e:
            r['file_error'] = str(e)[:80]

if a.json:
    print(json.dumps({'query': a.query, 'results': res, 'errors': errs}, ensure_ascii=False, indent=1))
    sys.exit()
print(f'{len(res)} real works for "{a.query}"' + (f'  (errors: {"; ".join(errs)})' if errs else '') + '\n')
for i, r in enumerate(res, 1):
    print(f"{i}. {r.get('title')} — {r.get('artist') or 'unknown'}, {r.get('date') or ''}  [{r['museum']}, {r['licence']}]"
          + (f"  (matched on '{r['matched']}')" if r.get('matched') else ''))
    if r.get('style') or r.get('technique'):
        print('   ' + ' · '.join(x for x in [r.get('style'), r.get('technique')] if x))
    print('   image: ' + str(r.get('image')) + (f"\n   saved: {r['file']}" if r.get('file') else ''))
    print('   page:  ' + str(r.get('page')))
