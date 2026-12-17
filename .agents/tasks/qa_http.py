"""HTTP QA: fetch every sitemap page from a running server and check it renders with content."""
import functools, http.server, json, os, re, sys, threading, urllib.request, urllib.error
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8000),
                                      functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
B = "http://localhost:8000/"


def get(p):
    try:
        r = urllib.request.urlopen(B + p, timeout=20)
        return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""


code, sm = get("sitemap.xml")
urls = [u.replace("https://telcodex.io/", "") for u in re.findall(r"<loc>(.*?)</loc>", sm)]
print("sitemap", code, len(urls), "urls")
bad = []
stats = dict(pages=0, crumbs=0, pathnav=0, prerendered=0, nav=0)
for u in urls:
    c, t = get(u)
    stats["pages"] += 1
    if c != 200:
        bad.append(f"{u}: HTTP {c}"); continue
    doc = re.search(r'<article[^>]*id="doc"[^>]*>(.*?)</article>', t, re.S) or re.search(r'id="doc"[^>]*>(.*?)</(?:article|div)>\s*<', t, re.S)
    text = re.sub(r"<[^>]+>", " ", t)
    words = len(re.findall(r"\w+", re.sub(r"<(script|style)\b.*?</\1>", " ", t, flags=re.S)))
    if words < 150:
        bad.append(f"{u}: only {words} words")
    if 'class="topnav' not in t and 'id="topnav' not in t and "<nav" not in t:
        bad.append(f"{u}: no nav")
    else:
        stats["nav"] += 1
    if 'class="crumbs"' in t: stats["crumbs"] += 1
    elif u not in ("", "index.html"): bad.append(f"{u}: no breadcrumbs")
    if 'class="pathnav"' in t: stats["pathnav"] += 1
    if "<!-- prerendered -->" in t: stats["prerendered"] += 1
    if "ca-pub-1740697015974190" not in t: bad.append(f"{u}: no AdSense tag")
    if "USE_GOOGLE_CMP" in t and "USE_GOOGLE_CMP = true" in t: bad.append(f"{u}: CMP flipped")
c, js = get("assets/page.js")
if "USE_GOOGLE_CMP = false" not in js and "USE_GOOGLE_CMP=false" not in js:
    bad.append("page.js: USE_GOOGLE_CMP not false")
c, idx = get("assets/search-index.json")
data = json.loads(idx)
q = "ambient"
hits = [e for e in data if q in json.dumps(e).lower()]
print("search-index", c, len(data), "entries;", f"query '{q}' ->", len(hits), "hits:",
      ", ".join((e.get("t") or e.get("title") or e.get("u") or "?") for e in hits[:5]) if isinstance(data, list) else "")
c, s = get("search.html?q=ambient")
print("search.html", c, "has search script" if "search" in s else "")
for p in ["assets/page.css", "images/learning-path-map.svg", "ads.txt", "robots.txt", "content/ambient-iot.md", "does-not-exist.html"]:
    print("GET", p, get(p)[0])
print(stats)
for b in bad:
    print("  PROBLEM", b)
print("http_check:", len(bad), "problem(s)")
srv.shutdown()
print("server stopped")
if "--links" in sys.argv:
    pass
