import sys
sys.path.insert(0, r"c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards\tools")
import svgkit
from svgkit import wrap, CHAR_W
orig = svgkit.Canvas.box
bad = []
cur = [""]
def box(self, x, y, w, h, label, sub=None, kind="node"):
    maxc = max(6, int((w - 14) / (12 * CHAR_W)))
    ll = wrap(label, maxc)
    sl = wrap(sub, int((w - 14) / (11 * CHAR_W))) if sub else []
    need = len(ll) * 15 + len(sl) * 14 + 10
    if need > h:
        bad.append((self.name, label, need, h))
    return orig(self, x, y, w, h, label, sub, kind)
svgkit.Canvas.box = box
import diagrams_b1 as d
for n, fn in d.DIAGRAMS.items():
    fn()
for b in bad:
    print(b)
print("overflow boxes:", len(bad))
