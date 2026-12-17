import os, json, re, sys
root = r'C:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards_backend\docStore\docList\20261212'
r = json.load(open('tools/spec_catalogue.json', encoding='utf8'))
want = {x['spec'] for x in r if x['batch'] == 3} | {'22.870', '38.914', '28.894', '28.893', '33.210', '23.527', '29.541', '29.542', '23.947', '23.700-43'}
paths = {}
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f.endswith('_features.md'):
            s = f.split('_')[0]
            if s in want:
                paths.setdefault(s, []).append(os.path.join(dp, f))
os.makedirs('.agents/tasks/facts3', exist_ok=True)
with open('.agents/tasks/paths3.txt', 'w') as o:
    for s in sorted(paths):
        for p in paths[s]:
            o.write('%s|%s|%d\n' % (s, p, os.path.getsize(p)))
missing = want - set(paths)
print('missing', missing)
