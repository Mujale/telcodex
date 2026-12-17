# Engine notes (step: engine)

## What was built

| File | Role |
|---|---|
| `tools/manifest/__init__.py` | `SITE`, `GROUPS` (16 groups + reference, path order from ia.md section 2), `STAGES`, nav layout (`NAV_MAIN/NAV_SPECIAL/NAV_MORE`), `STATUS_CHIPS`, `DEFAULTS`, `load_pages()` |
| `tools/manifest/batch1.py` / `batch2.py` / `batch3.py` | one `PAGES` list per content batch. Currently they hold only the migrated pages. Each coder appends to their own file. |
| `tools/manifest/refpages.py` | reference pages: topics, a-z-index, spec-lookup, glossary, whats-new, site-map, search, articles, editorial-policy, about, contact, policy |
| `tools/site.py` | the generator: writes every page shell, the tool pages, 404.html, redirect stubs, `assets/search-index.json` and `sitemap.xml`, and fills `index.html` between the markers |
| `tools/build.py` | prerenders the markdown into `#doc` and both TOCs (`#toc`, `#toc-m`). It now also renders figures and glossary ids. |
| `tools/svgkit.py`, `tools/diagrams.py`, `tools/diagrams_core.py`, `tools/diagrams_b1.py`/`b2`/`b3` | SVG primitives and the registry. Core writes `learning-path-map.svg` and 17 `path-<group>.svg` strips. |
| `tools/check_links.py` | checks internal links and glossary anchors, one H1 per page, img alt, unique title and description. `--strict` also requires every catalogue spec to be covered and exits 1 on any problem. |
| `tools/make_all.py` | runs diagrams, site, build, then check_links (non-strict with `--quick`). The full run adds `check_links --strict` and `check_originality.py` (skipped while it doesn't exist). |
| `tools/articles.py` | compatibility wrapper that just runs `site.py` |
| `tools/spec_catalogue.json` | 259 rows: spec, type, title, version, date, release, tsg, group, planned page, batch, thin flag. No corpus prose. |
| `assets/page.js` | existing functions kept, plus: figure rendering, `g-` ids on `**Term**` list items, dual TOC, nav dropdown close (outside click / Esc), active group, client-side search (topbar suggestions plus `search.html`), spec filter, back-to-top. Consent code is unchanged and `USE_GOOGLE_CMP = false`. |
| `assets/page.css` | new block appended under "SITE ENGINE": skip link, focus-visible, dropdown and mobile nav, crumbs, meta bar and chips, pathbox, next steps, prev/next, sidebar section list, mobile TOC, figures, tool pages, footer note, back-to-top, reduced motion, print. The PDF `.dl-btn`/`.dl-note` styles were removed. |
| `content/about.md`, `content/editorial-policy.md` | new about page (replaces the handwritten one) and an initial editorial policy. The adsense step may extend both. |

### What every generated page has

- **Head:** unique `<title>` (`seo_title | telcodex.io`), meta description, keywords, robots, canonical, favicon links, OG and Twitter tags, JSON-LD `@graph`, the AdSense script tag and the STEP 2 CMP comment.
  - JSON-LD is Article + BreadcrumbList on content pages, and WebPage + BreadcrumbList on tool and utility pages.
  - `index.html` has WebSite (with SearchAction) + Organization.
- **Top of the page:**
  - Skip link.
  - Top bar with a search box.
  - White-text header showing "telcodex.io" and the tagline, as a `span` so each page keeps one H1.
  - Main nav: desktop row with dropdowns (Specialised, More, Reference). Below 1100px it collapses into a "Browse by topic" sheet grouped by stage.
  - Breadcrumbs `Home > Group > Page`.
- **You are here:** the current group's nav item gets `.active`, and the page link gets `aria-current="page"`.
- **Meta bar:** group chip, status chips, N min read (words/200, minimum 2), "Updated Month YYYY" and "Step i of N in the learning path".
- **Learning-path blocks:**
  - "Before you read" box (prereqs).
  - Mobile "On this page" TOC.
  - The article itself.
  - Hub-only "In this section" cards.
  - "Where to go next" cards.
  - Previous/Next in path.
  - "Related pages".
- **Sidebar:** TOC, "In this section" list with the current page highlighted, and one rail ad.
- **Footer:**
  - Links: Start here, Topics, A-Z, Spec lookup, Glossary, What's new, About, Editorial policy, Contact, Privacy, Cookies, Terms, Site map.
  - Cookie settings and Do Not Sell buttons.
  - Trademark/independence line.
- **Consent:** banner and modal unchanged.
- **Ads:** at most 2 slots per page (inline after all content, plus the rail). Never inside `#doc`. Only on hub/explainer/guide/ref pages with 450 or more words, or when `ads: True` is set. Tool pages never get ads.

### Chain and defaults

The chain is sorted by `GROUPS.path` and then `order`. Only kinds hub, explainer and guide are in the chain; reference pages are not. Defaults when a field is omitted:

- `prereqs` = group hub + chain-previous.
- `next` = chain-next + related.
- `related` is padded with group siblings up to 3.

### Placeholder safety

- A page whose `md` file does not exist is skipped with `WARN <slug>: markdown ... not found - page skipped (placeholder-safe)`.
- A group hub is generated only if the group has at least one live page. The hub's md is optional: without one, it shows the group blurb plus the auto "In this section" list.
- Nav, home grid, topics, sitemap and search only list live pages, so nothing links to a missing page.
- `related`/`prereqs`/`next` entries that point at unknown slugs are dropped with a warning. With `--strict` they become errors.

### Other changes made in this step

- `ISAC_6G.pdf` and `tools/make_isac_pdf.py` were deleted.
- PDF wording was removed from `isac.html` (now regenerated from `ISAC_6G_Analysis.md`), `features.html` (regenerated), the `index.html` ISAC card, `articles/isac-explained.md`, `termsandconditions.md` (rewritten, brand now telcodex.io) and `.kiro/steering/project.md` (the PDF line is replaced by a generator note; the adsense step still owns the fuller steering update).
- The grep for `ISAC_6G.pdf|make_isac_pdf|downloadable` across html/md/py/js/css and the steering file finds nothing.
- `sub-thz-6g.html` is now a noindex meta-refresh stub pointing to `spectrum-bands-and-coexistence.html`. That page is temporarily rendered from `articles/sub-thz-6g.md` until BATCH-1 writes `content/spectrum-bands-and-coexistence.md`; then change its `md` to that path (or delete the key).
- `index.html`:
  - the hero is now the page's H1;
  - added CTAs (Start the learning path / Browse all topics) and a search form;
  - removed the "Dec 2028" freeze pill, which isn't confirmed by the sources;
  - the cards are generated between `<!--HOME-GRID-->` markers: learning path, browse by topic, latest additions and reference tools;
  - one inline ad slot stays below them;
  - the topnav, footer and consent block are stamped between `<!--SITE:...-->` markers.
- `contact.html` and `policy.html` are now generated (kind `tool`) with the shared shell. The Netlify form (`name="contact"`, honeypot) and the `?doc=` policy loader are kept.

## Verification run (2026-12-17)

1. `python tools/diagrams.py` wrote 18 diagrams with 0 failures.
2. `python tools/make_all.py --quick`:
   - site.py wrote 33 pages + 404.html, with a chain of 20, 31 search entries, 34 sitemap URLs (all with `<lastmod>`), 0 warnings and 0 errors. It noted that groups energy, security, charging, voice, verticals and media have no content yet, so their hubs were not generated.
   - build.py prerendered all 19 markdown pages.
   - check_links reported 36 html files and 0 problems.
3. `node --check assets/page.js` passed.
4. HTTP smoke test with `python .agents/tasks/smoke.py`. It starts `http.server` on port 8000 inside the script because the agent shell blocks background servers; run it as is.
   - These all returned 200 with crumbs, JSON-LD, AdSense tag, consent banner and canonical: `/`, `start-here.html`, `topics.html`, `a-z-index.html`, `whats-new.html`, `site-map.html`, `search.html?q=ambient`, `ran.html`, `ntn-3gpp.html`, `isac.html`, `glossary.html`, `contact.html`, `policy.html?doc=terms`, `about.html` and `editorial-policy.html`.
   - The md-backed pages among them also show `<!-- prerendered -->`, and the learning-path pages show prev/next.
   - `spec-lookup.html` returned 200 with 259 table rows.
   - `sub-thz-6g.html` returned the redirect stub.
   - `assets/search-index.json`, `sitemap.xml`, the SVG and the `.md` fetch all returned 200.
   - An unknown URL returned 404. Netlify serves `404.html` for that automatically; the local server does not.
5. Placeholder test: a temporary manifest entry `nf-service-apis` with no md was skipped with the warning above and not linked anywhere. The test file was deleted afterwards.

Not verified here:
- In-browser rendering: dark mode, the 375px layout, the dropdown and search interaction. The CSS uses only the existing variables, so dark mode follows `prefers-color-scheme`, but nobody has looked at it in a browser.
- AdSense and consent behaviour live.

## How content coders add a page

1. **Markdown:** write `content/<slug>.md`. Reworked existing pages keep their current md path, which is set in the manifest `md` field.
   - Start with `# <Title>`; it is the only H1 and should match the manifest `title`.
   - Then the intro, a `> **Status:** ...` blockquote, 4-8 `##` sections (the TOC is built from `##`), `## In short` and `## Where to look in the specifications`.
   - No footer, source or copyright boilerplate.
2. **Manifest entry:** append a dict to your own `tools/manifest/batchN.py`.
   - Required: `slug`, `title`, `seo_title` (25-58 chars, without the brand), `desc` (140-160 chars, unique), `group` (a GROUPS id), `kind` (`hub` with `order: 0`, otherwise `guide` or `explainer`), `order` (steps of 10), `sources`, `status` (chips from ia.md section 1), `related` (3-6 slugs), `terms` (3-12), `added`, `updated` (ISO dates from `python -c "import datetime;print(datetime.date.today())"`).
   - Optional: `keywords`, `also`, `prereqs`, `next` (omit both to get the chain defaults), `images`, `md` (defaults to `content/<slug>.md`), `summary_only`, `ads` (default: automatic), `noindex`, `in_sitemap`, `redirect_to`.
   - Group hubs: add a `kind: "hub"` record whose slug equals the group's `hub` in `GROUPS` (e.g. `foundations`, `ai-and-analytics`, `security`). Without a record, a placeholder hub is synthesised.
   - `start-here`: add a record with `group: "start"` and `md: "content/start-here.md"`. The generated stage list and "how to read labels" block are appended after the md automatically.
3. **Images:**
   - Add a function to `tools/diagrams_bN.py` using `from svgkit import canvas`.
   - Register it: `DIAGRAMS = {"<slug>-<noun>.svg": fn}`. Each canvas needs a title and desc, size 960 x 300-520.
   - Run `python tools/diagrams.py`.
   - Embed on its own line: `![One-sentence alt text, 80-200 chars](images/<slug>-<noun>.svg "Short caption")`. That becomes `<figure class="fig">` with a lazy image and a caption. Inline images inside a paragraph still render as a plain `<img>`.
   - Hubs may embed `images/path-<group>.svg`, which is already generated.
4. **Glossary:**
   - Add lines to `glossary.md` in the right section: `- **TERM** - definition`. Each one gets the anchor `glossary.html#g-<slug>`, where slug = lowercase with non-alphanumerics turned into `-` (e.g. `**AMF**` gives `#g-amf` and `**ISAC**` gives `#g-isac`).
   - Link from pages with `[AMF](glossary.html#g-amf)`.
   - Only the first list item with a given term gets the id, so avoid duplicates.
5. **Cross-links:** use `[text](<slug>.html)`. Linking to a later-batch slug is fine. In non-strict runs it is only reported; it must resolve by the qa step.
6. **Commands:** run `python tools/make_all.py --quick` (diagrams, site, build, link check). Before handing off, run `python tools/make_all.py` (adds the strict link check and originality). To preview, run `python -m http.server 8000` and open `http://localhost:8000/`, or run `python .agents/tasks/smoke.py`.
7. **Do not:**
   - hand-edit generated `*.html`;
   - remove the `<!--SITE:...-->` / `<!--HOME-GRID-->` markers in `index.html`;
   - change `USE_GOOGLE_CMP`.

## Known follow-ups for later steps

- `ISAC_6G_Analysis.md` still contains a markdown table of contents with `#1-overview...` anchors that don't resolve. BATCH-3 moves it to `content/isac.md` and should drop that TOC.
- `check_originality.py` and `check_companies.py` don't exist yet; they belong to the qa step. `make_all.py` skips missing scripts.
- The strict spec-coverage check will fail until all three batches add their `sources`. That is expected.
- The adsense step: `robots.txt` is unchanged (Allow all + Sitemap). Add `tools/ADSENSE_CHECKLIST.md`, extend the editorial policy if needed, review privacy/cookie text, and do the steering-file page list.
