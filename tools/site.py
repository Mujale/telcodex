#!/usr/bin/env python3
"""telcodex.io site generator (stdlib only, idempotent).

Reads the manifest in tools/manifest/ and writes every page shell:
  <slug>.html            one per manifest page (breadcrumbs, nav, prev/next, related ...)
  topics.html, a-z-index.html, spec-lookup.html, whats-new.html, site-map.html,
  search.html, articles.html, 404.html, redirect stubs
  assets/search-index.json, sitemap.xml
and re-stamps the shared regions (<!--SITE:TOPNAV-->, SITE:FOOTER, SITE:CC, HOME-GRID)
of the handwritten pages (index.html, contact.html, policy.html).

Run order:  python tools/diagrams.py  ->  python tools/site.py  ->  python tools/build.py
(or simply:  python tools/make_all.py)

Options:  --strict   unknown slugs in related/prereqs/next become errors (exit 1)

Markdown conventions read here:
  - '## Heading {#some-id}' sets a fixed anchor id (build.py emits it; the TOC links to it).
  - FAQ: a '## Frequently asked questions' section (or '## FAQ') with '### question' lines, each
    followed by its answer. Authoring rule: an answer is ONE plain paragraph (no lists or tables),
    so the FAQPage JSON-LD text equals the visible text. FAQPage JSON-LD comes only from this section.

Ads: no manual ad slots. window.PAGE.ads (ad_eligible) tells page.js whether Auto ads may load on
the page after advertising consent; the <head> carries only the google-adsense-account meta.
"""
import datetime
import html as _html
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from manifest import (SITE, GROUPS, GROUP_BY_ID, NAV_MAIN, NAV_SPECIAL, NAV_MORE,  # noqa: E402
                      STAGES, STATUS_CHIPS, DEFAULTS, load_pages)

STRICT = "--strict" in sys.argv
WARNINGS = []
ERRORS = []
BASE = SITE["base"]
CLIENT = SITE["adsense_client"]
AUTHOR = SITE["author"]
ARTICLE_KINDS = ("hub", "explainer", "guide", "ref")
NAV_SHORT = {"foundations": "Foundations", "architecture": "Architecture", "ran": "RAN",
             "core": "Core", "ai": "AI &amp; Analytics", "management": "Management",
             "security": "Security"}
CHAIN_KINDS = ("hub", "explainer", "guide")
TOOL_KINDS = ("tool",)


def warn(msg):
    WARNINGS.append(msg)
    print("  WARN " + msg)


def err(msg):
    ERRORS.append(msg)
    print("  ERROR " + msg)


def esc(s):
    return _html.escape(s or "", quote=True)


