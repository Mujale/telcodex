# QA report (step: qa)

## QA tooling built

| Tool | What it checks |
|---|---|
| `tools/link_check.py` | Crawls every root `*.html` for internal `<a>`, `<img>`, `<script src>`, `<link>` and `<source>` targets, and checks `#fragment` anchors against the ids in the target page. It also checks CSS `url()`, markdown image paths and `<img alt>`. Every `images/*.svg` must parse as XML, have a `<title>` and `<desc>`, and contain no `<image>`/external/data refs. `--base http://host/` checks over HTTP instead of on disk. Exits 1 on any problem. |
| `tools/originality_check.py` | Finds runs of 8+ words (case and punctuation normalised) shared between the site text and all 304 `*_features.md` source files. Site text covers `content/*.md`, `articles/*.md`, root `*.md` and the visible text of every generated `*.html`. Reports file, run length, source file and passage. Runs that are only an official spec title (from `tools/spec_catalogue.json`) or mostly spec numbers/identifiers are excused, because these are identifiers, not prose. |
| `tools/company_check.py` | Greps html/md/svg/json/xml/js/css/txt/toml for about 80 operator, vendor and organisation names. `Google AdSense/Analytics/Funding Choices/...` are allowed, and Google may be named as the ad vendor in the privacy, cookie and terms policies (AdSense requires this). It also flags raster images other than the logo/OG/favicon, `<img>`/markdown/CSS/SVG images with http(s) or `data:` sources, and SVG `<image>` elements. |
| `tools/make_all.py` | The full run is now diagrams, site, build, check_links `--strict`, link_check, originality_check, company_check. |

## Issues found and fixed

- **link_check**
  - Two false positives came from `$2` inside an inline script in `policy.html`. Inline script bodies are now ignored.
  - Four legacy SVGs had no `<title>`/`<desc>`: `6g-core`, `6g-management`, `6g-ran-split` and `6g-system-architecture`.
  - The logo and OG image SVGs also lacked them. Added `role="img"`, a title and a desc to all six.
  - `og-image.svg` was invalid XML: it had a duplicate `cy` attribute and a raw `&`. Both are fixed, and the OG text "Telcodex.io" now reads "telcodex.io".
- **originality_check**
  - The first run flagged 65 files.
  - After excusing spec titles and identifier lists (such as `spec-lookup`, `a-z-index` and algorithm names), 43 files still had real prose overlap.
  - I rewrote 30 passages in my own words across 22 md files, `glossary.md` and one manifest description: 5g-core-vs-6g-core, 5g-procedures, 6g-ai-agents-and-services, 6g-deployment-scenarios, 6g-kpis-and-targets, foundations, 6g-migration-and-interworking, lte-radio-baseline, 6g-usage-scenarios, ai-and-analytics, crypto-256bit-algorithms, energy-and-sustainability, energy-saving-architecture, nr-base-station-rf, nr-ue-rf, ue-conformance-testing, spectrum-bands-and-coexistence, ambient-iot, what-is-6g, glossary (S-NSSAI, energy harvesting) and the prose-and-relays description.
  - The final run reports 0 files.
- **company_check**: the only findings were Google named as the third-party ad vendor in `privacypolicy.md` and `cookiepolicy.md`. That disclosure is required for AdSense and is allowed by rule. No proposer company names from the source files appear anywhere in the site.

## Final check results (all clean)

- `diagrams.py`: 254 written, 0 failed.
- `site.py`: 109 pages + 404.html, chain of 94, 107 search entries, 110 sitemap URLs, 0 warnings, 0 errors.
- `build.py`: every md-backed page prerendered.
- `check_links.py --strict`: 112 html files, 0 problems. All catalogue specs are covered, titles and descriptions are unique, and each page has one H1.
- `link_check.py`: 111 pages, 15,357 references, 260 SVGs, 0 problems.
- `originality_check.py`: 304 source files, 213 site texts, N=8, 0 files with verbatim runs.
- `company_check.py`: 479 text files, 0 findings. There are no external or embedded images and no unexpected rasters.
- **HTTP check:** stdlib `http.server` on port 8000. The agent shell blocks long-running background commands, so the server ran inside `.agents/tasks/qa_http.py` and was stopped at the end.
  - All 110 sitemap URLs returned 200 with content (150+ words each), nav and the AdSense tag.
  - Breadcrumbs were present on 109 pages; the only one without is the home page, by design.
  - Prev/next path nav was on all 94 chain pages, and 99 pages were prerendered.
  - `assets/search-index.json` loaded with 107 entries. The sample query "ambient" matched 5 entries: Ambient IoT, AIoT architecture, AIoT radio study, AIoT security and data, Small data and personal IoT.
  - `search.html?q=ambient`, `page.css`, an SVG, `ads.txt`, `robots.txt` and an `.md` fetch all returned 200. An unknown URL returned 404.
  - `USE_GOOGLE_CMP = false` is unchanged.

