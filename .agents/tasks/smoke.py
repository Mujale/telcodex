import functools, http.server, json, os, re, threading, urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8000), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
B = "http://localhost:8000/"
PAGES = ["", "start-here.html", "topics.html", "spec-lookup.html", "search.html?q=ambient", "a-z-index.html",
         "whats-new.html", "site-map.html", "ran.html", "ntn-3gpp.html", "isac.html", "glossary.html",
         "contact.html", "policy.html?doc=terms", "about.html", "editorial-policy.html", "sub-thz-6g.html",
         "assets/search-index.json", "sitemap.xml", "images/learning-path-map.svg", "articles/ambient-iot.md",
         "does-not-exist.html"]
for p in PAGES:
    try:
        r = urllib.request.urlopen(B + p)
        code, t = r.status, r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        code, t = e.code, ""
    info = []
    if p.endswith(".json"):
        info.append(f"entries={len(json.loads(t))}")
    elif p.endswith(".xml"):
        info.append(f"urls={t.count('<url>')} lastmod={t.count('<lastmod>')}")
    elif t:
        info.append("title=" + (re.search(r"<title>(.*?)</title>", t) or [None, "-"])[1][:60])
        for k, pat in [("crumbs", 'class="crumbs"'), ("pathnav", 'class="pathnav"'), ("ads", 'class="ad '),
                       ("jsonld", "application/ld+json"), ("adsense", "ca-pub-1740697015974190"),
                       ("cc", 'id="ccBanner"'), ("prerendered", "<!-- prerendered -->"), ("canonical", 'rel="canonical"')]:
            if pat in t:
                info.append(k)
        if "spec-lookup" in p:
            info.append(f"rows={t.count('<tr data-s=')}")
        if "pdf" in t.lower():
            info.append("!!PDF")
    print(code, p or "/", " ".join(info))
