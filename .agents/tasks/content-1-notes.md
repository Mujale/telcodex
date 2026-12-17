# content-1 notes (BATCH-1)

## Delivered (31 pages + 1 redirect stub)

- start: `start-here` (hub)
- foundations (11): foundations, what-is-6g, 3gpp-releases-and-specs, 6g-timeline, standardization, 6g-usage-scenarios, 6g-kpis-and-targets, 6g-deployment-scenarios, features, 6g-migration-and-interworking, service-requirements-baseline
- architecture (7): architecture, 5g-system-architecture, 5g-procedures, 5g-core-vs-6g-core, 6g-architecture-requirements, epc-4g-baseline, restoration-and-resilience
- ran (10): ran, spectrum-bands-and-coexistence, nr-ue-rf, nr-base-station-rf, nr-rrm, ltm-and-mobility, nr-radio-feature-families, iab-and-repeaters, lte-radio-baseline, ue-conformance-testing
- energy (2): energy-and-sustainability, energy-saving-architecture
- `sub-thz-6g` stays a redirect stub to `spectrum-bands-and-coexistence`.

Files: `content/<slug>.md` for all 31 (the seven reworked pages moved from root/`articles/` md to `content/`), `tools/manifest/batch1.py`, `tools/diagrams_b1.py` (74 new SVGs in `images/`, plus the existing learning-path-map and path-* strips), glossary append (29 terms under "Foundations, architecture, radio and energy terms").

## Rework audit (old md deleted)

Deleted and replaced: `6G-Standardization-Work.md`, `articles/6g-timeline.md`, `6G-Network-Evolution-Features.md`, `6G-Network-Architecture.md`, `articles/5g-core-vs-6g-core.md`, `6G-RAN.md`, `articles/sub-thz-6g.md`.

Claims removed because the supplied corpus does not contain them:
- Release 21 freeze dates (Stage 1 March 2027 ... ASN.1 freeze March 2029) and the "RP-260868/SP-260595/CP-261259" document references. `6g-timeline` now shows only version stamps and says no freeze date is confirmed.
- Sub-THz (100-300 GHz) spectrum, upper mid-band / "FR3" (7-24 GHz), Tbps-class peak rates, ~1 cm positioning, 10^7 devices/km2. Replaced by the figures in TR 38.914 (36/18 Gbit/s, 0.75 m / 6 m, 10^6 per km2). `spectrum-bands-and-coexistence` says explicitly that no THz range exists in the set.
- RIS (reconfigurable intelligent surfaces), TR 38.858 and `FS_RIS`, FS_6G_RAN / FS_6G_NR_spectrum item names, neural-network coding and learned waveforms, "6G core must handle Tbps flows". None of these are in the supplied sources.
- Waveform/coding statements: kept only as "listed in the radio study as decisions to be made".

Still outside this batch (not edited): the pre-existing `glossary.md` sections contain unsupported entries (Sub-THz, Upper mid-band FR3, RIS, "Release 21 is planned to carry the first 6G specifications", "6G targets sub-millisecond", "Tbps ... a 6G peak-rate ambition", SenF). They should be fixed or removed by the qa/fix step; I only appended.

## Honesty choices

- Every page has a `> **Status:**` blockquote. Study targets are always labelled as such; TR 38.765, 38.106, 38.141-1, 38.115-2, 36.101 and 22.268 are flagged as thin summaries in the page text and with `summary-only` chips.
- `features-status-matrix` and `feature-families-matrix` use a dash for "not found in the supplied summaries" and say so in the diagram footnote.
- Pages for 22.883 / 23.366 / 23.367 / 28.310 etc. separate normative texts from studies; TS 23.366 is noted as carrying a TR-style cover in the source.
- Source detail read for 23.502, 23.401, 38.133, 38.101-x, 38.104 etc. was the feature index plus opening sections only; pages stay at structure/purpose level and quote no limits or delay tables.

## Commands run and results (2026-12-17)

1. `python tools/diagrams.py` -> 92 written, 0 failed (18 core + 74 batch-1).
2. Overflow check (`.agents/tasks/fitcheck.py`, wraps svgkit.box) -> 0 overflow boxes.
3. `python tools/make_all.py --quick` -> site.py wrote 55 pages (+404), chain length 41, 53 search entries, 56 sitemap urls, 15 warnings (all "unknown or unpublished slug" for later-batch pages), 0 errors; build.py prerendered all md pages; check_links: 58 html files, 21 problems, all `broken href` to planned BATCH-2/3 slugs: capif-and-exposure, policy-control-and-ursp, network-slicing, edge-computing, aiml-enablement-layer, ai-ml-management, network-digital-twin, ims-voice-messaging, mission-critical-services, positioning-and-location, media-and-xr, verticals, charging-for-new-services, performance-fault-and-trace, v2x-services, ntn-radio-requirements, security. Each is a slug from ia.md sections 9/10, so they resolve once batches 2 and 3 are built.
4. `python tools/check_links.py --strict` -> fails only on the expected causes (later-batch links, 206 catalogue specs belonging to batches 2/3). All 48 catalogue specs assigned to batch 1 are covered by `sources`/`also` of a batch-1 page.
5. `.agents/tasks/chk1.py` (my page checker): all 31 pages have H1 = manifest title, >=2 figures with 80-200 char alt text, >=3 glossary links, >=4 internal links, desc 140-160 chars, seo_title 25-58 chars, 3-12 terms. Hubs (`foundations`, `architecture`) are 560-600 words (hub target 400+); all other pages are 600+.

Not verified: in-browser rendering of the new SVGs (text fit was checked by code only), dark-mode look of the figures, and check_originality / check_companies (scripts do not exist yet; a manual scan of the md found no company names).

## Pointers for later steps

- `tools/manifest/batch1.py` uses a small `P(...)` helper; `ADDED = "2026-12-17"`.
- Working files in `.agents/tasks/` (`src.py`, `src2.py`, `fitcheck.py`, `chk1.py`, `fix1.py`, `gloss1.py`, `out*.txt`) are scratch and can be deleted.