## Pages by group (108 manifest pages + home)

- **Start here** (1): start-here
- **6G Foundations** (11): foundations, what-is-6g, 3gpp-releases-and-specs, 6g-timeline, standardization, 6g-usage-scenarios, 6g-kpis-and-targets, 6g-deployment-scenarios, features, 6g-migration-and-interworking, service-requirements-baseline
- **System Architecture** (7): architecture, 5g-system-architecture, 5g-procedures, 5g-core-vs-6g-core, 6g-architecture-requirements, epc-4g-baseline, restoration-and-resilience
- **Radio Access Network** (10): ran, spectrum-bands-and-coexistence, nr-ue-rf, nr-base-station-rf, nr-rrm, ltm-and-mobility, nr-radio-feature-families, iab-and-repeaters, lte-radio-baseline, ue-conformance-testing
- **Core Network & Exposure** (7): core, nf-service-apis, policy-control-and-ursp, network-slicing, edge-computing, capif-and-exposure, multicast-broadcast-services
- **AI & Analytics** (6): ai-and-analytics, ai-native-6g, nwdaf-network-analytics, aiml-enablement-layer, ai-ml-management, 6g-ai-agents-and-services
- **Management & Automation** (9): management, intent-management, autonomous-networks, closed-loops-sons-and-analytics, network-digital-twin, sbma-management-architecture, network-resource-models, provisioning-slices-onboarding, performance-fault-and-trace
- **Energy & Sustainability** (2): energy-and-sustainability, energy-saving-architecture
- **Security & Privacy** (6): security, 5g-security-architecture, security-assurance-scas, crypto-256bit-algorithms, pqc-and-6g-security, security-for-new-services
- **Charging** (4): charging-architecture, 5g-converged-charging, ims-and-api-charging, charging-for-new-services
- **Satellite & NTN** (6): ntn-3gpp, tn-ntn-integration, ntn-radio-requirements, gnss-resilient-ntn, satellite-service-scenarios, satellite-voice-security-charging
- **Sensing & Positioning** (6): isac, isac-explained, isac-service-requirements, isac-architecture, isac-security-privacy-charging, positioning-and-location
- **IoT & Ambient IoT** (5): ambient-iot, aiot-architecture, aiot-radio-study, aiot-security-and-data, small-data-and-personal-iot
- **IMS, Voice & Messaging** (5): ims-voice-messaging, ims-architecture-and-security, ims-restoration, mmtel-and-media-handling, sms-and-messaging
- **Verticals & Public Safety** (6): verticals, mission-critical-services, v2x-services, prose-and-relays, uas-and-drones, seal-and-application-enablement
- **Media, XR & Codecs** (5): media-and-xr, 5g-media-streaming, real-time-communication, xr-and-immersive-media, avatars-and-codecs
- **Reference & support** (12): topics, a-z-index, spec-lookup, glossary, whats-new, site-map, search, articles, editorial-policy, about, contact, policy (privacy/cookies/terms via `?doc=`)
- Also: index.html, 404.html, and the `sub-thz-6g.html` redirect stub (noindex).

## Counts

- 112 root html files, including the Google verification file, the 404 page and the redirect stub.
- 110 sitemap URLs.
- 98 content md files.
- 260 original SVGs; 252 figures are embedded in the content md.
- 205 glossary terms.
- 107 search-index entries.
- 259 catalogue specs, all covered.
- 94 pages in the learning-path chain.

## Not verified

- **Browser rendering:** no browser tool was available, so dark mode (`prefers-color-scheme`), the ~375px mobile layout, dropdown/mobile nav interaction and live client-side search typing were not checked visually. The search index was only checked by loading the JSON and matching the query in Python.
- **Live AdSense and consent behaviour:** consent banner opt-in, ad loading and Funding Choices were not exercised. The CMP flag stays false.
- **Originality scope:** the check compares against the `*_features.md` corpus only, not the full 3GPP specification texts. It also uses an exact 8-word window, so close paraphrases below that length are not detected.
- **Name list:** company_check uses a fixed list. Names outside the list would not be caught.
- **Legal/policy text:** still template-level. Professional review is recommended. Only technical readiness is claimed.
