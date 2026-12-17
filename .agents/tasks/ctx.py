"""python ctx.py out spec regex [width] [maxhits]  -> contexts around regex hits in the spec's first file."""
import sys, glob, os, re
ROOT = r"C:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards_backend\docStore\docList\20261212"
out, spec, rx = sys.argv[1], sys.argv[2], sys.argv[3]
w = int(sys.argv[4]) if len(sys.argv) > 4 else 400
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 6
files = sorted(f for f in glob.glob(ROOT + "\\*\\*_features.md") if os.path.basename(f).startswith(spec + "_"))
t = open(files[0], encoding="utf8", errors="replace").read()
res, last = [], -10**9
for m in re.finditer(rx, t):
    if m.start() - last < w:
        continue
    last = m.start()
    res.append("--- @%d: %s" % (m.start(), t[max(0, m.start() - 80):m.start() + w].replace("\n", " ")))
    if len(res) >= mx:
        break
open(out, "w", encoding="utf8").write("\n".join(res))
