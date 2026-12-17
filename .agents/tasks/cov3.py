import os, sys, re, json
sys.path.insert(0, 'tools')
from manifest import load_pages
root = r'C:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards_backend\docStore\docList\20261212'
corpus = set()
n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f.endswith('_features.md'):
            corpus.add(f.split('_')[0]); n += 1
pages = load_pages()
mapped = {}
for p in pages:
    for s in p.get('sources', []) + p.get('also', []):
        mapped.setdefault(s, []).append(p['slug'])
un = sorted(corpus - set(mapped))
print('corpus files', n, 'distinct specs', len(corpus), 'mapped', len(corpus & set(mapped)), 'unmapped', un)
extra = sorted(set(mapped) - corpus)
print('mapped but not in corpus', extra)
# batch-3 primary coverage: each batch-3 catalogue spec is a source/also of its planned page?
cat = json.load(open('tools/spec_catalogue.json', encoding='utf8'))
bad = []
for r in cat:
    if r['batch'] == 3:
        sl = [p for p in pages if p['slug'] == r['page']]
        if not sl or r['spec'] not in sl[0].get('sources', []) + sl[0].get('also', []):
            bad.append((r['spec'], r['page']))
print('batch3 specs not on planned page:', bad)
# desc length / seo
for p in pages:
    if p.get('group') in ('ntn', 'sensing', 'iot', 'voice', 'verticals', 'media'):
        d = len(p['desc']); s = len(p['seo_title'])
        if not (140 <= d <= 160) or not (25 <= s <= 58) or not (3 <= len(p['terms']) <= 12) or not (3 <= len(p['related']) <= 6):
            print('FIELD', p['slug'], 'desc', d, 'seo', s, 'terms', len(p['terms']), 'related', len(p['related']))
