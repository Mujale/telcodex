import sys, re, os
ROOT = r"c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards"
sys.path.insert(0, ROOT + r"\tools")
from manifest import batch1
out = []
for p in batch1.PAGES:
    if p.get("redirect_to"):
        continue
    d, s = p["desc"], p["seo_title"]
    if not 140 <= len(d) <= 160:
        out.append(f"DESC {p['slug']} {len(d)}")
    if not 25 <= len(s) <= 58:
        out.append(f"SEO {p['slug']} {len(s)}")
    if not 3 <= len(p["terms"]) <= 12:
        out.append(f"TERMS {p['slug']}")
    md = ROOT + "\\" + p["md"].replace("/", "\\")
    t = open(md, encoding="utf8").read()
    words = len(t.split())
    gl = len(re.findall(r"glossary\.html#g-", t))
    links = len(re.findall(r"\]\([a-z0-9-]+\.html\)", t))
    imgs = re.findall(r"!\[[^\]]*\]\(images/([^ )]+)", t)
    alts = re.findall(r"!\[([^\]]*)\]\(images/", t)
    bad_alt = [a for a in alts if not 80 <= len(a) <= 200]
    h1 = t.split("\n", 1)[0]
    miss = [i for i in p["images"] if i not in imgs and not i.startswith("path-") and i != "learning-path-map.svg"]
    flag = []
    if words < 600: flag.append(f"words={words}")
    if gl < 3: flag.append(f"gl={gl}")
    if links < 4: flag.append(f"links={links}")
    if len(imgs) < 2: flag.append(f"imgs={len(imgs)}")
    if bad_alt: flag.append(f"alt:{[len(a) for a in bad_alt]}")
    if miss: flag.append(f"missing-img:{miss}")
    if h1 != "# " + p["title"]: flag.append("H1 mismatch: " + h1)
    if flag:
        out.append(p["slug"] + " " + " ".join(flag))
print("\n".join(out) or "all ok")
