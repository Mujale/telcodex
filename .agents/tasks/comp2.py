import re, sys
ROOT = r"c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards"
sys.path.insert(0, ROOT + r"\tools")
from manifest import batch2
rx = re.compile(r"\b(Ericsson|Nokia|Huawei|Qualcomm|Samsung|ZTE|Vodafone|Orange|AT&T|Verizon|Apple|Google|Intel|Cisco|ONAP|Kubernetes|GSMA|Telcodex|zero-touch|sub-THz|FR3|pdf|PDF|downloadable)\b")
rx2 = re.compile(r"(?<![\w.])Telcodex")
n = 0
for p in batch2.PAGES:
    t = open(ROOT + "\\" + p["md"].replace("/", "\\"), encoding="utf8").read()
    for m in rx.finditer(t):
        n += 1
        print(p["slug"], m.group(0))
    if "TODO" in t or "Source:" in t or "Copyright" in t:
        print(p["slug"], "boilerplate?")
print("hits", n)
