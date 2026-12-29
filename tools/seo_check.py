#!/usr/bin/env python3
"""SEO and structured-data checks over the generated site (stdlib only).

    python tools/seo_check.py

Checks every *.html in the project root (except the Google verification file):
  - every <script type="application/ld+json"> parses with json.loads, and page.js injects none
  - exactly one <h1> (redirect stub: 0 allowed if noindex), exactly one rel="canonical"
  - unique <title> and meta description across indexable pages
  - every <head> has the google-adsense-account meta; no HTML contains adsbygoogle.js (page.js loads
    Auto ads only after consent) and none has a manual ad slot (class="ad ...)
  - window.PAGE.ads is true only on the home page, hub/explainer/guide/ref pages and spec-lookup;
    false or absent on utility, listing, policy, contact, 404 and redirect-stub pages
  - ADS_CLIENT and USE_GOOGLE_CMP = false in page.js
  - every TechArticle has the Organization 'telcodex.io' as author and no personal byline
  - every sitemap.xml <loc> maps to an existing, indexable file
  - every telcodex.io URL in llms.txt / llms-full.txt maps to an existing file
  - og-image.png is 1200x630; robots.txt names the required agents and the sitemap; _headers is sane
  - FAQPage present if and only if the body has an <h2> 'Frequently asked questions', and every
    question/answer is visible; DefinedTermSet on the glossary
  - WebSite SearchAction only on the home page, and page.js reads ?q=
Prints a summary and exits 1 on any failure.
"""
import glob
import json
import os
import re
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://telcodex.io"
CLIENT = "ca-pub-1740697015974190"
SKIP = {"google04eda253032fa913.html"}
AGENTS = ["Googlebot", "Bingbot", "DuckDuckBot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot",
          "Claude-SearchBot", "Claude-User", "anthropic-ai", "PerplexityBot", "Perplexity-User", "Google-Extended",
          "Applebot-Extended", "Amazonbot", "CCBot"]
UNDOCUMENTED_AGENTS = ["GrokBot", "xAI-Bot", "xAI-SearchBot"]
LD_RE = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
ADS_META = f'<meta name="google-adsense-account" content="{CLIENT}" />'
PAGE_ADS_RE = re.compile(r'window\.PAGE\s*=\s*\{[^}]*?"?\bads"?\s*:\s*(true|false)')
PAGE_KIND_RE = re.compile(r'window\.PAGE\s*=\s*\{[^}]*?"?\bkind"?\s*:\s*"([^"]+)"')
ADS_KINDS = ("hub", "explainer", "guide", "ref")
ADS_ALWAYS_OK = {"index.html", "spec-lookup.html"}
ADS_NEVER = {"404.html", "search.html", "policy.html", "contact.html", "site-map.html", "a-z-index.html",
             "topics.html", "articles.html", "whats-new.html", "about.html", "editorial-policy.html"}
FAQ_H2_RE = re.compile(r"<h2[^>]*>\s*Frequently asked questions\s*</h2>")

fails, notes = [], []


def fail(msg):
    fails.append(msg)


def read(p):
    with open(os.path.join(ROOT, p), "r", encoding="utf-8") as f:
        return f.read()


def url_to_file(u):
    if not u.startswith(BASE + "/"):
        return None
    path = u[len(BASE) + 1:].split("#")[0].split("?")[0]
    return path or "index.html"


def walk_types(node, out):
    if isinstance(node, dict):
        t = node.get("@type")
        if t:
            out.append((t, node))
        for v in node.values():
            walk_types(v, out)
    elif isinstance(node, list):
        for v in node:
            walk_types(v, out)


def text_of(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).replace("&amp;", "&").replace("&#x27;", "'").replace("&quot;", '"')


