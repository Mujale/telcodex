# Fix notes: iteration 1 (cross-batch integration verification)

`.agents/tasks/review.json` did not exist, so this is iteration 1. I made no site changes. Every check below passed, or the flagged items turned out to be by design (explained under each check).

## Commands run and results

| Command | Result |
|---|---|
| `python tools/make_all.py` (diagrams -> site -> build -> link checks) | diagrams: 254 written, 0 failed. site: 109 pages written (+404.html), chain length 94, search index 107 entries, sitemap 110 urls, 0 warnings, 0 errors. build.py: every md-backed page prerendered (static pages and the `sub-thz-6g` redirect stub correctly skipped). `check_links` (strict): 112 html files, 0 problems. `link_check`: 111 pages, 15357 references, 260 svg, 0 problems |
| `python tools/originality_check.py` | 304 source files vs 213 site texts, N=8: 0 files with verbatim runs |
| `python tools/company_check.py` (company names, plus embedded, hotlinked or data: images, plus raster files in images/) | 479 text files scanned, 0 findings, exit 0 |

## Ad-hoc structural checks
These were temporary scripts that used the `tools/site.py` `Site` model and the generated HTML. I deleted them after use.

- **Every planned page exists:** all 109 manifest pages have a `<slug>.html`. Slugs are consistent, with no missing HTML.
- **Prev/next chain:** I walked all 94 chain pages. Each `.pathnav` links to the correct previous and next page. No breaks.
- **Learning path:** `start-here` covers the five stages and links the group hubs (by design in ia.md section 2). Every page is then reachable along the chain. The `topics` page lists every page per stage.
- **Hubs:** every group hub's "In this section" list contains every page in its group. No missing children.
  - The reference group's "hub" is `topics`, which is a tool page. Its Stage E section lists all the reference and support pages.
- **index.html:** every group in path order has a card and hub link. Per ia.md 5.7 each card shows the hub plus 3 top pages, not every page, so pages missing from the home grid are expected.
- **sitemap.xml:** every indexable page is listed.
  - `policy` is listed through its three `?doc=` URLs.
  - It does not list `404`, `sub-thz-6g` (noindex redirect stub) or the Google verification file. This is correct.
- **Glossary:** 205 term entries, no duplicate terms.
- **ISAC PDF:** fully removed.
  - No `.pdf` files exist in the tree.
  - Outside `.agents/` and `tools/`, a grep for `ISAC_6G.pdf|make_isac_pdf|\.pdf\b|downloadable` finds nothing.
  - `.kiro/steering/project.md` mentions PDFs only to say "There is no ISAC PDF or PDF tooling".
- **3GPP images:** there are no `<img>` or markdown images with http(s) sources, and nothing hotlinked to 3gpp. Every image in `images/` is a generated SVG (company_check also confirms this).
- **Thin pages:** every hub, explainer and guide page has at least 450 words. The only pages under 450 words are support pages: `about.md` (about 300) and `editorial-policy.md` (about 310). That is acceptable for support pages.
- **AdSense artefacts:**
  - `ads.txt` has the publisher line.
  - `USE_GOOGLE_CMP = false` is unchanged.

## Changes made
None. No problems were found that needed fixing.

Cleanup is not confirmed. The local shell was running commands with long delays, and I queued a delete for the temporary root files. If any of them are still there, delete them. None of them are linked or listed in the sitemap:
- scripts: `_tmp_verify.py`, `_tmp_verify2.py`
- logs: `.agents_make.log`, `.chk1-5.log`, `.verify.log`, `verify2.log`, `v2err.log`, `v_err.log`, `.v_err.log`

Do not add them to git.
