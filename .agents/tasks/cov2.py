import json, sys, re, os
ROOT = r"c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards"
sys.path.insert(0, ROOT + r"\tools")
from manifest import batch2
cat = json.load(open(ROOT + r"\tools\spec_catalogue.json", encoding="utf8"))
rows = cat if isinstance(cat, list) else cat.get("specs", cat)
cov = set()
for p in batch2.PAGES:
    cov |= set(p["sources"]) | set(p.get("also", []))
miss = []
for r in rows:
    if str(r.get("batch")) in ("2", "BATCH-2") or r.get("batch") == 2:
        if r["spec"] not in cov:
            miss.append((r["spec"], r.get("title", "")[:60], r.get("page")))
print("catalogue batch-2 rows not covered:", len(miss))
for m in miss:
    print(m)
extra = sorted(c for c in cov if c not in {r["spec"] for r in rows})
print("sources/also not in catalogue:", extra)
# manifest field checks
for p in batch2.PAGES:
    d, s = p["desc"], p["seo_title"]
    f = []
    if not 140 <= len(d) <= 160: f.append(f"desc={len(d)}")
    if not 25 <= len(s) <= 58: f.append(f"seo={len(s)}")
    if not 3 <= len(p["terms"]) <= 12: f.append("terms")
    if not 3 <= len(p["related"]) <= 6: f.append("related")
    md = ROOT + "\\" + p["md"].replace("/", "\\")
    t = open(md, encoding="utf8").read()
    words = len(t.split())
    gl = len(re.findall(r"glossary\.html#g-", t))
    links = len(re.findall(r"\]\([a-z0-9-]+\.html\)", t))
    alts = re.findall(r"!\[([^\]]*)\]\(images/", t)
    imgs = re.findall(r"!\[[^\]]*\]\(images/([^ )]+)", t)
    bad = [len(a) for a in alts if not 80 <= len(a) <= 200]
    miss_i = [i for i in p["images"] if i not in imgs]
    if t.split("\n", 1)[0] != "# " + p["title"]: f.append("H1")
    if words < 600 and p["kind"] != "hub": f.append(f"words={words}")
    if words < 400: f.append(f"words={words}")
    if gl < 3: f.append(f"gl={gl}")
    if links < 4: f.append(f"links={links}")
    if len(imgs) < 2: f.append(f"imgs={len(imgs)}")
    if bad: f.append(f"alt={bad}")
    if miss_i: f.append(f"img-missing={miss_i}")
    if "> **Status:**" not in t: f.append("nostatus")
    if f:
        print(p["slug"], " ".join(f))
print("checked", len(batch2.PAGES))
