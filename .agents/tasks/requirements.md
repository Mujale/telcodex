# Requirements (verbatim copy of the workflow brief)

Authoritative statement of the task. If any plan, IA or summary conflicts with this file, this file wins. Verify work against these words.

## ORIGINAL USER REQUEST (verbatim)

Given that we have all the features from the 3GPP specifications in the folder "C:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards_backend\docStore\docList\20261212", need to create the website for the users to understand the content of 6G.

Update the website with the features mentioned in the fetures.md files.

Create as many webpages as possible for google to accept it for google ads. But strictly ensure that it is reader friendly and the user doesn't get lost in the webpages.

There needs to be a flow for the user to understand the concepts and features coming in 6G.

Group them accordingly for readers benefit.

Remove the ISAC document download.

Have good interconnectivity between the pages for information traversing.

Use best user experience considering the readers come to the site for more information. Intention here is to make them comeback very often and use it as a reference for their work.

Add pictures as many as possible for better explanation and readability.

Create all the artefacts necessary for google ads.

Strictly ensure that the content is only from the 3GPP content, which is the features.md files.

Strictly ensure that there is no company content in it.

Strictly ensure that the pictures you create is not a copy of 3GPP documents pictures.

Strictly ensure that you preserve the copyright and there is no plagiarism.

## DETAILED REQUIREMENTS (verbatim from the orchestrator brief)

You are planning a HEAVY expansion of the static website telcodex.io. Workspace root: c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards . Source corpus (outside the workspace, read via absolute paths): C:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards_backend\docStore\docList\20261212 (subfolders TSG_CT, TSG_RAN, TSG_SA; ~350 files named <specnumber>_features.md; plus changes_*.md and doclist.xls at top level as extra context). The shell behaves like cmd.exe (use `dir /s /b`, not PowerShell cmdlets); re-enumerate with dir /s /b "C:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards_backend\docStore\docList\20261212\*_features.md".

