# content-3 notes (BATCH-3)

## Delivered (33 pages)

- ntn (6): ntn-3gpp (hub), tn-ntn-integration, ntn-radio-requirements, gnss-resilient-ntn, satellite-service-scenarios, satellite-voice-security-charging
- sensing (6): isac (hub), isac-explained, isac-service-requirements, isac-architecture, isac-security-privacy-charging, positioning-and-location
- iot (5): ambient-iot (hub), aiot-architecture, aiot-radio-study, aiot-security-and-data, small-data-and-personal-iot
- voice (5): ims-voice-messaging (hub), ims-architecture-and-security, ims-restoration, mmtel-and-media-handling, sms-and-messaging
- verticals (6): verticals (hub), mission-critical-services, v2x-services, prose-and-relays, uas-and-drones, seal-and-application-enablement
- media (5): media-and-xr (hub), 5g-media-streaming, real-time-communication, xr-and-immersive-media, avatars-and-codecs

Files: `content/<slug>.md` x33 (700-1050 words each by a rough token count), `tools/manifest/batch3.py` (rewritten with helper `P(...)` like batch 2), `tools/diagrams_b3.py` (82 new original SVGs on the generic layouts of `diagrams_b1`; the six `path-<group>.svg` strips already existed from the core step), glossary append (65 terms under "NTN, sensing, IoT, voice, verticals and media terms").

## Rework audit (old md deleted)

Replaced and deleted: `ISAC_6G_Analysis.md`, `articles/ntn-3gpp.md`, `articles/tn-ntn-integration.md`, `articles/isac-explained.md`, `articles/ambient-iot.md`. The five manifest records now point to `content/<slug>.md`. `tn-ntn-integration` moved from order 20 to 10 as the plan says. Nothing links to `ISAC_6G_Analysis.md` any more, and a repo grep for `ISAC_6G`, `make_isac_pdf` and `downloadable` finds nothing in html, md and content (hits remain only in `.agents/` and in the non-site working file `ad_supported_website_policies.md`). `sub-thz-6g.html` is a noindex meta-refresh stub to `spectrum-bands-and-coexistence.html` (checked: robots noindex, canonical and refresh present).

I did not re-read the old five md files, so I cannot list line by line what was dropped. The new pages were written from the sources only. Claims that I deliberately did not carry over because the supplied sources do not support them:
- convergence of sensing with sub-THz, AI or digital twins (isac hub says the sources do not link them);
- "first normative release of ambient IoT is Release 19" (ambient-iot page says the supplied sources do not give this; the Release 20 documents call 23.369 the Release 19 baseline only in the study references);
- release history, orbit physics and multi-connectivity "Release 19" claims for NTN (tn-ntn-integration says so explicitly).

## Honesty choices

- Every page has a `> **Status:**` blockquote separating normative (Release 20 TS), stage 1 documents stamped Release 21 (22.137, 22.173, 22.179, 22.228, 22.280), studies (TR) and 6G study statements (TR 22.870, TR 38.914).
- TS 24.283 (MCLoc): the summary starts with a cover note saying the text has not been approved and shall not be implemented. The positioning page says so and calls it provisional. The title is "Mission Critical Location Management", so the page also lists it as an `also` source of mission-critical-services.
- TR 26.804 and TR 23.947 say they are not to be implemented; the pages say so.
- Thin summaries are flagged on the page: 26.132, 26.858, 23.700-35, 23.949, 29.559, 29.541 (title not captured), 29.542 (only the title), 23.540 and 24.247 (titles not captured, roles described from content), 22.228, 29.506, 24.283.
- No numbers beyond those in the sources (band edges and ranges, KPI table values, delay figures, counts of key issues, solutions and use cases).
- Specific 6G statements are limited to TR 38.914 and TR 22.870 as read: NTN scenario (VLEO to GSO, transparent or regenerative), NTN requirement area (harmonised TN/NTN design, GNSS-free operation), sensing requirement (passive objects, common framework), no overlap between 6G massive IoT and ambient IoT, LTE V2X and NR sidelink reused as is, UAV and mission-critical areas, immersive communication (19 use cases, composite requirement).
- The 6G radio study positioning accuracy table values were not available in my extract, so the positioning page does not quote numbers.

