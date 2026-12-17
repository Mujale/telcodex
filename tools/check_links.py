#!/usr/bin/env python3
"""Site link and page-shell checker (stdlib only).

Checks every root *.html (except the Google verification file):
  - internal href/src targets exist (files, plus #g-... anchors in glossary.html)
  - exactly one <h1>, a <title> and a meta description, both unique across indexable pages
  - every <img> has non-empty alt text
  - every manifest spec in tools/spec_catalogue.json is used by some page (sources/also) [--strict only]

Default mode reports problems and exits 0 so batches can reference pages that do not exist yet.
--strict (used by make_all.py full run and the qa step) exits 1 on any problem.
"""
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
STRICT = "--strict" in sys.argv
SKIP = {"google04eda253032fa913.html"}


def main():
    problems = []
    files = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "*.html")))
    gloss = open(os.path.join(ROOT, "glossary.html"), encoding="utf-8").read() if "glossary.html" in files else ""
    gloss_ids = set(re.findall(r'id="(g-[^"]+)"', gloss))
    titles, descs = {}, {}
    for f in files:
        if f in SKIP:
            continue
        t = open(os.path.join(ROOT, f), encoding="utf-8").read()
        redirect = 'http-equiv="refresh"' in t
        body = re.sub(r"<script\b.*?</script>", "", t, flags=re.S)
        for attr, url in re.findall(r'\b(href|src)="([^"]+)"', body):
            if re.match(r"^(https?:|mailto:|tel:|data:|javascript:)", url):
                continue
            path, _, frag = url.partition("#")
            path = path.split("?")[0]
            if path in ("", "/"):
                target = "index.html" if path == "/" else f
            else:
                target = path.lstrip("/")
            if not os.path.exists(os.path.join(ROOT, target)):
                problems.append(f"{f}: broken {attr} -> {url}")
                continue
            if target == "glossary.html" and frag.startswith("g-") and frag not in gloss_ids:
                problems.append(f"{f}: missing glossary anchor #{frag}")
        if redirect:
            continue
        h1 = len(re.findall(r"<h1\b", t))
        if h1 != 1:
            problems.append(f"{f}: {h1} <h1> elements (expected 1)")
        for alt in re.findall(r"<img\b[^>]*>", t):
            if not re.search(r'alt="[^"]+"', alt):
                problems.append(f"{f}: <img> without alt text")
        if 'content="noindex' in t:
            continue
        m = re.search(r"<title>(.*?)</title>", t, re.S)
        d = re.search(r'<meta name="description" content="([^"]*)"', t)
        if not m:
            problems.append(f"{f}: no <title>")
        else:
            titles.setdefault(m.group(1).strip(), []).append(f)
        if not d or not d.group(1).strip():
            problems.append(f"{f}: no meta description")
        else:
            descs.setdefault(d.group(1).strip(), []).append(f)
    for k, v in titles.items():
        if len(v) > 1:
            problems.append(f"duplicate <title> on {', '.join(v)}")
    for k, v in descs.items():
        if len(v) > 1:
            problems.append(f"duplicate description on {', '.join(v)}")
    if STRICT:
        sys.path.insert(0, HERE)
        from manifest import load_pages  # noqa: E402
        used = set()
        for p in load_pages():
            used.update(p.get("sources", []))
            used.update(p.get("also", []))
        cat = json.load(open(os.path.join(HERE, "spec_catalogue.json"), encoding="utf-8"))
        missing = [c["spec"] for c in cat if c["spec"] not in used]
        if missing:
            problems.append(f"{len(missing)} catalogue specs not covered by any page: {', '.join(missing[:40])}"
                            + (" ..." if len(missing) > 40 else ""))
    for p in problems:
        print("  " + p)
    print(f"check_links: {len(files)} html files, {len(problems)} problem(s){' (strict)' if STRICT else ''}")
    sys.exit(1 if (STRICT and problems) else 0)


if __name__ == "__main__":
    main()
