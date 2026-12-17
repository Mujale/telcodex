"""Working helper: python .agents/tasks/src.py <spec> [maxchars] [offset]  -> prints source summary text."""
import sys, glob, os
ROOT = r"C:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards_backend\docStore\docList\20261212"
spec = sys.argv[1]
mx = int(sys.argv[2]) if len(sys.argv) > 2 else 6000
off = int(sys.argv[3]) if len(sys.argv) > 3 else 0
files = [f for f in glob.glob(ROOT + "\\*\\*_features.md") if os.path.basename(f).startswith(spec + "_")]
files.sort()
for f in files:
    print("=== FILE", f, os.path.getsize(f))
if "--list" in sys.argv:
    sys.exit()
out = ""
for f in files:
    out += "\n=== " + os.path.basename(f) + "\n" + open(f, encoding="utf8", errors="replace").read()
print(out[off:off + mx])
