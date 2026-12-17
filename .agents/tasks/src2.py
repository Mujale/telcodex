"""python src2.py <chars> <spec> [<spec> ...] [@off] : first <chars> chars of each spec (all part files joined) -> out.txt"""
import sys, glob, os
ROOT = r"C:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards_backend\docStore\docList\20261212"
n = int(sys.argv[1])
res = []
for spec in sys.argv[2:]:
    files = sorted(f for f in glob.glob(ROOT + "\\*\\*_features.md") if os.path.basename(f).startswith(spec + "_"))
    txt = ""
    for f in files:
        t = open(f, encoding="utf8", errors="replace").read()
        txt += "\n[" + os.path.basename(f) + " " + str(len(t)) + "]\n" + t
    res.append("######## " + spec + "\n" + txt[:n])
open(r"c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards\.agents\tasks\out.txt", "w", encoding="utf8").write("\n".join(res))
