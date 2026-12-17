"""python src3.py out.txt budget spec [spec ...]  -> per-spec head of the summary (budget chars each)."""
import sys, glob, os
ROOT = r"C:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards_backend\docStore\docList\20261212"
out, budget, specs = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
res = []
for spec in specs:
    files = sorted(f for f in glob.glob(ROOT + "\\*\\*_features.md") if os.path.basename(f).startswith(spec + "_"))
    if not files:
        res.append(f"##### {spec}: NO FILE\n")
        continue
    tot = sum(os.path.getsize(f) for f in files)
    res.append(f"##### {spec} ({len(files)} files, {tot} bytes)\n")
    t = open(files[0], encoding="utf8", errors="replace").read()
    res.append(t[:budget] + "\n")
open(out, "w", encoding="utf8").write("\n".join(res))
