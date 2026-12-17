import re, sys, glob, os
ROOT = r"c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards"
SRC = r"C:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards_backend\docStore\docList\20261212"
sys.path.insert(0, ROOT + r"\tools")
from manifest import batch2
N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
norm = lambda s: re.findall(r"[a-z0-9']+", s.lower())
files = glob.glob(SRC + "\\*\\*_features.md")
bynum = {}
for f in files:
    b = os.path.basename(f)
    num = b.split("_")[0]
    bynum.setdefault(num, []).append(f)
flagged = 0
for p in batch2.PAGES:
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
    hits = []
    for i in range(len(w) - N + 1):
        if tuple(w[i:i + N]) in grams:
            hits.append(" ".join(w[i:i + N]))
    if hits:
        flagged += 1
        print(p["slug"], len(hits), "|", hits[:3])
print("pages with runs >=", N, ":", flagged)
