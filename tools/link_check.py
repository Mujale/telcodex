#!/usr/bin/env python3
"""Crawl the on-disk site (or a served copy with --base URL) and report broken references.

Starting from every root *.html it follows internal <a href>, <img src>, <script src>,
<link href> (CSS, icons), <source>, and checks:
  - the target file exists (or returns 200 with --base)
  - #fragments resolve to an id= / name= in the target html
  - CSS url(...) references resolve
  - SVG files in images/ parse as XML, have <title> and <desc>, and contain no <image> or external hrefs
  - every <img> has non-empty alt text
Exit code 1 on any problem.
"""
import glob
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from urllib.parse import urljoin, urlparse, unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = None
if "--base" in sys.argv:
    BASE = sys.argv[sys.argv.index("--base") + 1].rstrip("/") + "/"
SKIP_PAGES = {"google04eda253032fa913.html"}
EXT = re.compile(r"^(https?:|mailto:|tel:|data:|javascript:|//)", re.I)
problems = []
cache = {}


def local(path):
    return os.path.join(ROOT, unquote(path).replace("/", os.sep))


def exists(path):
    if BASE:
        try:
            with urllib.request.urlopen(BASE + path.lstrip("/"), timeout=15) as r:
                return r.status == 200
        except Exception:
            return False
    return os.path.isfile(local(path))


def ids_of(path):
    if path not in cache:
        try:
            t = open(local(path), encoding="utf-8").read()
        except OSError:
            t = ""
        t2 = re.sub(r"<script\b.*?</script>", "", t, flags=re.S)
        cache[path] = set(re.findall(r'\b(?:id|name)="([^"]+)"', t2))
    return cache[path]


def resolve(page, url):
    """Return (path, fragment) for an internal url, or None for external."""
    if EXT.match(url) or url.strip() == "":
        return None
    u = urlparse(url)
    p = u.path
    if p == "":
        p = page
    elif p == "/":
        p = "index.html"
    elif p.startswith("/"):
        p = p.lstrip("/")
    else:
        d = os.path.dirname(page)
        p = os.path.normpath(os.path.join(d, p)).replace("\\", "/")
    return p, u.fragment


def check_html(page):
    t = open(local(page), encoding="utf-8").read()
    body = re.sub(r"<script\b.*?</script>", "", t, flags=re.S)
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    t_all = re.sub(r"<script\b(?![^>]*\bsrc=)[^>]*>.*?</script>", "<script>", t, flags=re.S)
    t_all = re.sub(r"<!--.*?-->", "", t_all, flags=re.S)
    refs = []
    for m in re.finditer(r"<(a|img|script|link|source)\b([^>]*)>", t_all, flags=re.S):
        tag, attrs = m.group(1), m.group(2)
        if tag == "script" and "src=" not in attrs:
            continue
        for a in re.finditer(r'\b(href|src)="([^"]*)"', attrs):
            refs.append((tag, a.group(2)))
        if tag == "img":
            if not re.search(r'\balt="[^"]+"', attrs):
                problems.append(f"{page}: <img> without alt: {attrs[:70]}")
    for tag, url in refs:
        if tag == "a" and url.startswith("#"):
            pass
        r = resolve(page, url)
        if r is None:
            if tag in ("img", "script", "link") and re.match(r"^(https?:)?//", url) and tag == "img":
                problems.append(f"{page}: external image {url}")
            continue
        path, frag = r
        if not exists(path):
            problems.append(f"{page}: broken {tag} -> {url}")
            continue
        if frag and path.endswith(".html") and frag not in ids_of(path):
            problems.append(f"{page}: missing anchor #{frag} in {path}")
    return refs


def check_css(css):
    t = open(local(css), encoding="utf-8").read()
    for u in re.findall(r"url\(\s*['\"]?([^)'\"]+)['\"]?\s*\)", t):
        r = resolve(css, u)
        if r is None:
            if re.match(r"^(https?:)?//", u):
                problems.append(f"{css}: external url() {u}")
            continue
        if not exists(r[0]):
            problems.append(f"{css}: broken url() {u}")


def check_svg(svg):
    try:
        root = ET.parse(local(svg)).getroot()
    except ET.ParseError as e:
        problems.append(f"{svg}: XML parse error {e}")
        return
    names = [el.tag.split("}")[-1] for el in root.iter()]
    kids = [c.tag.split("}")[-1] for c in root]
    if "title" not in kids:
        problems.append(f"{svg}: missing <title>")
    if "desc" not in kids:
        problems.append(f"{svg}: missing <desc>")
    if "image" in names:
        problems.append(f"{svg}: contains <image> (embedded/raster content)")
    raw = open(local(svg), encoding="utf-8").read()
    if re.search(r'(href|src)="https?:', raw) or "data:image" in raw:
        problems.append(f"{svg}: external or data: reference")


def main():
    pages = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "*.html")))
    pages = [p for p in pages if p not in SKIP_PAGES]
    refs_total = 0
    for p in pages:
        refs_total += len(check_html(p))
    for css in glob.glob(os.path.join(ROOT, "assets", "*.css")):
        check_css("assets/" + os.path.basename(css))
    svgs = sorted(glob.glob(os.path.join(ROOT, "images", "*.svg")))
    for s in svgs:
        check_svg("images/" + os.path.basename(s))
    for s in sorted(glob.glob(os.path.join(ROOT, "*.svg"))):
        pass
    # images referenced from markdown must exist
    for md in glob.glob(os.path.join(ROOT, "content", "*.md")) + glob.glob(os.path.join(ROOT, "articles", "*.md")):
        t = open(md, encoding="utf-8").read()
        for u in re.findall(r"!\[[^\]]*\]\(([^)\s]+)", t):
            if re.match(r"^(https?:)?//", u):
                problems.append(f"{os.path.relpath(md, ROOT)}: external image {u}")
            elif not os.path.isfile(local(u)):
                problems.append(f"{os.path.relpath(md, ROOT)}: missing image {u}")
    for p in problems:
        print("  " + p)
    print(f"link_check: {len(pages)} pages, {refs_total} references, {len(svgs)} svg, "
          f"{len(problems)} problem(s){' [http]' if BASE else ' [disk]'}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