PROJECT RULES (strict):
- Brand always "telcodex.io" (never bare "Telcodex"). Tagline: The 6G Standards & Architecture Codex. Domain https://telcodex.io/ . Contact contact@telcodex.io. AdSense publisher ca-pub-1740697015974190 (verification tag in <head> of every page; ADS_CLIENT in assets/page.js). Keep google04eda253032fa913.html and ads.txt.
- Static site, no server build on Netlify. Content in Markdown; topic pages load root *.md, articles load articles/*.md. After editing any .md run `python tools/build.py` (pre-renders markdown into HTML for SEO). Articles: add articles/<slug>.md, add manifest entry in tools/articles.py, run `python tools/articles.py` then `python tools/build.py`. New pages must also be added to index.html grid and sitemap.xml.
- Font Arial/Helvetica; light surface on light-gray page; blue #2563eb -> purple #7c3aed accents; dark mode via prefers-color-scheme; header title text white; mobile responsive; content fills column width.
- USE_GOOGLE_CMP stays false. Consent banner stays. Do not claim legal compliance.
- No boilerplate "source/scope" footers in articles.
- Do not git commit or push.

USER REQUIREMENTS:
1. Source content ONLY from the 3GPP *_features.md files. No company/vendor/operator content whatsoever (no Ericsson or any company names, no internal material, no proprietary text). Paraphrase everything; NEVER copy sentences verbatim from the sources (copyright/plagiarism); spec numbers and defined terms (AMF, gNB, etc.) are fine. Flag status honestly: normative vs under study vs planned; if something can't be confirmed from the source files, say so. Do not invent facts beyond the source files.
2. Update the site with the features described in the features.md files. First analyse/catalogue the whole corpus (spec number, title/topic, key features, release/status), e.g. build a working index file under tools/ or .agents/ (not published), then cluster by topic (e.g. 6G study/standardization, radio/air interface, RAN architecture, core/service-based architecture, security & privacy, network management/automation/AI, NTN/satellite, sensing/ISAC, positioning, IoT/ambient IoT, charging, codecs/media/multimedia/XR, mission-critical/public safety, vertical/industry (rail, etc.), UE/devices, testing, etc. — let the actual corpus drive the grouping).
3. Create as MANY pages as is reasonable to satisfy Google AdSense "sufficient original content" review (target dozens of substantive pages: topic hub pages per group plus one detailed page/article per significant feature or spec family, each with unique, useful, original explanatory prose of ~600+ words where the source supports it; avoid thin/duplicate pages), BUT stay strictly reader-friendly: users must never get lost.
4. Provide a clear learning flow: a "Start here / Learning path" page ordering concepts from basics (what is 6G, timeline) -> architecture -> RAN -> core -> management/AI -> specialised features -> reference. Each page gets a "Previous / Next in path" navigation, breadcrumbs (Home > Group > Page), a "You are here" indication, a table of contents (existing TOC), related-topics links, and "Prerequisites / Next steps" boxes. Group pages into clearly named sections on index.html and in a site-wide nav (consider a dropdown/mega menu or a "Browse by topic" index page, plus a site map HTML page) — keep nav compact and mobile friendly.
5. Strong interconnectivity: in-text cross-links between related pages, glossary links for key terms (extend glossary.md substantially with terms from the corpus), "Related pages" blocks, and a global A-Z index page of all features/specs.
6. Return-visit/reference UX: add client-side search (static JSON index generated by a python tool, searched in assets/page.js, no external services), a spec-number lookup/reference table page (spec number -> topic page), "Recently added / What's new" page, a printable-friendly CSS, a "back to top" button, reading-time estimate, and last-updated date on pages. Keep everything static, accessible (semantic HTML, alt text, focus states, skip link) and fast.
7. Images: add as many helpful pictures as feasible, ALL as ORIGINAL SVG diagrams authored by us in the site's colour theme (files under images/), at least one or more per page where useful (architecture block diagrams, flows, timelines, comparison charts, concept illustrations). They must NOT copy or trace 3GPP figures; simplified original conceptual illustrations. Each with descriptive alt text and <title>/<desc>. SVGs must work in dark mode and light (neutral backgrounds/fills readable on both, or dark variants). Embed with markdown images using the existing renderer's conventions.
8. REMOVE the ISAC PDF download: delete ISAC_6G.pdf, remove any link/button to it from isac.html/ISAC_6G_Analysis.md and anywhere else, remove tools/make_isac_pdf.py and any mention of make_isac_pdf in docs/rules/steering (grep thoroughly, incl. .kiro/), and remove it from sitemap if listed. The ISAC content itself stays.
9. AdSense artefacts: verify/refresh robots.txt, sitemap.xml (all new pages with lastmod), ads.txt, privacy policy, cookie policy, terms (update md to mention the added content and ad/cookie use; template-level, no claim of legal compliance), about page (who/what/why, editorial & sourcing policy: 3GPP public material, paraphrased, independent, not affiliated with 3GPP; trademark/copyright notice that 3GPP is a trademark of its organizational partners and the site is not endorsed by them), contact page, a dedicated "Editorial policy & disclaimer" page, 404.html (links to hub pages), a _headers/netlify.toml only if useful and safe, per-page unique <title>, meta description, canonical URL, Open Graph/Twitter tags, JSON-LD (WebSite, BreadcrumbList, Article) where sensible, favicon links, consistent footer linking About, Contact, Privacy, Cookies, Terms, Editorial policy, Sitemap. Ad slots (if the engine has them) must not outnumber content, not be misleading, and pages need substantial content above ads. Add tools/ADSENSE_CHECKLIST.md (not in sitemap) stating technical readiness only.
10. Originality QA: automated script under tools/ detecting any 8+ word verbatim runs shared between each generated page and the source *_features.md files, rewrite flagged passages; grep pages and images for company names (Ericsson, Nokia, Huawei, Qualcomm, Samsung, ZTE, Vodafone, etc.; source files may list companies as proposers; do NOT carry those over). Confirm no 3GPP figures/images embedded or hotlinked.
11. Update the steering/rules doc under .kiro/ (if any) to reflect new page list and removal of ISAC PDF tooling (small edit).

## Planning-step job statement (verbatim)

YOUR JOB (planning only, write NO site code): (1) FIRST read the existing site: tools/build.py, tools/articles.py, assets/page.js, assets/page.css, index.html, articles.html, features.html, one article page, root *.md topic files, sitemap.xml, glossary.md, and .kiro/ contents. (2) Catalogue the whole corpus: read every *_features.md (delegate nothing; be systematic, e.g. read in batches) and write a working catalogue to .agents/tasks/catalogue.md (spec number, title/topic, key features, release/status as stated in the source, proposed group). (3) Design the information architecture and write it to .agents/tasks/ia.md: groups (let the corpus drive them), for each group a hub page slug plus detail page slugs (target dozens; avoid thin/duplicate pages), which spec files feed each page, learning-path order (basics -> architecture -> RAN -> core -> management/AI -> specialised -> reference), prev/next chain, prerequisites/next steps, planned SVG list per page (filenames under images/), glossary terms to add, and the generator design (extend tools/articles.py or add a new tools/ script, manifest schema including group, order, prereqs, sources, updated date, so breadcrumbs/prev-next/search index/A-Z/spec lookup/what's-new/sitemap page are generated). IMPORTANT: partition ALL groups into exactly THREE batches named BATCH-1, BATCH-2, BATCH-3 of roughly equal page counts, clearly labelled in ia.md, because three sequential content coders will each build one batch. Also define a common page front-matter/manifest convention and the SVG style rules (theme colours, dark-mode-safe) so all coders stay consistent. (4) Also save a verbatim copy of the ORIGINAL USER REQUEST and DETAILED REQUIREMENTS to .agents/tasks/requirements.md so later steps can read it. Honest status flagging is mandatory: for anything that cannot be confirmed from the sources, plan to say so.

Final message of the planning step must state the paths of catalogue.md, ia.md and requirements.md and the page count per batch. If the fix loop is kept after restructuring it must still write/read .agents/tasks/review.json with jsonPath verdict value APPROVED (reviewer last), or be replaced wholesale with a consistent condition/writer pair.
