import sys, re
cap = int(sys.argv[1])
specs = sys.argv[2:]
paths = {}
for l in open('.agents/tasks/paths3.txt'):
    s, p, n = l.strip().split('|')
    paths.setdefault(s, []).append(p)
for s in specs:
    for p in paths[s]:
        t = open(p, encoding='utf8').read()
        print('=' * 8, s, len(t))
        head = t[:cap]
        print(head)
        if len(t) > cap:
            hs = [l for l in t[cap:].split('\n') if l.startswith('#')]
            print('--- more headings:')
            print('\n'.join(hs[:40]))