def main():
    pages = sorted(p for p in os.listdir(ROOT) if p.endswith(".html") and p not in SKIP)
    titles, descs = {}, {}
    noindex = set()
    ld_blocks = 0
    js = read("assets/page.js")
    if "ld+json" in js:
        fail("assets/page.js injects JSON-LD (must be static)")
    if CLIENT not in js or not re.search(r"ADS_CLIENT\s*=\s*[\"']" + CLIENT, js):
        fail("assets/page.js: ADS_CLIENT not set to " + CLIENT)
    if not re.search(r"USE_GOOGLE_CMP\s*=\s*false", js):
        fail("assets/page.js: USE_GOOGLE_CMP is not false")
    if not re.search(r"get\(\s*[\"']q[\"']\s*\)", js):
        fail("assets/page.js does not read ?q= (SearchAction target)")

    for p in pages:
        html = read(p)
        head = html.split("</head>", 1)[0]
        body = html.split("</head>", 1)[1] if "</head>" in html else ""
        is_noindex = bool(re.search(r'<meta name="robots" content="noindex', head))
        if is_noindex:
            noindex.add(p)
        types = []
        for raw in LD_RE.findall(html):
            ld_blocks += 1
            try:
                data = json.loads(raw)
            except Exception as e:  # noqa: BLE001
                fail(f"{p}: JSON-LD does not parse ({e})")
                continue
            walk_types(data, types)
        h1 = len(re.findall(r"<h1[\s>]", body))
        stub = 'http-equiv="refresh"' in head
        if not LD_RE.search(head) and not (stub and is_noindex):
            fail(f"{p}: no JSON-LD in <head>")
        if h1 != 1 and not (stub and is_noindex and h1 == 0):
            fail(f"{p}: {h1} <h1> elements")
        canon = re.findall(r'<link rel="canonical" href="([^"]+)"', head)
        if len(canon) != 1:
            fail(f"{p}: {len(canon)} canonical links")
        if ADS_META not in head:
            fail(f"{p}: google-adsense-account meta missing from <head>")
        if "adsbygoogle.js" in html:
            fail(f"{p}: contains adsbygoogle.js (ads must load from page.js after consent)")
        if 'class="ad ' in html or 'class="ad"' in html:
            fail(f"{p}: manual ad slot markup")
        m_ads = PAGE_ADS_RE.search(body)
        ads_on = bool(m_ads and m_ads.group(1) == "true")
        m_kind = PAGE_KIND_RE.search(body)
        kind = m_kind.group(1) if m_kind else ""
        if ads_on and (stub or p in ADS_NEVER or (p not in ADS_ALWAYS_OK and kind not in ADS_KINDS)):
            fail(f"{p}: window.PAGE.ads is true on a page that must not carry ads (kind {kind or '-'})")
        t = re.search(r"<title>(.*?)</title>", head, re.S)
        d = re.search(r'<meta name="description" content="([^"]*)"', head)
        if not t or not d:
            fail(f"{p}: missing title or description")
            continue
        if not is_noindex:
            titles.setdefault(t.group(1), []).append(p)
            descs.setdefault(d.group(1), []).append(p)
            tl = len(t.group(1).replace("&amp;", "&"))
            if not 30 <= tl <= 60:
                notes.append(f"{p}: title length {tl}")
            dl = len(d.group(1).replace("&amp;", "&"))
            if not 120 <= dl <= 160:
                notes.append(f"{p}: description length {dl}")
        tnames = [x[0] if isinstance(x[0], str) else ",".join(x[0]) for x in types]
        # FAQPage: every question must be visible in the body
        vis = text_of(body)
        has_faq_ld = "FAQPage" in tnames
        has_faq_h2 = bool(FAQ_H2_RE.search(body))
        if has_faq_ld != has_faq_h2:
            fail(f"{p}: FAQPage JSON-LD {'present' if has_faq_ld else 'absent'} but visible FAQ heading "
                 f"{'present' if has_faq_h2 else 'absent'}")
        if "TechArticle" in tnames:
            arts = [n for ty, n in types if ty == "TechArticle"]
            for a in arts:
                au = a.get("author") or {}
                if not (isinstance(au, dict) and au.get("@type") == "Organization" and au.get("name") == "telcodex.io"):
                    fail(f"{p}: TechArticle author is not the Organization 'telcodex.io'")
            if 'class="mb-item byline"' in body:
                fail(f"{p}: visible personal byline present (removed by design)")
        for ty, node in types:
            if ty == "FAQPage":
                for q in node.get("mainEntity", []):
                    name = q.get("name", "")
                    ans = q.get("acceptedAnswer", {}).get("text", "")
                    if name not in vis or ans not in vis:
                        fail(f"{p}: FAQ question/answer not visible: {name[:60]}")
        has_search = any(ty == "WebSite" and "potentialAction" in node for ty, node in types)
        if has_search and p != "index.html":
            fail(f"{p}: WebSite SearchAction outside the home page")
        if p == "index.html" and not has_search:
            fail("index.html: WebSite SearchAction missing")
        if p == "index.html" and "Organization" not in tnames:
            fail("index.html: Organization missing")
        if p == "glossary.html":
            sets = [n for ty, n in types if ty == "DefinedTermSet"]
            if not sets or len(sets[0].get("hasDefinedTerm", [])) < 50:
                fail("glossary.html: DefinedTermSet missing or too small")
            else:
                ids = set(re.findall(r'id="(g-[^"]+)"', body))
                for term in sets[0]["hasDefinedTerm"]:
                    frag = term["url"].split("#", 1)[1]
                    if frag not in ids:
                        fail(f"glossary.html: DefinedTerm anchor #{frag} not on page")

    for t, ps in titles.items():
        if len(ps) > 1:
            fail(f"duplicate title {t!r}: {ps}")
    for d, ps in descs.items():
        if len(ps) > 1:
            fail(f"duplicate description on {ps}")

    # sitemap
    sm = read("sitemap.xml")
    locs = re.findall(r"<loc>([^<]+)</loc>", sm)
    for u in locs:
        f = url_to_file(u.replace("&amp;", "&"))
        if not f or not os.path.exists(os.path.join(ROOT, f)):
            fail(f"sitemap: {u} has no file")
        elif f in noindex:
            fail(f"sitemap: {u} is noindex")

    # llms files
    llms_urls = 0
    for name in ("llms.txt", "llms-full.txt"):
        if not os.path.exists(os.path.join(ROOT, name)):
            fail(f"{name} missing")
            continue
        txt = read(name)
        if not txt.startswith("# telcodex.io"):
            fail(f"{name} does not start with '# telcodex.io'")
        for u in re.findall(r"https://telcodex\.io/[^\s)>\]]*", txt):
            llms_urls += 1
            f = url_to_file(u)
            if not f or not os.path.exists(os.path.join(ROOT, f)):
                fail(f"{name}: {u} has no file")
            elif f in noindex:
                fail(f"{name}: {u} is noindex")

    # og image
    og = os.path.join(ROOT, "images", "og-image.png")
    if not os.path.exists(og):
        fail("images/og-image.png missing")
    else:
        with open(og, "rb") as fh:
            hdr = fh.read(24)
        if hdr[:8] != b"\x89PNG\r\n\x1a\n" or struct.unpack(">II", hdr[16:24]) != (1200, 630):
            fail("images/og-image.png is not a 1200x630 PNG")

    # robots.txt
    rb = read("robots.txt")
    for a in AGENTS:
        if not re.search(r"^User-agent:\s*" + re.escape(a) + r"\s*$", rb, re.M | re.I):
            fail(f"robots.txt: no User-agent line for {a}")
    for a in UNDOCUMENTED_AGENTS:
        if re.search(r"^User-agent:\s*" + re.escape(a) + r"\s*$", rb, re.M | re.I):
            fail(f"robots.txt: undocumented User-agent token {a}")
    for d in ("/tools/", "/.agents/", "/.kiro/"):
        if f"Disallow: {d}" not in rb:
            fail(f"robots.txt: Disallow {d} missing")
    if "Sitemap: https://telcodex.io/sitemap.xml" not in rb:
        fail("robots.txt: Sitemap line missing")
    import urllib.robotparser as rp
    parser = rp.RobotFileParser()
    parser.parse(rb.splitlines())
    for a in AGENTS + ["SomeOtherBot"]:
        if not parser.can_fetch(a, BASE + "/ran.html"):
            fail(f"robots.txt blocks {a} from content pages")
        if parser.can_fetch(a, BASE + "/tools/site.py"):
            fail(f"robots.txt allows {a} into /tools/")

    # _headers
    if not os.path.exists(os.path.join(ROOT, "_headers")):
        fail("_headers missing")
    else:
        cur = None
        for line in read("_headers").splitlines():
            if line and not line[0].isspace() and not line.startswith("#"):
                cur = line.strip()
            elif "X-Robots-Tag" in line and cur in ("/*", "/", "/*.html"):
                fail(f"_headers: X-Robots-Tag on {cur}")
    for req in ("ads.txt", "google04eda253032fa913.html"):
        if not os.path.exists(os.path.join(ROOT, req)):
            fail(f"{req} missing")

    print(f"seo_check: {len(pages)} html pages, {ld_blocks} JSON-LD blocks parsed, {len(noindex)} noindex, "
          f"{len(locs)} sitemap URLs, {llms_urls} llms URLs")
    for n in notes:
        print("  note " + n)
    for f in fails:
        print("  FAIL " + f)
    print(f"seo_check: {len(fails)} failure(s), {len(notes)} note(s)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
