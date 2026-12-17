import re, glob, sys, os
# usage: grep3.py <specprefix> <regex> [max]
root = r'C:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards_backend\docStore\docList\20261212'
pre, rx = sys.argv[1], sys.argv[2]
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 25
n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f.startswith(pre) and f.endswith('_features.md'):
            for l in open(os.path.join(dp, f), encoding='utf8'):
                if re.search(rx, l) and n < mx:
                    print(f[:14], '|', l.strip()[:240])
                    n += 1