def read(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def fmt_month(iso):
    try:
        d = datetime.date.fromisoformat(iso)
        return d.strftime("%B %Y")
    except Exception:
        return iso


def fmt_day(iso):
    try:
        d = datetime.date.fromisoformat(iso)
        return f"{d.day} {d.strftime('%B %Y')}"
    except Exception:
        return iso


# --------------------------------------------------------------------------
# Manifest loading and normalisation
# --------------------------------------------------------------------------
def load_manifest():
    recs, order = {}, []
    for raw in load_pages():
        r = dict(DEFAULTS)
        r.update(raw)
        s = r.get("slug")
        if not s or not re.match(r"^[a-z0-9-]+$", s):
            err(f"bad slug {s!r}")
            continue
        if s in recs:
            err(f"duplicate slug {s}")
            continue
        if r["group"] not in GROUP_BY_ID:
            err(f"{s}: unknown group {r['group']}")
            continue
        recs[s] = r
        order.append(s)
    # synthesise missing hubs
    for g in GROUPS:
        if g["hub"] not in recs:
            title = "Start here: the 6G learning path" if g["id"] == "start" else g["name"]
            recs[g["hub"]] = dict(DEFAULTS, slug=g["hub"], title=title, group=g["id"], kind="hub",
                                  order=0, desc=g["blurb"], synthesized=True,
                                  status=[])
            order.append(g["hub"])
    for s, r in recs.items():
        if r["kind"] not in TOOL_KINDS and not r["handwritten"] and not r["redirect_to"] and not r["md"]:
            r["md"] = f"content/{s}.md"
        if not r["seo_title"]:
            r["seo_title"] = r["title"]
    return recs, order


def md_ok(r):
    return bool(r.get("md")) and os.path.exists(os.path.join(ROOT, r["md"]))


HEAD_ID_RE = re.compile(r"\s*\{#[^}]+\}\s*$")
FAQ_H2_RE = re.compile(r"^##\s+(Frequently asked questions|FAQ)\b", re.I)


def head_text(t):
    """Heading text without a trailing {#id} anchor and without inline markdown markers."""
    return re.sub(r"[*`]", "", HEAD_ID_RE.sub("", t)).strip()


def parse_faq(text):
    """[{'q','a'}] from a '## Frequently asked questions' (or '## FAQ') section, up to the next '## '.

    Each '### question' is followed by its answer paragraph line(s) until the next ### or ##.
    Authoring rule: an answer is one plain paragraph (no lists or tables), so the FAQPage
    JSON-LD text equals the visible text."""
    out, inside, q, ans = [], False, None, []

    def flush():
        if q is not None:
            a = strip_md(" ".join(x.strip() for x in ans if x.strip()))
            if a:
                out.append({"q": strip_md(head_text(q)), "a": a})

    for line in text.splitlines():
        if line.startswith("## "):
            if inside:
                break
            inside = bool(FAQ_H2_RE.match(HEAD_ID_RE.sub("", line)))
            continue
        if not inside:
            continue
        if line.startswith("### "):
            flush()
            q, ans = line[4:], []
        elif q is not None:
            ans.append(line)
    flush()
    return out


def classify(recs):
    """Return the set of live slugs; warn about skipped records."""
    live = set()
    members = {}
    for s, r in recs.items():
        members.setdefault(r["group"], []).append(s)
    for s, r in recs.items():
        if r["redirect_to"]:
            live.add(s)
        elif r["handwritten"]:
            if os.path.exists(os.path.join(ROOT, s + ".html")):
                live.add(s)
            else:
                warn(f"{s}: handwritten page {s}.html not found - skipped")
        elif r["kind"] in TOOL_KINDS:
            live.add(s)
        elif md_ok(r):
            live.add(s)
    # hubs without markdown: live when the group has at least one other live page (or is start/reference)
    for g in GROUPS:
        hub = recs[g["hub"]]
        if g["hub"] in live:
            continue
        others = [m for m in members.get(g["id"], []) if m != g["hub"] and m in live]
        if hub.get("synthesized") or hub["kind"] == "hub":
            if others or g["id"] in ("start", "reference"):
                live.add(g["hub"])
    for s, r in recs.items():
        if s not in live and not (r.get("synthesized")):
            warn(f"{s}: markdown {r.get('md')} not found - page skipped (placeholder-safe)")
    for g in GROUPS:
        if g["hub"] not in live:
            print(f"  note: group '{g['id']}' has no content yet - hub '{g['hub']}' not generated")
    return live


class Site:
    def __init__(self):
        self.recs, self.order = load_manifest()
        self.live = classify(self.recs)
        self.pages = {s: self.recs[s] for s in self.order if s in self.live}
        self.chain = self._chain()
        self.chain_idx = {s: i for i, s in enumerate(self.chain)}
        self.words = {}
        self.headings = {}
        self.h2 = {}
        self.faq = {}
        for s, r in self.pages.items():
            self._scan_md(s, r)
        self._resolve_links()

    # -- chain -------------------------------------------------------------
    def _chain(self):
        items = []
        for s, r in self.pages.items():
            g = GROUP_BY_ID[r["group"]]
            if g["path"] >= 99 or r["kind"] not in CHAIN_KINDS or r["redirect_to"]:
                continue
            items.append((g["path"], r["order"], s))
        items.sort()
        return [s for _p, _o, s in items]

    def _scan_md(self, s, r):
        words, heads = 0, []
        if md_ok(r):
            text = read(os.path.join(ROOT, r["md"]))
            words = len(re.findall(r"[A-Za-z0-9][\w'.-]*", re.sub(r"[#>*`|\[\]()!_-]+", " ", text)))
            self.h2[s] = [head_text(m.group(1)) for m in re.finditer(r"^##\s+(.*)$", text, re.M)]
            for m in re.finditer(r"^(#{2,3})\s+(.*)$", text, re.M):
                heads.append(head_text(m.group(2)))
            faq = parse_faq(text)
            if faq:
                self.faq[s] = faq
        self.words[s] = words
        self.headings[s] = heads

    def _known(self, owner, slugs, field):
        out = []
        for x in slugs or []:
            if x in self.pages and x != owner and not self.pages[x]["redirect_to"]:
                if x not in out:
                    out.append(x)
            else:
                msg = f"{owner}: {field} references unknown or unpublished slug '{x}'"
                if STRICT:
                    err(msg)
                else:
                    warn(msg)
        return out

    def _resolve_links(self):
        for s, r in self.pages.items():
            r["_related"] = self._known(s, r["related"], "related")
            prev_s, next_s = self.neighbours(s)
            hub = GROUP_BY_ID[r["group"]]["hub"]
            if r["prereqs"] is None:
                pre = []
                if r["kind"] != "hub" and hub in self.pages and hub != s:
                    pre.append(hub)
                if prev_s and prev_s not in pre:
                    pre.append(prev_s)
                r["_prereqs"] = pre[:3] if r["kind"] != "hub" else ([prev_s] if prev_s else [])
            else:
                r["_prereqs"] = self._known(s, r["prereqs"], "prereqs")[:3]
            if r["next"] is None:
                nx = []
                if next_s:
                    nx.append(next_s)
                for x in r["_related"]:
                    if x not in nx:
                        nx.append(x)
                r["_next"] = nx[:3]
            else:
                r["_next"] = self._known(s, r["next"], "next")[:3]
            if len(r["_related"]) < 3:
                for sib in self.group_pages(r["group"]):
                    if sib != s and sib not in r["_related"] and len(r["_related"]) < 3 \
                            and GROUP_BY_ID[r["group"]]["path"] < 99:
                        r["_related"].append(sib)

    # -- helpers -----------------------------------------------------------
    def neighbours(self, s):
        i = self.chain_idx.get(s) if hasattr(self, "chain_idx") else None
        if i is None:
            return None, None
        prev_s = self.chain[i - 1] if i > 0 else None
        next_s = self.chain[i + 1] if i + 1 < len(self.chain) else None
        return prev_s, next_s

    def group_pages(self, gid):
        items = [(r["order"], s) for s, r in self.pages.items()
                 if r["group"] == gid and not r["redirect_to"]]
        return [s for _o, s in sorted(items)]

    def group_live(self, gid):
        return GROUP_BY_ID[gid]["hub"] in self.pages

    def hub_of(self, gid):
        return GROUP_BY_ID[gid]["hub"]

    def title(self, s):
        return self.pages[s]["title"]

    def indexable(self):
        return [s for s, r in self.pages.items() if not r["redirect_to"] and not r["noindex"]]


# --------------------------------------------------------------------------
# Shared partials
# --------------------------------------------------------------------------
LOGO_SVG = ('<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><defs>'
            '<linearGradient id="hdrLogo" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#2563eb"/>'
            '<stop offset="100%" stop-color="#7c3aed"/></linearGradient></defs>'
            '<rect width="64" height="64" rx="14" fill="#fff"/>'
            '<g fill="none" stroke="url(#hdrLogo)" stroke-width="3.6" stroke-linecap="round">'
            '<path d="M23.6 16A13 13 0 0 0 23.6 36"/><path d="M40.4 16A13 13 0 0 1 40.4 36"/>'
            '<path d="M18.5 10A21 21 0 0 0 18.5 42" opacity=".65"/><path d="M45.5 10A21 21 0 0 1 45.5 42" opacity=".65"/></g>'
            '<circle cx="32" cy="26" r="5" fill="url(#hdrLogo)"/>'
            '<path d="M32 31L24.5 54H39.5Z" fill="url(#hdrLogo)"/>'
            '<path d="M28 46H36" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/></svg>')

CC_BLOCK = """<div class="cc-banner hidden" id="ccBanner" role="dialog" aria-live="polite" aria-label="Cookie consent"><div class="cc-inner">
  <div class="cc-text"><strong>We value your privacy</strong>We use strictly necessary cookies to make this site work. With your consent we would also use cookies for analytics and advertising (including Google AdSense). You can accept all, reject all non-essential cookies, or choose per category. See our <a href="policy.html?doc=cookie" target="_blank" rel="noopener">Cookie Policy</a>, <a href="policy.html?doc=privacy" target="_blank" rel="noopener">Privacy Policy</a> and <a href="policy.html?doc=terms" target="_blank" rel="noopener">Terms &amp; Conditions</a>.</div>
  <div class="cc-actions"><button type="button" class="btn btn-outline" id="ccReject">Reject all</button><button type="button" class="btn btn-outline" id="ccCustomize">Customize</button><button type="button" class="btn btn-primary" id="ccAccept">Accept all</button></div>
</div></div>
<div class="cc-overlay hidden" id="ccOverlay" role="dialog" aria-modal="true" aria-label="Cookie preferences"><div class="cc-modal">
  <h2>Cookie preferences</h2><p>Choose which categories of cookies you allow. Strictly necessary cookies are always on. You can change these choices any time via Cookie settings in the footer.</p>
  <div class="cc-cat"><div class="cc-cat-head"><h3>Strictly necessary</h3><span class="locked">Always on</span></div><p>Required for core functionality and to remember your consent choices.</p></div>
  <div class="cc-cat"><div class="cc-cat-head"><h3>Analytics</h3><label class="sw"><input type="checkbox" id="catAnalytics" /><span class="slider"></span></label></div><p>Anonymous, aggregated usage. Loads only if enabled.</p></div>
  <div class="cc-cat"><div class="cc-cat-head"><h3>Advertising</h3><label class="sw"><input type="checkbox" id="catAds" /><span class="slider"></span></label></div><p>Google AdSense and personalised/limited ads. Loads only if enabled.</p></div>
  <div class="cc-modal-actions"><button type="button" class="btn btn-outline" id="ccModalReject">Reject all</button><button type="button" class="btn btn-primary" id="ccModalSave">Save choices</button></div>
</div></div>"""


def href(s, pre=""):
    return f"{pre}{s}.html"


def search_form(pre=""):
    return (f'<form class="tsearch" role="search" action="{pre}search.html" method="get">'
            '<label class="sr-only" for="siteSearch">Search the site</label>'
            '<input id="siteSearch" type="search" name="q" placeholder="Search topics, terms, specs" '
            'autocomplete="off" aria-autocomplete="list" aria-controls="siteSugg" aria-expanded="false" />'
            '<div class="sugg" id="siteSugg" role="listbox" aria-label="Search suggestions" hidden></div></form>')


def topnav_html(site, cur_group, cur_slug, pre=""):
    """Top utility bar + header + main navigation (desktop row and mobile menu)."""
    def cur(s):
        return ' aria-current="page"' if s == cur_slug else ""

    def glink(gid, label=None):
        if not site.group_live(gid):
            return ""
        hub = site.hub_of(gid)
        act = ' class="active"' if gid == cur_group else ""
        label = label or NAV_SHORT.get(gid) or esc(GROUP_BY_ID[gid]["name"])
        return f'<a href="{href(hub, pre)}" data-group="{gid}"{act}{cur(hub)}>{label}</a>'

    def dd(label, gids, first_href, first_label):
        live = [g for g in gids if site.group_live(g)]
        if not live:
            return ""
        act = " active" if cur_group in gids else ""
        items = "".join(
            f'<li><a href="{href(site.hub_of(g), pre)}" data-group="{g}"{cur(site.hub_of(g))}>{esc(GROUP_BY_ID[g]["name"])}</a></li>'
            for g in live)
        return (f'<details class="dd"><summary class="{act.strip()}">{label}</summary>'
                f'<ul><li><a href="{first_href}" class="dd-first">{first_label}</a></li>{items}</ul></details>')

    ref_links = [("topics", "Browse by topic"), ("a-z-index", "A-Z index"), ("spec-lookup", "Spec lookup"),
                 ("glossary", "Glossary"), ("whats-new", "What's new"), ("site-map", "Site map")]
    ref_items = "".join(f'<li><a href="{href(s, pre)}"{cur(s)}>{esc(l)}</a></li>' for s, l in ref_links if s in site.pages)
    ref_act = " active" if cur_group == "reference" else ""
    desktop = []
    if "start-here" in site.pages:
        a = ' class="active"' if cur_group == "start" else ""
        desktop.append(f'<a href="{href("start-here", pre)}" data-group="start"{a}{cur("start-here")}>Start here</a>')
    desktop += [glink(g) for g in NAV_MAIN]
    desktop.append(dd("Specialised", NAV_SPECIAL, f'{pre}topics.html#grp-{NAV_SPECIAL[0]}', "All specialised topics"))
    desktop.append(dd("More", NAV_MORE, f'{pre}topics.html#grp-{NAV_MORE[0]}', "Energy and charging"))
    desktop.append(f'<details class="dd"><summary class="{ref_act.strip()}">Reference</summary><ul>{ref_items}</ul></details>')

    mobile = []
    for letter, name, blurb, gids in STAGES:
        links = []
        for g in gids:
            if site.group_live(g):
                h = site.hub_of(g)
                links.append(f'<li><a href="{href(h, pre)}" data-group="{g}"{cur(h)}>{esc(GROUP_BY_ID[g]["name"])}</a></li>')
        if links:
            mobile.append(f'<div class="nm-stage"><p class="nm-h">{letter}. {esc(name)}</p><ul>{"".join(links)}</ul></div>')
    mobile.append(f'<div class="nm-stage"><p class="nm-h">Tools</p><ul>{ref_items}</ul></div>')

    return (
        f'<div class="topbar"><div class="inner"><nav aria-label="Utility"><a href="/">Home</a>'
        f'<a href="{href("start-here", pre)}">Start here</a><a href="{href("topics", pre)}">Browse topics</a>'
        f'<a href="{href("glossary", pre)}">Glossary</a><a href="{href("about", pre)}">About</a>'
        f'<a href="{href("contact", pre)}">Contact</a></nav>{search_form(pre)}</div></div>\n'
        f'<header class="site"><div class="inner"><a class="brandlink" href="/"><div class="brand">'
        f'<div class="logo">{LOGO_SVG}</div><div><span class="bname">{SITE["name"]}</span><div class="sub">{esc(SITE["tagline"])}</div></div></div></a></div></header>\n'
        f'<nav class="topics" aria-label="Main"><div class="inner"><div class="nav-d">{"".join(x for x in desktop if x)}</div>'
        f'<details class="nav-m"><summary>Browse by topic</summary><div class="nav-m-body">{"".join(mobile)}</div></details></div></nav>'
    )


def footer_html(pre=""):
    links = [("start-here", "Start here"), ("topics", "Topics"), ("a-z-index", "A-Z"), ("spec-lookup", "Spec lookup"),
             ("glossary", "Glossary"), ("whats-new", "What's new"), ("about", "About"),
             ("editorial-policy", "Editorial policy"), ("contact", "Contact")]
    a = "".join(f'<a href="{href(s, pre)}">{esc(l)}</a>' for s, l in links)
    a += (f'<a href="{pre}policy.html?doc=privacy">Privacy Policy</a>'
          f'<a href="{pre}policy.html?doc=cookie">Cookie Policy</a>'
          f'<a href="{pre}policy.html?doc=terms">Terms &amp; Conditions</a>'
          f'<a href="{pre}site-map.html">Site map</a>'
          '<button type="button" id="ccSettings">Cookie settings</button>'
          '<button type="button" id="ccDoNotSell">Do Not Sell or Share My Info</button>')
    return (f'<footer class="site"><div class="inner"><div class="fcol"><span>&copy; <span id="yr"></span> {SITE["name"]} &middot; '
            f'{esc(SITE["tagline"])}.</span>'
            '<span class="fnote">3GPP is a trademark of its organizational partners. telcodex.io is independent and not endorsed by 3GPP.</span></div>'
            f'<nav class="flinks" aria-label="Footer">{a}</nav></div></footer>')


def head_html(*, title, desc, keywords="", slug="", canonical=None, og_type="article", noindex=False,
              jsonld=None, pre="", published=None, modified=None, full_title=None, author=None):
    canon = canonical or f"{BASE}/{slug}.html"
    auth = f'<meta name="author" content="{esc(author)}" />\n' if author else ""
    full_title = full_title or f"{title} | {SITE['name']}"
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large"
    ld = ""
    if jsonld:
        ld = ('<script type="application/ld+json">\n' +
              json.dumps(jsonld, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "\n</script>\n")
    kw = f'<meta name="keywords" content="{esc(keywords)}" />\n' if keywords else ""
    og_img = BASE + SITE["og_image"]
    art = ""
    if og_type == "article" and published:
        art += f'<meta property="article:published_time" content="{published}" />\n'
    if og_type == "article" and modified:
        art += f'<meta property="article:modified_time" content="{modified}" />\n'
    return (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8" />\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1.0" />\n'
        f"<title>{esc(full_title)}</title>\n"
        f'<meta name="description" content="{esc(desc)}" />\n{kw}{auth}'
        f'<meta name="robots" content="{robots}" />\n'
        f'<link rel="canonical" href="{canon}" />\n'
        f'<link rel="icon" href="{pre}favicon.ico" sizes="48x48" />\n'
        f'<link rel="icon" href="{pre}favicon.svg" type="image/svg+xml" />\n'
        f'<link rel="apple-touch-icon" href="{pre}images/apple-touch-icon.png" />\n'
        f'<link rel="alternate" type="text/plain" title="llms.txt" href="{BASE}/llms.txt" />\n'
        f'<meta property="og:type" content="{og_type}" />\n<meta property="og:site_name" content="{SITE["name"]}" />\n'
        '<meta property="og:locale" content="en_US" />\n'
        f'<meta property="og:title" content="{esc(title)}" />\n<meta property="og:description" content="{esc(desc)}" />\n'
        f'<meta property="og:url" content="{canon}" />\n'
        f'<meta property="og:image" content="{og_img}" />\n'
        '<meta property="og:image:type" content="image/png" />\n<meta property="og:image:width" content="1200" />\n'
        '<meta property="og:image:height" content="630" />\n'
        f'<meta property="og:image:alt" content="{esc(SITE["og_image_alt"])}" />\n{art}'
        '<meta name="twitter:card" content="summary_large_image" />\n'
        f'<meta name="twitter:title" content="{esc(title)}" />\n<meta name="twitter:description" content="{esc(desc)}" />\n'
        f'<meta name="twitter:image" content="{og_img}" />\n'
        f'<meta name="twitter:image:alt" content="{esc(SITE["og_image_alt"])}" />\n'
        f"{ld}"
        f'<meta name="google-adsense-account" content="{CLIENT}" />\n'
        "<!-- STEP 2: Google Funding Choices (CMP) snippet -- paste here -->\n"
        f'<link rel="stylesheet" href="{pre}assets/page.css" />\n</head>\n'
    )


def crumbs_list(site, s):
    r = site.pages[s]
    g = GROUP_BY_ID[r["group"]]
    items = [("Home", "/")]
    if s == g["hub"]:
        items.append((g["name"], None))
    else:
        if site.group_live(g["id"]):
            items.append((g["name"], href(g["hub"])))
        else:
            items.append((g["name"], None))
        items.append((r["title"], None))
    return items


def crumbs_html(items):
    out = []
    for i, (label, link) in enumerate(items):
        last = i == len(items) - 1
        if last:
            out.append(f'<li aria-current="page">{esc(label)}</li>')
        elif link:
            out.append(f'<li><a href="{link}">{esc(label)}</a></li>')
        else:
            out.append(f"<li>{esc(label)}</li>")
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(out)}</ol></nav>'


def breadcrumb_ld(items, slug):
    lst = []
    for i, (label, link) in enumerate(items, 1):
        item = {"@type": "ListItem", "position": i, "name": label}
        if link:
            item["item"] = BASE + ("/" if link == "/" else "/" + link)
        elif i == len(items):
            item["item"] = f"{BASE}/{slug}.html"
        lst.append(item)
    return {"@type": "BreadcrumbList", "itemListElement": lst}


def card_links(site, slugs, cls="cards"):
    cards = "".join(
        f'<a href="{href(x)}"><strong>{esc(site.title(x))}</strong><span>{esc(shorten(site.pages[x]["desc"], 110))}</span></a>'
        for x in slugs)
    return f'<div class="{cls}">{cards}</div>'


def shorten(s, n):
    s = s.strip()
    if len(s) <= n:
        return s
    cut = s[:n].rsplit(" ", 1)[0]
    return cut.rstrip(",;:.") + "..."


def chips_html(r):
    out = []
    for c in r["status"]:
        if c in STATUS_CHIPS:
            out.append(f'<span class="chip chip-{c}">{esc(STATUS_CHIPS[c])}</span>')
    if r.get("summary_only") and "summary-only" not in r["status"]:
        out.append(f'<span class="chip chip-summary-only">{STATUS_CHIPS["summary-only"]}</span>')
    return "".join(out)


def meta_bar(site, s):
    r = site.pages[s]
    g = GROUP_BY_ID[r["group"]]
    bits = []
    if site.group_live(g["id"]):
        bits.append(f'<a class="chip chip-group" href="{href(g["hub"])}">{esc(g["name"])}</a>')
    bits.append(chips_html(r))
    words = site.words.get(s, 0)
    if words:
        bits.append(f'<span class="mb-item">{max(2, math.ceil(words / 200))} min read</span>')
    if r["kind"] in ARTICLE_KINDS:
        bits.append(f'<span class="mb-item byline">By <a href="about.html#author" rel="author">{esc(AUTHOR["name"])}</a></span>')
    bits.append(f'<span class="mb-item">Updated <time datetime="{esc(r["updated"])}">{esc(fmt_day(r["updated"]))}</time></span>')
    if r.get("added") and r["added"] != r["updated"]:
        bits.append(f'<span class="mb-item">Published <time datetime="{esc(r["added"])}">{esc(fmt_day(r["added"]))}</time></span>')
    if s in site.chain_idx:
        bits.append(f'<span class="mb-item"><a href="{href("start-here")}">Step {site.chain_idx[s] + 1} of {len(site.chain)} in the learning path</a></span>')
    return f'<div class="meta-bar">{"".join(b for b in bits if b)}</div>'


def readpath_html(site, s):
    """One compact reading-path block: 'Read first' (prerequisites) and 'Read next' links."""
    r = site.pages[s]
    lines = []
    for label, slugs in (("Read first:", r["_prereqs"]), ("Read next:", r["_next"])):
        if slugs:
            links = " &middot; ".join(f'<a href="{href(x)}">{esc(site.title(x))}</a>' for x in slugs)
            lines.append(f'<p><strong>{label}</strong> {links}</p>')
    if not lines:
        return ""
    return f'<nav class="readpath" aria-label="Reading path">{"".join(lines)}</nav>'


def pathnav_html(site, s):
    prev_s, next_s = site.neighbours(s)
    if not prev_s and not next_s:
        return ""
    p = (f'<a class="pn pn-prev" rel="prev" href="{href(prev_s)}"><span>Previous in path</span><strong>{esc(site.title(prev_s))}</strong></a>'
         if prev_s else '<span class="pn pn-off"></span>')
    n = (f'<a class="pn pn-next" rel="next" href="{href(next_s)}"><span>Next in path</span><strong>{esc(site.title(next_s))}</strong></a>'
         if next_s else '<span class="pn pn-off"></span>')
    return f'<nav class="pathnav" aria-label="Learning path">{p}{n}</nav>'


def related_html(site, s):
    r = site.pages[s]
    if not r["_related"]:
        return ""
    return f'<section class="related" aria-label="Related pages"><h2 class="blk">Related pages</h2>{card_links(site, r["_related"][:3])}</section>'


def hub_list_html(site, s):
    r = site.pages[s]
    if r["kind"] != "hub":
        return ""
    sib = [x for x in site.group_pages(r["group"]) if x != s]
    if not sib:
        return ""
    return f'<section class="hublist" aria-label="In this section"><h2 class="blk">In this section</h2>{card_links(site, sib)}</section>'


def side_list_html(site, s):
    r = site.pages[s]
    g = GROUP_BY_ID[r["group"]]
    if g["path"] >= 99 or not site.group_live(g["id"]):
        return ""
    items = []
    for x in site.group_pages(g["id"]):
        cur = ' aria-current="page" class="cur"' if x == s else ""
        items.append(f'<a href="{href(x)}"{cur}>{esc(site.title(x))}</a>')
    return f'<div class="side-sec"><p class="side-h">In this section</p><nav class="sidelist" aria-label="Section pages">{"".join(items)}</nav></div>'


def ad_eligible(site, s):
    """True when page.js may load Auto ads here (after advertising consent). No manual ad slots exist."""
    r = site.pages[s]
    return bool(r["ads"]) if r["ads"] is not None else r["kind"] in ARTICLE_KINDS


ORG_ID = f"{BASE}/#org"
SITE_ID = f"{BASE}/#website"
PERSON_ID = f"{BASE}/about.html#author"


def person_ref():
    """Reference to the single Person node (the author), defined in full on about.html."""
    return {"@type": "Person", "@id": PERSON_ID, "name": AUTHOR["name"], "url": PERSON_ID}


def person_node():
    n = person_ref()
    n.update({"description": AUTHOR["bio_short"], "knowsAbout": ["3GPP", "6G", "mobile networks"]})
    return n


def org_ref():
    """Reference to the single Organization node, with name/logo inline as a fallback for parsers without @id."""
    return {"@type": "Organization", "@id": ORG_ID, "name": SITE["name"], "url": BASE + "/",
            "logo": {"@type": "ImageObject", "url": BASE + SITE["logo"], "width": 512, "height": 512}}


def org_node():
    n = org_ref()
    n.update({"email": SITE["email"], "description": SITE["tagline"] +
              ". An independent informational site explaining 6G standardization in 3GPP from public material.",
              "sameAs": list(SITE.get("same_as", []))})
    return n


def website_node():
    return {"@type": "WebSite", "@id": SITE_ID, "name": SITE["name"], "alternateName": f"{SITE['name']} - {SITE['tagline']}",
            "url": BASE + "/", "description": SITE["home_desc"], "inLanguage": "en", "publisher": {"@id": ORG_ID},
            "potentialAction": {"@type": "SearchAction",
                                "target": {"@type": "EntryPoint", "urlTemplate": f"{BASE}/search.html?q={{search_term_string}}"},
                                "query-input": "required name=search_term_string"}}


GLOSS_RE = re.compile(r"^\s*[-*]\s+\*\*([^*]+)\*\*\s*[-:\u2013\u2014]+\s*(.+)$")


def strip_md(t):
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    return re.sub(r"[*`_]", "", t).strip()


def glossary_terms(path):
    """[(term, definition, id)] from '- **TERM** - definition' lines; first use of an id only (mirrors build.py)."""
    out, seen = [], set()
    if not os.path.exists(path):
        return out
    for line in read(path).splitlines():
        m = GLOSS_RE.match(line)
        if not m:
            continue
        gid = "g-" + re.sub(r"[^a-z0-9]+", "-", m.group(1).lower()).strip("-")
        if gid == "g-" or gid in seen:
            continue
        seen.add(gid)
        out.append((m.group(1).strip(), strip_md(m.group(2)), gid))
    return out


def page_ld(site, s, crumbs):
    r = site.pages[s]
    url = f"{BASE}/{s}.html"
    g = []
    if r["kind"] in ("hub", "explainer", "guide", "ref"):
        art = {"@type": "TechArticle" if r["kind"] in ("hub", "explainer", "guide") else "Article",
               "@id": url + "#article", "headline": r["title"], "description": r["desc"], "inLanguage": "en",
               "url": url, "datePublished": r["added"], "dateModified": r["updated"],
               "author": person_ref(), "publisher": org_ref(), "mainEntityOfPage": {"@type": "WebPage", "@id": url},
               "image": {"@type": "ImageObject", "url": BASE + SITE["og_image"], "width": 1200, "height": 630},
               "isPartOf": {"@type": "WebSite", "@id": SITE_ID, "name": SITE["name"], "url": BASE + "/"},
               "articleSection": GROUP_BY_ID[r["group"]]["name"]}
        if r["terms"]:
            art["about"] = [{"@type": "Thing", "name": t} for t in r["terms"][:8]]
        if r["sources"]:
            art["citation"] = [f"3GPP {x}" for x in r["sources"][:12]]
        if site.words.get(s):
            art["wordCount"] = site.words[s]
        g.append(art)
    else:
        g.append({"@type": "WebPage", "@id": url, "name": r["title"], "description": r["desc"], "url": url, "inLanguage": "en",
                  "isPartOf": {"@type": "WebSite", "@id": SITE_ID, "name": SITE["name"], "url": BASE + "/"},
                  "publisher": org_ref()})
    if s == "about":
        g.append(org_node())
        g.append(person_node())
    if s == "glossary" and md_ok(r):
        terms = glossary_terms(os.path.join(ROOT, r["md"]))
        if terms:
            g.append({"@type": "DefinedTermSet", "@id": url + "#terms", "name": f"{SITE['name']} 6G and 3GPP glossary",
                      "url": url, "hasDefinedTerm": [
                          {"@type": "DefinedTerm", "name": t, "description": d, "url": f"{url}#{gid}",
                           "inDefinedTermSet": url + "#terms"} for t, d, gid in terms]})
    faq = site.faq.get(s)
    if faq:
        g.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": q["q"], "acceptedAnswer": {"@type": "Answer", "text": q["a"]}} for q in faq]})
    g.append(breadcrumb_ld(crumbs, s))
    return {"@context": "https://schema.org", "@graph": g}


def assemble(site, s, doc_inner, *, md=None, toc_html="", extra_after="", pre=""):
    """Build a full page. doc_inner is the initial #doc content (build.py replaces it when md is set)."""
    r = site.pages[s]
    crumbs = crumbs_list(site, s)
    is_article = r["kind"] in ARTICLE_KINDS
    head = head_html(title=r["seo_title"], desc=r["desc"], keywords=r["keywords"] or ", ".join(r["terms"]),
                     slug=s, noindex=r["noindex"], jsonld=page_ld(site, s, crumbs),
                     og_type="article" if is_article else "website", pre=pre,
                     published=r["added"], modified=r["updated"], author=AUTHOR["name"] if is_article else None)
    has_toc = bool(md) or bool(toc_html)
    toc_nav = f'<nav class="toc" id="toc">{toc_html}</nav>'
    toc_m = (f'<details class="toc-m"><summary>On this page</summary><nav class="toc" id="toc-m">{toc_html}</nav></details>'
             if has_toc else "")
    aside_parts = []
    if has_toc:
        aside_parts.append(f'<div class="side-sec toc-sec"><p class="side-h">On this page</p>{toc_nav}</div>')
    aside_parts.append(side_list_html(site, s))
    aside_inner = "".join(p for p in aside_parts if p)
    aside = f'<aside aria-label="Page sidebar"><div class="side-card">{aside_inner}</div></aside>' if aside_inner.strip() else ""
    layout_cls = "layout" if aside else "layout one"
    page_cfg = {"slug": s, "group": r["group"], "kind": r["kind"], "ads": ad_eligible(site, s)}
    if md:
        page_cfg = {"md": md, **page_cfg}
    body = (
        f'<body data-group="{r["group"]}">\n<a class="skip-link" href="#doc">Skip to content</a>\n'
        f'{topnav_html(site, r["group"], s, pre)}\n'
        f'<div class="{layout_cls}">\n  <main id="main">\n    {crumbs_html(crumbs)}\n    {meta_bar(site, s)}\n'
        f'    {toc_m}\n'
        f'    <article class="doc" id="doc">{doc_inner}</article>\n'
        f'    {extra_after}\n    {hub_list_html(site, s)}\n    {readpath_html(site, s)}\n    {pathnav_html(site, s)}\n'
        f'    {related_html(site, s)}\n  </main>\n  {aside}\n</div>\n\n'
        f'{footer_html(pre)}\n\n{CC_BLOCK}\n\n'
        f'<script>window.PAGE={json.dumps(page_cfg, separators=(",", ":"))};</script>\n'
        f'<script src="{pre}assets/page.js"></script>\n</body>\n</html>\n'
    )
    return head + body


# --------------------------------------------------------------------------
# Generated page bodies
# --------------------------------------------------------------------------
def with_ids(doc_html):
    """Add ids to <h2> in generated markup and return (html, toc)."""
    toc, n = [], [0]

    def rep(m):
        sid = m.group(1) or f"sec-{n[0]}"
        text = re.sub(r"<[^>]+>", "", m.group(2))
        toc.append(f'<a href="#{sid}">{text}</a>')
        n[0] += 1
        return f'<h2 id="{sid}">{m.group(2)}</h2>'

    out = re.sub(r'<h2(?: id="([^"]+)")?>(.*?)</h2>', rep, doc_html, flags=re.S)
    return out, "".join(toc)


def az_letter(t):
    c = t.strip()[:1].upper()
    return c if c.isalpha() else "#"


def spec_key(sp):
    return [int(x) if x.isdigit() else x for x in re.split(r"[.\-]", sp)]


def load_spec_catalogue():
    p = os.path.join(HERE, "spec_catalogue.json")
    if not os.path.exists(p):
        warn("tools/spec_catalogue.json missing - spec lookup will be empty")
        return []
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def spec_pages(site):
    m = {}
    for s in site.indexable():
        r = site.pages[s]
        for sp in list(r["sources"]) + list(r["also"]):
            m.setdefault(sp, [])
            if s not in m[sp]:
                m[sp].append(s)
    return m


def body_topics(site):
    parts = ['<h1>Browse by topic</h1>',
             '<p>Every page on the site, grouped by topic in the order of the learning path. New to 6G? '
             f'Begin with <a href="{href("start-here")}">Start here</a>; looking for something specific? '
             f'Use <a href="{href("a-z-index")}">the A-Z index</a>, <a href="{href("spec-lookup")}">the spec lookup</a> or the search box above.</p>']
    for letter, name, blurb, gids in STAGES:
        live = [g for g in gids if site.group_live(g)]
        if not live:
            continue
        parts.append(f'<h2 id="stage-{letter.lower()}">Stage {letter}: {esc(name)}</h2><p class="stage-blurb">{esc(blurb)}.</p>')
        for g in live:
            grp = GROUP_BY_ID[g]
            pages = [x for x in site.group_pages(g) if site.pages[x]["kind"] != "utility" or g == "reference"]
            lis = "".join(f'<li><a href="{href(x)}">{esc(site.title(x))}</a> <span class="li-desc">{esc(shorten(site.pages[x]["desc"], 130))}</span></li>'
                          for x in pages)
            parts.append(f'<section class="topic-group" id="grp-{g}"><h3><a href="{href(grp["hub"])}">{esc(grp["name"])}</a></h3>'
                         f'<p class="tg-blurb">{esc(grp["blurb"])}</p><ul class="plain">{lis}</ul></section>')
    return "\n".join(parts)


def body_start_here(site):
    stages = []
    for letter, name, blurb, gids in STAGES:
        live = [g for g in gids if site.group_live(g) and g != "start"]
        if not live:
            continue
        rows = []
        for g in live:
            grp = GROUP_BY_ID[g]
            n = len([x for x in site.group_pages(g) if x != grp["hub"]])
            count = f" ({n} more page{'s' if n != 1 else ''})" if n else ""
            rows.append(f'<li><a href="{href(grp["hub"])}"><strong>{esc(grp["name"])}</strong></a> '
                        f'<span class="li-desc">{esc(grp["blurb"])}{count}</span></li>')
        stages.append(f'<section class="stage"><div class="stage-k">Stage {letter}</div><h3>{esc(name)}</h3>'
                      f'<p>{esc(blurb)}.</p><ul class="plain">{"".join(rows)}</ul></section>')
    first = site.chain[1] if len(site.chain) > 1 else None
    cta = f'<p><a class="btn btn-primary" href="{href(first)}">Start with: {esc(site.title(first))}</a></p>' if first else ""
    return (f'<h2 id="path">The learning path in five stages</h2>'
            f'<p>Pages are arranged in one line. Every page has Previous and Next links that follow the stages below, '
            f'so you can read straight through or jump to the stage you need.</p>{cta}'
            f'<div class="stages">{"".join(stages)}</div>'
            f'<h2 id="tools">Finding things later</h2><ul>'
            f'<li><a href="{href("topics")}">Browse by topic</a> lists every page by group.</li>'
            f'<li><a href="{href("a-z-index")}">The A-Z index</a> covers terms and specification numbers.</li>'
            f'<li><a href="{href("spec-lookup")}">Spec lookup</a> maps a 3GPP specification number to its page.</li>'
            f'<li><a href="{href("glossary")}">The glossary</a> explains acronyms in plain words.</li>'
            f'<li><a href="{href("whats-new")}">What\'s new</a> shows recent additions.</li></ul>'
            f'<h2 id="status">How to read the status labels</h2>'
            f'<p>Each page carries small labels. They say whether the material is a study report, a normative '
            f'specification, a service-requirements document or 5G baseline content that 6G is expected to build on. '
            f'Where the supplied 3GPP material cannot confirm something, the page says so.</p>')


def body_az(site):
    entries = {}

    def add(term, slug, kind="term"):
        t = term.strip()
        if not t:
            return
        entries.setdefault((t.lower(), t), set()).add(slug)

    for s in site.indexable():
        r = site.pages[s]
        if GROUP_BY_ID[r["group"]]["path"] >= 99 and r["kind"] == "tool":
            continue
        add(r["title"], s)
        for t in r["terms"]:
            add(t, s)
    letters = {}
    for (low, t), slugs in sorted(entries.items()):
        letters.setdefault(az_letter(t), []).append((t, sorted(slugs)))
    bar = "".join(f'<a href="#az-{"num" if l == "#" else l}">{l}</a>' for l in sorted(letters, key=lambda x: (x == "#", x)))
    out = [f'<h1>A-Z index</h1><p>Terms and topics, each linking to the page that explains it. Specification numbers are at the bottom.</p>'
           f'<nav class="az-bar" aria-label="Jump to letter">{bar}<a href="#az-specs">Specs</a></nav>']
    for l in sorted(letters, key=lambda x: (x == "#", x)):
        lid = "num" if l == "#" else l
        lis = "".join(
            "<li><strong>" + esc(t) + "</strong> &rarr; " +
            ", ".join(f'<a href="{href(x)}">{esc(site.title(x))}</a>' for x in slugs) + "</li>"
            for t, slugs in letters[l])
        out.append(f'<h2 id="az-{lid}">{l}</h2><ul class="az-list">{lis}</ul>')
    sp = spec_pages(site)
    if sp:
        lis = "".join(
            f'<li><strong>{esc(k)}</strong> &rarr; ' + ", ".join(f'<a href="{href(x)}">{esc(site.title(x))}</a>' for x in v) + "</li>"
            for k, v in sorted(sp.items(), key=lambda kv: spec_key(kv[0])))
        out.append(f'<h2 id="az-specs">Specification numbers</h2><ul class="az-list">{lis}</ul>')
    return "\n".join(out)


def body_spec_lookup(site):
    cat = load_spec_catalogue()
    sp = spec_pages(site)
    rows = []
    for c in sorted(cat, key=lambda c: spec_key(c["spec"])):
        pages = sp.get(c["spec"], [])
        if pages:
            cell = ", ".join(f'<a href="{href(x)}">{esc(site.title(x))}</a>' for x in pages)
        else:
            planned = c.get("page")
            if planned and planned in site.pages:
                cell = f'<a href="{href(planned)}">{esc(site.title(planned))}</a>'
            elif planned:
                cell = '<span class="muted">Page planned</span>'
            else:
                cell = '<span class="muted">-</span>'
        title = c.get("title") or ""
        title_cell = esc(title) if title else '<span class="muted">title not given in the supplied summary</span>'
        g = GROUP_BY_ID.get(c.get("group"), {}).get("name", c.get("group", ""))
        hay = " ".join([c["spec"], title, g, " ".join(site.title(x) for x in pages)]).lower()
        rows.append(f'<tr data-s="{esc(hay)}"><td><strong>{esc(c["spec"])}</strong></td><td>{esc(c.get("type", ""))}</td>'
                    f'<td>{title_cell}</td><td>{esc(str(c.get("release", "")))}</td><td>{esc(g)}</td><td>{cell}</td></tr>')
    sp_total = len(cat)
    return (f'<h1>Spec number lookup</h1><p>Type a 3GPP specification number or a word from its title to find the page that explains it. '
            f'{sp_total} specifications are listed. Titles are as given in the supplied summaries; some summaries lack a title.</p>'
            f'<div class="filter-row"><label for="specFilter">Filter</label>'
            f'<input id="specFilter" type="search" placeholder="e.g. 38.133 or charging" autocomplete="off" />'
            f'<span class="muted" id="specCount" aria-live="polite"></span></div>'
            f'<div class="table-wrap"><table class="spec-table"><thead><tr><th>Spec</th><th>Type</th><th>Title</th><th>Release</th>'
            f'<th>Group</th><th>Page(s)</th></tr></thead><tbody id="specBody">{"".join(rows)}</tbody></table></div>'
            f'<noscript><p class="muted">The filter box needs JavaScript; the table itself works without it.</p></noscript>')


def body_whats_new(site):
    pages = [s for s in site.indexable() if GROUP_BY_ID[site.pages[s]["group"]]["path"] < 99 or site.pages[s]["kind"] in ("ref",)]
    by = {}
    for s in sorted(pages, key=lambda x: (site.pages[x]["added"], site.title(x)), reverse=True):
        by.setdefault(fmt_month(site.pages[s]["added"]), []).append(s)
    out = ['<h1>What\'s new</h1><p>Pages are listed by the month they were added, newest first. Updated pages follow.</p>']
    for month, slugs in by.items():
        lis = "".join(f'<li><a href="{href(x)}">{esc(site.title(x))}</a> <span class="li-desc">{esc(shorten(site.pages[x]["desc"], 120))}'
                      f' &middot; added {esc(fmt_day(site.pages[x]["added"]))}</span></li>' for x in slugs)
        out.append(f'<h2>{esc(month)}</h2><ul class="plain">{lis}</ul>')
    upd = [s for s in sorted(pages, key=lambda x: site.pages[x]["updated"], reverse=True)
           if site.pages[s]["updated"] != site.pages[s]["added"]][:15]
    if upd:
        lis = "".join(f'<li><a href="{href(x)}">{esc(site.title(x))}</a> <span class="li-desc">updated {esc(fmt_day(site.pages[x]["updated"]))}</span></li>' for x in upd)
        out.append(f'<h2>Recently updated</h2><ul class="plain">{lis}</ul>')
    return "\n".join(out)


def body_sitemap(site):
    out = ['<h1>Site map</h1><p>All pages in learning-path order.</p>']
    for g in GROUPS:
        if not site.group_live(g["id"]):
            continue
        pages = site.group_pages(g["id"])
        lis = "".join(f'<li><a href="{href(x)}">{esc(site.title(x))}</a></li>' for x in pages)
        out.append(f'<h2>{esc(g["name"])}</h2><ul class="plain">{lis}</ul>')
    out.append('<h2>Policies</h2><ul class="plain"><li><a href="policy.html?doc=privacy">Privacy Policy</a></li>'
               '<li><a href="policy.html?doc=cookie">Cookie Policy</a></li><li><a href="policy.html?doc=terms">Terms &amp; Conditions</a></li></ul>')
    return "\n".join(out)


def body_search(site):
    return ('<h1>Search</h1><p>Search every page by topic, term or specification number. Results come from a static index '
            'in your browser; nothing you type is sent anywhere.</p>'
            '<form class="searchbox" role="search" action="search.html" method="get"><label for="q">Search</label>'
            '<input id="q" name="q" type="search" placeholder="e.g. ambient IoT, 38.133, charging" autocomplete="off" />'
            '<button class="btn btn-primary" type="submit">Search</button></form>'
            '<p class="muted" id="searchStatus" aria-live="polite"></p><ol class="search-results" id="searchResults"></ol>'
            '<noscript><p>Search needs JavaScript. You can use <a href="topics.html">Browse by topic</a> or the '
            '<a href="a-z-index.html">A-Z index</a> instead.</p></noscript>')


def body_articles(site):
    items = [s for s in site.chain if site.pages[s]["kind"] == "explainer"]
    cards = card_links(site, items)
    return (f'<h1>Explainers</h1><p>Plain-language explainers on single topics, in learning-path order. '
            f'For the guided route see <a href="{href("start-here")}">Start here</a>.</p>{cards}')


def body_contact(site):
    return (f'<h1>Contact</h1><p>Questions, corrections and feedback are welcome. Email us at '
            f'<a class="email" href="mailto:{SITE["email"]}">{SITE["email"]}</a>, or use the form below.</p>'
            '<h2>Send a message</h2>'
            '<!-- Netlify Forms: data-netlify makes Netlify capture and email submissions after deploy. -->'
            '<form class="contact-form" name="contact" method="POST" data-netlify="true" netlify-honeypot="bot-field" action="/contact.html?sent=1" id="contactForm">'
            '<input type="hidden" name="form-name" value="contact" />'
            '<p style="display:none;"><label>Do not fill this out: <input name="bot-field" /></label></p>'
            '<label for="cname">Name</label><input id="cname" name="name" type="text" autocomplete="name" required />'
            '<label for="cfrom">Your email</label><input id="cfrom" name="email" type="email" autocomplete="email" required />'
            '<label for="cmsg">Message</label><textarea id="cmsg" name="message" required></textarea>'
            '<button class="btn btn-primary" type="submit">Send message</button>'
            '<div class="ok" id="okMsg" role="status">Thanks, your message has been sent.</div></form>'
            '<p class="muted">We only use your email to reply. See the <a href="policy.html?doc=privacy">Privacy Policy</a>.</p>'
            '<script>if(new URLSearchParams(location.search).get("sent")==="1"){var o=document.getElementById("okMsg");if(o){o.style.display="block";}}</script>')


POLICY_JS = r"""<script>
(function(){
var DOCS={privacy:{file:"privacypolicy.md",title:"Privacy Policy"},cookie:{file:"cookiepolicy.md",title:"Cookie Policy"},terms:{file:"termsandconditions.md",title:"Terms & Conditions"}};
function pe(s){return s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");}
function pi(s){s=pe(s);
 s=s.replace(/\[([^\]]+)\]\(([^)]+)\)/g,'<a href="$2">$1</a>');
 s=s.replace(/`([^`]+)`/g,'<code>$1</code>');
 s=s.replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>');
 s=s.replace(/\*([^*]+)\*/g,'<em>$1</em>');
 s=s.replace(/(^|[\s(])(https?:\/\/[^\s)<]+)/g,'$1<a href="$2" target="_blank" rel="noopener">$2</a>');return s;}
function pm(md){var L=md.replace(/\r\n/g,"\n").split("\n"),o=[],i=0;
 while(i<L.length){var l=L[i];
  if(/^\s*$/.test(l)){i++;continue;}
  if(/^\s*\\?---+\s*$/.test(l.replace(/\\/g,""))){o.push("<hr/>");i++;continue;}
  var h=l.match(/^(#{1,6})\s+(.*)$/);
  if(h){var lv=Math.min(6,h[1].length+1);o.push("<h"+lv+">"+pi(h[2].replace(/\\/g,""))+"</h"+lv+">");i++;continue;}
  if(/^\s*[-*]\s+/.test(l)){var b=[];while(i<L.length&&/^\s*[-*]\s+/.test(L[i])){b.push("<li>"+pi(L[i].replace(/^\s*[-*]\s+/,"").replace(/\\/g,""))+"</li>");i++;}o.push("<ul>"+b.join("")+"</ul>");continue;}
  var b2=[l];i++;
  while(i<L.length&&!/^\s*$/.test(L[i])&&!/^(#{1,6})\s/.test(L[i])&&!/^\s*[-*]\s+/.test(L[i])&&!/^\s*\\?---+\s*$/.test(L[i].replace(/\\/g,""))){b2.push(L[i]);i++;}
  o.push("<p>"+pi(b2.join(" ").replace(/\\(.)/g,"$1"))+"</p>");}
 return o.join("\n");}
var key=(new URLSearchParams(location.search).get("doc")||"privacy").toLowerCase();if(!DOCS[key])key="privacy";
var d=DOCS[key];document.title=d.title+" | telcodex.io";
document.querySelectorAll("#subnav a").forEach(function(a){a.classList.toggle("active",a.getAttribute("href").endsWith("doc="+key));});
var el=document.getElementById("policyDoc");
fetch(d.file,{cache:"no-store"}).then(function(r){if(!r.ok)throw 0;return r.text();}).then(function(t){el.innerHTML=pm(t);}).catch(function(){el.innerHTML='<p class="loading">Could not load this policy. If you opened the file directly, run a local server (python -m http.server 8000).</p>';});
})();
</script>"""


def body_policy(site):
    return ('<h1>Privacy, cookies and terms</h1>'
            '<div class="subnav" id="subnav"><a href="policy.html?doc=privacy">Privacy Policy</a>'
            '<a href="policy.html?doc=cookie">Cookie Policy</a><a href="policy.html?doc=terms">Terms &amp; Conditions</a></div>'
            '<div id="policyDoc" class="policy-doc"><p class="loading">Loading...</p></div>' + POLICY_JS)


def body_hub_default(site, s):
    r = site.pages[s]
    g = GROUP_BY_ID[r["group"]]
    img = "images/learning-path-map.svg"
    pic = ""
    if g["id"] == "start" and os.path.exists(os.path.join(ROOT, img)):
        pic = (f'<figure class="fig"><img src="{img}" alt="Five-stage learning path from basics through system, '
               f'intelligence and operations, specialised features to reference" loading="lazy" decoding="async">'
               f'<figcaption>The learning path at a glance</figcaption></figure>')
    return f'<h1>{esc(r["title"])}</h1><p>{esc(g["blurb"])}</p>{pic}'


# --------------------------------------------------------------------------
# Writers
# --------------------------------------------------------------------------
def write_page(site, s):
    r = site.pages[s]
    if r["handwritten"]:
        return
    if r["redirect_to"]:
        tgt = r["redirect_to"]
        if tgt not in site.pages:
            err(f"{s}: redirect target {tgt} missing")
            return
        write(s + ".html", head_html(title=f"Moved: {site.title(tgt)}", desc=f"This page has moved to {site.title(tgt)}.",
                                      slug=tgt, canonical=f"{BASE}/{tgt}.html", noindex=True)
              .replace("</head>", f'<meta http-equiv="refresh" content="0; url={tgt}.html" />\n</head>')
              + f'<body><p>This page has moved to <a href="{tgt}.html">{esc(site.title(tgt))}</a>.</p></body>\n</html>\n')
        return
    kind = r["kind"]
    if kind == "tool":
        body = {"topics": body_topics, "a-z-index": body_az, "spec-lookup": body_spec_lookup,
                "whats-new": body_whats_new, "site-map": body_sitemap, "search": body_search,
                "articles": body_articles, "contact": body_contact, "policy": body_policy}.get(s)
        if body is None:
            warn(f"{s}: tool page without generator - skipped")
            return
        inner, toc = with_ids(body(site))
        write(s + ".html", assemble(site, s, inner, toc_html=toc))
        return
    extra = ""
    if s == "start-here":
        extra = f'<section class="stagebox">{body_start_here(site)}</section>'
    if md_ok(r):
        write(s + ".html", assemble(site, s, '<div class="loading">Loading...</div>', md=r["md"], extra_after=extra))
    else:  # generated hub without markdown
        inner = body_hub_default(site, s)
        extra_html, toc = with_ids(extra) if extra else ("", "")
        write(s + ".html", assemble(site, s, inner, toc_html=toc, extra_after=extra_html))


def write_404(site):
    pre = "/"
    r = {"seo_title": "Page not found", "desc": "The page you asked for was not found. Use these links to find your way.",
         "keywords": "", "title": "Page not found"}
    head = head_html(title=r["seo_title"], desc=r["desc"], slug="404", noindex=True, pre=pre,
                     jsonld={"@context": "https://schema.org", "@type": "WebPage", "name": "Page not found"})
    hubs = "".join(f'<li><a href="{href(g["hub"], pre)}"><strong>{esc(g["name"])}</strong></a> '
                   f'<span class="li-desc">{esc(g["blurb"])}</span></li>' for g in GROUPS if site.group_live(g["id"]))
    body = (f'<body>\n<a class="skip-link" href="#doc">Skip to content</a>\n{topnav_html(site, "", "", pre)}\n'
            f'<div class="layout one"><main id="main"><article class="doc" id="doc"><h1>Page not found</h1>'
            f'<p>That address does not match a page on {SITE["name"]}. It may have moved. Try the search box above, or start from one of the sections below.</p>'
            f'<p><a class="btn btn-primary" href="{pre}start-here.html">Start here</a> <a class="btn btn-outline" href="{pre}topics.html">Browse by topic</a></p>'
            f'<h2>Sections</h2><ul class="plain">{hubs}</ul></article></main></div>\n{footer_html(pre)}\n\n{CC_BLOCK}\n\n'
            f'<script>window.PAGE={{slug:"404",group:"",kind:"utility",ads:false}};</script>\n<script src="{pre}assets/page.js"></script>\n</body>\n</html>\n')
    write("404.html", head + body)


def search_index(site):
    out = []
    for s in site.indexable():
        r = site.pages[s]
        if s == "search":
            continue
        g = GROUP_BY_ID[r["group"]]
        k = " ".join([r["keywords"], " ".join(r["terms"]), " ".join(r["sources"]), " ".join(r["also"])]).strip()
        out.append({"u": f"{s}.html", "t": r["title"], "g": g["name"], "d": r["desc"], "k": k,
                    "h": site.headings.get(s, []), "w": site.words.get(s, 0)})
    # spec catalogue entries make every spec number findable
    path = os.path.join(ROOT, "assets", "search-index.json")
    write("assets/search-index.json", json.dumps(out, ensure_ascii=False, separators=(",", ":")))
    return path, len(out)


def write_sitemap(site):
    rows = [(f"{BASE}/", max((r["updated"] for r in site.pages.values()), default="2026-12-17"), "weekly", "1.0")]
    for s in site.indexable():
        r = site.pages[s]
        if not r["in_sitemap"]:
            continue
        kind = r["kind"]
        pr = "0.9" if kind == "hub" else "0.8" if kind in ("explainer", "guide", "ref") else "0.5" if kind == "tool" else "0.4"
        rows.append((f"{BASE}/{s}.html", r["updated"], "weekly" if kind in ("hub", "tool") else "monthly", pr))
    # policy.html is noindex (its ?doc= views render client-side), so it is not listed here.
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lm, cf, pr in rows:
        xml.append(f"  <url><loc>{esc(loc)}</loc><lastmod>{lm}</lastmod><changefreq>{cf}</changefreq><priority>{pr}</priority></url>")
    xml.append("</urlset>")
    write("sitemap.xml", "\n".join(xml) + "\n")
    return len(rows)


def first_sentence(t):
    t = re.sub(r"\s+", " ", (t or "").strip())
    m = re.match(r"^(.+?[.!?])(\s|$)", t)
    return m.group(1) if m else t


LLMS_INTRO = ("telcodex.io is an independent informational website that explains 6G standardization in 3GPP in plain "
              "language. It covers the 6G timeline (Release 20 studies and the Release 21 normative work), use cases and "
              "requirements, system architecture, the radio access network, the core network and exposure, AI/ML, "
              "management and automation, energy, security, charging, satellite/NTN, sensing (ISAC), ambient IoT, IMS, "
              "verticals and media.")
LLMS_RULES = ("Content is written from public 3GPP material only (plus ITU-R where 3GPP references it) and is paraphrased; "
              "it does not reproduce specification text. Every page labels its status: normative (in a published "
              "specification), study (technical report, not binding), Stage 1 requirements, or planned/unconfirmed. "
              "telcodex.io is not affiliated with or endorsed by 3GPP. When citing, link the page URL and check the "
              "3GPP specification numbers listed on the page for the authoritative text.")
LLMS_UPKEEP = ("Every page shows an Updated date, and pages are re-checked when new 3GPP specification versions "
               "are published.")


def write_llms(site):
    """llms.txt (curated index, llmstxt.org format) and llms-full.txt (per-page summaries). Deterministic output."""
    ref_slugs = ("glossary", "spec-lookup")
    sup_slugs = ("about", "editorial-policy", "contact")
    idx = set(site.indexable())

    def line(s):
        return f"- [{site.title(s)}]({BASE}/{s}.html): {first_sentence(site.pages[s]['desc'])}"

    groups = []
    for g in GROUPS:
        if g["id"] == "reference" or not site.group_live(g["id"]):
            continue
        members = [s for s in ([g["hub"]] + [x for x in site.group_pages(g["id"]) if x != g["hub"]])
                   if s in idx and s in site.pages]
        if members:
            groups.append((g, members))

    short = [f"# {SITE['name']}", "", f"> {SITE['tagline']}. {LLMS_INTRO}", "", LLMS_RULES, "", LLMS_UPKEEP, "",
             f"Home: {BASE}/  ", f"Author: {AUTHOR['name']} ({AUTHOR['url']})  ", f"Contact: {SITE['email']}", ""]
    for g, members in groups:
        short += [f"## {g['name']}", ""] + [line(s) for s in members] + [""]
    short += ["## Reference", ""] + [line(s) for s in ref_slugs if s in idx] + [""]
    short += ["## Optional", ""] + [line(s) for s in sup_slugs if s in idx]
    short += [f"- [Sitemap]({BASE}/sitemap.xml): XML sitemap of every indexable page with last-modified dates.",
              f"- [Full page summaries]({BASE}/llms-full.txt): every page with its status, update date and section headings.", ""]
    write("llms.txt", "\n".join(short))

    full = [f"# {SITE['name']} - full page index", "", f"> {SITE['tagline']}. {LLMS_INTRO}", "", LLMS_RULES, "",
            LLMS_UPKEEP, "", f"Author: {AUTHOR['name']} ({AUTHOR['url']})", "",
            "Each entry gives the page title, URL, section, status labels, last update and its main section headings. "
            "Read the page itself for the explanation.", ""]
    for g, members in groups + [({"name": "Reference"}, [s for s in ref_slugs if s in idx]),
                                ({"name": "About the site"}, [s for s in sup_slugs if s in idx])]:
        full += [f"## {g['name']}", ""]
        for s in members:
            r = site.pages[s]
            chips = ", ".join(STATUS_CHIPS[c] for c in r["status"] if c in STATUS_CHIPS) or "not labelled"
            heads = [h for h in site.h2.get(s, []) if h.lower() not in ("in short", "where to look in the specifications")]
            full += [f"### {site.title(s)}", "", f"- URL: {BASE}/{s}.html", f"- Section: {GROUP_BY_ID[r['group']]['name']}",
                     f"- Status: {chips}", f"- Updated: {r['updated']}", f"- Summary: {r['desc']}"]
            if r["sources"]:
                full.append(f"- 3GPP specifications covered: {', '.join(r['sources'][:15])}")
            if heads:
                full.append(f"- Main sections: {'; '.join(heads[:3])}")
            if site.faq.get(s):
                full.append("- Questions answered: " + " ".join(q["q"] for q in site.faq[s]))
            full.append("")
    write("llms-full.txt", "\n".join(full))
    return len(short), len(full)


def stamp(text, name, content):
    pat = re.compile(r"<!--SITE:%s-->.*?<!--/SITE:%s-->" % (name, name), re.S)
    new = f"<!--SITE:{name}-->\n{content}\n<!--/SITE:{name}-->"
    if pat.search(text):
        return pat.sub(lambda m: new, text, count=1), True
    return text, False


def home_grid(site):
    parts = []
    stage_links = "".join(
        f'<a class="stage-pill" href="{href(site.hub_of(gids[0]) if site.group_live(gids[0]) else "start-here")}"><span>{letter}</span>{esc(name)}</a>'
        for letter, name, _b, gids in STAGES)
    img = ""
    if os.path.exists(os.path.join(ROOT, "images", "learning-path-map.svg")):
        img = ('<figure class="fig"><img src="images/learning-path-map.svg" alt="Five-stage learning path: basics, system, '
               'intelligence and operations, specialised features, reference" loading="lazy" decoding="async"></figure>')
    parts.append(f'<h3 class="sec">Your learning path</h3><p class="lead">Read in order or jump in: five stages take you from the basics to the specialised features.</p>'
                 f'{img}<div class="stage-strip">{stage_links}</div>')
    cards = []
    for g in GROUPS:
        if g["id"] in ("start", "reference") or not site.group_live(g["id"]):
            continue
        top = [x for x in site.group_pages(g["id"]) if x != g["hub"]][:3]
        lis = "".join(f'<li><a href="{href(x)}">{esc(site.title(x))}</a></li>' for x in top)
        cards.append(f'<div class="tcard"><div class="k">{esc(g["name"])}</div><h4><a href="{href(g["hub"])}">{esc(g["name"])}</a></h4>'
                     f'<p>{esc(g["blurb"])}</p>{f"<ul>{lis}</ul>" if lis else ""}</div>')
    parts.append('<h3 class="sec" style="margin-top:34px;">Browse by topic</h3><div class="cardgrid">' + "".join(cards) + "</div>")
    new = [s for s in sorted(site.indexable(), key=lambda x: (site.pages[x]["added"], site.title(x)), reverse=True)
           if GROUP_BY_ID[site.pages[s]["group"]]["path"] < 99][:6]
    if new:
        parts.append('<h3 class="sec" style="margin-top:34px;">Latest additions</h3><div class="cardgrid">' + "".join(
            f'<a class="tcard" href="{href(x)}"><div class="k">{esc(GROUP_BY_ID[site.pages[x]["group"]]["name"])}</div>'
            f'<h4>{esc(site.title(x))}</h4><p>{esc(shorten(site.pages[x]["desc"], 120))}</p></a>' for x in new) + "</div>")
    tools = [("topics", "Browse by topic", "Every page, grouped."), ("a-z-index", "A-Z index", "Terms and spec numbers."),
             ("spec-lookup", "Spec lookup", "Spec number to page."), ("glossary", "Glossary", "Acronyms in plain words."),
             ("whats-new", "What's new", "Recent additions."), ("site-map", "Site map", "Everything in one list.")]
    parts.append('<h3 class="sec" style="margin-top:34px;">Reference tools</h3><div class="cardgrid">' + "".join(
        f'<a class="tcard" href="{href(s)}"><div class="k">Reference</div><h4>{esc(t)}</h4><p>{esc(d)}</p></a>'
        for s, t, d in tools if s in site.pages) + "</div>")
    return "\n".join(parts)


def home_ld(site):
    hubs = [g["hub"] for g in GROUPS if g["id"] not in ("reference",) and site.group_live(g["id"])]
    page = {"@type": "WebPage", "@id": f"{BASE}/#webpage", "url": BASE + "/", "name": SITE["home_title"],
            "description": SITE["home_desc"], "inLanguage": "en", "isPartOf": {"@id": SITE_ID},
            "about": {"@type": "Thing", "name": "6G standardization in 3GPP"},
            "primaryImageOfPage": {"@type": "ImageObject", "url": BASE + SITE["og_image"], "width": 1200, "height": 630},
            "publisher": {"@id": ORG_ID}, "mainEntity": {"@id": f"{BASE}/#sections"}}
    items = {"@type": "ItemList", "@id": f"{BASE}/#sections", "name": "6G learning path sections",
             "itemListOrder": "https://schema.org/ItemListOrderAscending",
             "itemListElement": [{"@type": "ListItem", "position": i, "name": site.title(h), "url": f"{BASE}/{h}.html"}
                                 for i, h in enumerate(hubs, 1)]}
    return {"@context": "https://schema.org", "@graph": [website_node(), org_node(), page, items]}


HOME_HEAD_RE = re.compile(r'^<!DOCTYPE html>.*?(?=<link rel="stylesheet" href="assets/page.css" />)', re.S)


def stamp_home_head(site, text):
    """Regenerate the <head> meta/JSON-LD of the handwritten index.html (everything before the stylesheet link)."""
    if not HOME_HEAD_RE.search(text):
        return text, False
    h = head_html(title=SITE["home_title"], desc=SITE["home_desc"],
                  keywords="6G, 6G standards, 3GPP, Release 20, Release 21, IMT-2030, 6G architecture, 6G RAN, 6G core, ISAC, NTN",
                  canonical=BASE + "/", og_type="website", jsonld=home_ld(site), full_title=SITE["home_title"] + " | " + SITE["name"])
    h = h.split('<link rel="stylesheet" href="assets/page.css" />')[0]
    h = h.replace('<meta name="robots"', f'<meta name="author" content="{SITE["name"]}" />\n<meta name="robots"', 1)
    return HOME_HEAD_RE.sub(lambda m: h, text, count=1), True


def stamp_handwritten(site):
    for fname, grp, slug in (("index.html", "", "home"),):
        p = os.path.join(ROOT, fname)
        if not os.path.exists(p):
            continue
        text = read(p)
        done = []
        if fname == "index.html":
            text, ok = stamp_home_head(site, text); done.append(ok)
        text, ok = stamp(text, "TOPNAV", topnav_html(site, grp, slug)); done.append(ok)
        text, ok = stamp(text, "FOOTER", footer_html()); done.append(ok)
        text, ok = stamp(text, "CC", CC_BLOCK); done.append(ok)
        if fname == "index.html":
            pat = re.compile(r"<!--HOME-GRID-->.*?<!--/HOME-GRID-->", re.S)
            if pat.search(text):
                text = pat.sub(lambda m: "<!--HOME-GRID-->\n" + home_grid(site) + "\n<!--/HOME-GRID-->", text, count=1)
                done.append(True)
            else:
                done.append(False)
        if not all(done):
            warn(f"{fname}: some SITE markers are missing ({done})")
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


def main():
    print("telcodex.io site generator")
    site = Site()
    n = 0
    for s in list(site.pages):
        write_page(site, s)
        n += 1
    write_404(site)
    stamp_handwritten(site)
    _p, cnt = search_index(site)
    urls = write_sitemap(site)
    llms = write_llms(site)
    print(f"  llms.txt      : {llms[0]} lines, llms-full.txt: {llms[1]} lines")
    print(f"\n  pages written : {n} (+404.html)")
    print(f"  chain length  : {len(site.chain)}")
    print(f"  search index  : {cnt} entries")
    print(f"  sitemap urls  : {urls}")
    print(f"  warnings      : {len(WARNINGS)}   errors: {len(ERRORS)}")
    if ERRORS:
        sys.exit(1)
    print("\nDone. Next: python tools/build.py")


if __name__ == "__main__":
    main()
