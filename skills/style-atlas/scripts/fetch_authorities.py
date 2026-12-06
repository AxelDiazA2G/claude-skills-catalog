"""Fetch Getty AAT styles/periods + techniques and Wikidata movements/styles/techniques into JSON.

Run with: python3 -I fetch_authorities.py <outdir>
"""
import json, sys, time, urllib.parse, urllib.request

OUT = sys.argv[1]
UA = 'style-atlas-builder/0.1 (personal research; contact via GitHub AxelDiazA2G)'


def get(url, data=None, accept='application/sparql-results+json', tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers={'User-Agent': UA, 'Accept': accept})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)
        except Exception as e:
            print('retry', i, e, file=sys.stderr)
            time.sleep(5 * (i + 1))
    raise RuntimeError('failed ' + url[:120])


GETTY = """PREFIX gvp: <http://vocab.getty.edu/ontology#>
PREFIX aat: <http://vocab.getty.edu/aat/>
PREFIX xl:  <http://www.w3.org/2008/05/skos-xl#>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX dct: <http://purl.org/dc/terms/>
SELECT ?c ?label ?parentLabel ?note WHERE {
  ?c gvp:broaderExtended aat:%s ; a gvp:Concept ;
     gvp:prefLabelGVP/xl:literalForm ?label ;
     gvp:broaderPreferred/gvp:prefLabelGVP/xl:literalForm ?parentLabel .
  OPTIONAL { ?c skos:scopeNote [ dct:language aat:300388277 ; rdf:value ?note ] }
} ORDER BY ?c LIMIT %d OFFSET %d"""


def getty(root, name):
    rows, off, page = [], 0, 2000
    while True:
        q = GETTY % (root, page, off)
        d = get('https://vocab.getty.edu/sparql.json?' + urllib.parse.urlencode({'query': q}))
        b = d['results']['bindings']
        rows += [{k: v['value'] for k, v in r.items()} for r in b]
        print(name, off, len(b), file=sys.stderr)
        if len(b) < page:
            break
        off += page
        time.sleep(1)
    json.dump(rows, open(f'{OUT}/getty_{name}.json', 'w'), ensure_ascii=False)
    print(name, len(rows))


def wikidata(q, name):
    d = get('https://query.wikidata.org/sparql', data=urllib.parse.urlencode({'query': q}).encode())
    rows = [{k: v['value'] for k, v in r.items()} for r in d['results']['bindings']]
    json.dump(rows, open(f'{OUT}/wd_{name}.json', 'w'), ensure_ascii=False)
    print(name, len(rows))


WD_CLASS = """SELECT ?item ?itemLabel ?itemDescription (SAMPLE(?start) AS ?inception) (SAMPLE(?end) AS ?ended)
  (SAMPLE(?aat) AS ?aatId) (SAMPLE(?cLabel) AS ?country) (SAMPLE(?img) AS ?image) WHERE {
  ?item wdt:P31%s wd:%s .
  OPTIONAL { ?item wdt:P571|wdt:P580 ?start }
  OPTIONAL { ?item wdt:P576|wdt:P582 ?end }
  OPTIONAL { ?item wdt:P1014 ?aat }
  OPTIONAL { ?item wdt:P495|wdt:P17 ?c . ?c rdfs:label ?cLabel . FILTER(LANG(?cLabel)="en") }
  OPTIONAL { ?item wdt:P18 ?img }
  ?item rdfs:label ?itemLabel . FILTER(LANG(?itemLabel)="en")
  OPTIONAL { ?item schema:description ?itemDescription . FILTER(LANG(?itemDescription)="en") }
} GROUP BY ?item ?itemLabel ?itemDescription"""

WD_EXAMPLES = """SELECT ?movement (COUNT(DISTINCT ?work) AS ?works) (SAMPLE(?work) AS ?exampleWork)
  (SAMPLE(?img) AS ?exampleImage) WHERE {
  ?work wdt:P135 ?movement ; wdt:P18 ?img .
} GROUP BY ?movement"""

WD_TECH = """SELECT ?tech ?techLabel ?techDescription ?aatId ?works ?exampleWork ?exampleImage WHERE {
  { SELECT ?tech (COUNT(DISTINCT ?work) AS ?works) (SAMPLE(?work) AS ?exampleWork) (SAMPLE(?img) AS ?exampleImage) WHERE {
      VALUES ?type { wd:Q3305213 wd:Q11060274 wd:Q93184 }
      ?work wdt:P31 ?type ; wdt:P2079 ?tech ; wdt:P18 ?img .
    } GROUP BY ?tech }
  OPTIONAL { ?tech wdt:P1014 ?aatId }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
} ORDER BY DESC(?works) LIMIT 600"""

if __name__ == '__main__':
    what = sys.argv[2:] or ['getty', 'wd']
    if 'getty' in what:
        getty('300015646', 'styles')
        getty('300053001', 'techniques')
    if 'wd' in what:
        wikidata(WD_CLASS % ('/wdt:P279*', 'Q968159'), 'movements')
        wikidata(WD_CLASS % ('', 'Q1792644'), 'styles')
        wikidata(WD_EXAMPLES, 'movement_examples')
        wikidata(WD_TECH, 'techniques')
