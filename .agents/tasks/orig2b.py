import re, sys, glob, os
ROOT = r"c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards"
SRC = r"C:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards_backend\docStore\docList\20261212"
sys.path.insert(0, ROOT + r"\tools")
from manifest import batch2
N = 8
slug = sys.argv[1]
norm = lambda s: re.findall(r"[a-z0-9']+", s.lower())
bynum = {}
for f in glob.glob(SRC + "\\*\\*_features.md"):
    bynum.setdefault(os.path.basename(f).split("_")[0], []).append(f)
p = [x for x in batch2.PAGES if x["slug"] == slug][0]
specs = set(p["sources"]) | set(p.get("also", [])) | {"22.870", "38.914"}
grams = set()
for s in specs:
    for f in bynum.get(s, []):
        w = norm(open(f, encoding="utf8", errors="replace").read())
        for i in range(len(w) - N + 1):
            grams.add(tuple(w[i:i + N]))
t = open(ROOT + "\\" + p["md"].replace("/", "\\"), encoding="utf8").read()
t = re.sub(r"\]\([^)]*\)", "]", t)
w = norm(t)
idx = [i for i in range(len(w) - N + 1) if tuple(w[i:i + N]) in grams]
# merge consecutive indices into spans
spans = []
for i in idx:
    if spans and i <= spans[-1][1]:
        spans[-1][1] = i + N
    else:
        spans.append([i, i + N])
for a, b in spans:
    print(" ".join(w[a:b]))
