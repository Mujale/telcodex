# AdSense step notes

## Done
- ISAC PDF removal: `ISAC_6G.pdf` and `tools/make_isac_pdf.py` were already deleted by the engine step. A workspace grep (including `.kiro/`) for `make_isac_pdf`, `ISAC_6G.pdf`, `ISAC PDF` now finds hits only in historical `.agents/tasks/*.md` planning notes, not in the site, tools, rules or steering. ISAC content remains on `isac.html`.
- `robots.txt`: allow all, disallow `/tools/`, `/.agents/`, `/.kiro/`, sitemap line.
- `ads.txt` and `google04eda253032fa913.html` checked, intact.
- `privacypolicy.md`, `cookiepolicy.md`, `termsandconditions.md`: brand fixed to telcodex.io, dated December 2026, added search/contact-form handling, ad consent on content pages, advertising/third-party terms, and a "template, not legal advice, no compliance claim, get professional review" line.
- About (`content/about.md`) and Editorial policy (`content/editorial-policy.md`) from the engine step already cover who/what/why, sourcing, independence and the 3GPP trademark line; the editorial page is generated (footer link and sitemap entry present). Contact page shows contact@telcodex.io. `404.html` exists (generated, links to hubs).
- `netlify.toml` added: security headers, HTML and assets revalidate on each request, images cached 1 day.
- `tools/ADSENSE_CHECKLIST.md` written (markdown, not in sitemap).
- `.kiro/steering/project.md`: generator workflow, group list, page list, no-PDF note.

## Ran
`python tools/make_all.py --quick`: 254 diagrams, 0 failed; 109 pages + 404.html; 110 sitemap URLs with lastmod; 0 warnings, 0 errors; build.py rendered all md pages; check_links 112 html files, 0 problems.

## Not verified
Browser rendering, live AdSense and consent behaviour, headers on Netlify (only config written). Strict run (`make_all.py` without `--quick`) was not run in this step.