## Spec coverage (A-Z / spec lookup completeness)

- Corpus has 304 `*_features.md` files for 259 distinct spec numbers (multi-part files such as 38.133 collapse onto one spec number).
- `.agents/tasks/cov3.py`: all 259 are a `sources` or `also` entry of at least one page. Unmapped specs: none. Specs listed on pages but not in the corpus: none.
- All 85 catalogue rows assigned to batch 3 are on their planned page.
- Extra `also` mappings added so cross-batch specs have a second home: 38.914 (ntn hub, gnss, isac, isac-service-requirements, aiot-radio-study, uas, verticals, positioning), 22.870 (media pages), 38.133 (positioning, tn-ntn), 28.893 and 28.894 (sensing and satellite charging pages), 33.210, 23.527, 23.947, 24.283, 26.941, 26.966, 26.940, 29.541, 29.542, 22.137, 22.887.

## Commands run and results (2026-12-17)

1. `python tools/diagrams.py` -> 254 written, 0 failed (172 earlier + 82 new).
2. `.agents/tasks/fitcheck3.py` (box text overflow check on diagrams_b3) -> 0 overflow boxes, 0 images referenced by the 33 pages missing. The check is code-only; I did not open the SVGs in a browser, so dark-mode look and rendering are unverified.
3. `python tools/make_all.py --quick` -> site.py wrote 109 pages (+404), chain length 94, 107 search entries, 110 sitemap urls, 0 warnings, 0 errors (the BATCH-3 slug warnings from the previous step are gone); build.py prerendered every md page; check_links 112 html files, 0 problems.
4. `python tools/make_all.py` (full) -> same results, with `check_links.py --strict` passing (0 problems); `check_originality.py` is not present yet and was skipped (qa step).
5. `.agents/tasks/cov3.py`: 33 pages with desc 140-160, seo_title 25-58, terms 3-12, related 3-6 (six desc strings were lengthened after the first run); all spec coverage lines above.
6. `.agents/tasks/imgs3.py`: every page has a Status callout and 2-3 figures with alt text and captions; each page has at least 3 glossary links (`link3.py` inserted first-mention links to existing and new glossary ids, max 6 per page).
7. `.agents/tasks/orig3m.py 8` (merged 8-word runs against the sources of each page plus 22.870 and 38.914): first run flagged 19 pages; after rewriting (and a last wording change on the TS 29.542 title in the small-data page) a final run reports 0 runs of 8 or more words; strict link check and build re-run afterwards, 0 problems.
8. `.agents/tasks/comp3.py` (company names, "Telcodex", PDF wording): 0 hits.

Not verified: in-browser rendering of the new SVGs and pages, dark mode, mobile layout, and the originality and company scripts of the qa step (they do not exist yet; my own scripts were used). Nothing was committed or pushed, per the instruction.

## Pointers for later steps

- Scratch files in `.agents/tasks/`: `dig3.py`, `dig3b.py`, `grep3.py`, `facts3/`, `paths3.txt`, `gloss3.py`, `link3.py`, `imgs3.py`, `cov3.py`, `orig3.py`, `orig3m.py`, `comp3.py`, `fitcheck3.py`, `mk3.txt`, `mkfull3.txt`, `strict3.txt`.
- Pre-existing glossary entries that remain unsupported (Sub-THz, FR3, RIS, Tbps and similar) were not touched (append-only rule); qa/fix should handle them.
- `articles/` is now empty; `articles.html` is generated from the manifest.
- Glossary links in the pages were inserted by script (first mention per term, outside headings, status lines and tables); qa may want to spot-check a few for sense.
