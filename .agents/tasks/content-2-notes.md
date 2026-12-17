# content-2 notes (BATCH-2)

## Delivered (32 pages)

- core (7): core (hub), nf-service-apis, policy-control-and-ursp, network-slicing, edge-computing, capif-and-exposure, multicast-broadcast-services
- ai (6): ai-and-analytics (hub), ai-native-6g, nwdaf-network-analytics, aiml-enablement-layer, ai-ml-management, 6g-ai-agents-and-services
- management (9): management (hub), intent-management, autonomous-networks, closed-loops-sons-and-analytics, network-digital-twin, sbma-management-architecture, network-resource-models, provisioning-slices-onboarding, performance-fault-and-trace
- charging (4): charging-architecture (hub), 5g-converged-charging, ims-and-api-charging, charging-for-new-services
- security (6): security (hub), 5g-security-architecture, security-assurance-scas, crypto-256bit-algorithms, pqc-and-6g-security, security-for-new-services

Files: `content/<slug>.md` x32, `tools/manifest/batch2.py` (rewritten, helper `P(...)` like batch 1), `tools/diagrams_b2.py` (80 new original SVGs, built on the generic layouts of `diagrams_b1`), glossary append (66 terms under "Core, AI, management, charging and security terms").

## Rework audit (old md deleted)

Replaced and deleted: `6G-Core.md`, `6G-Network-Management.md`, `articles/ai-native-6g.md`, `articles/intent-management.md`, `articles/autonomous-networks.md`. The five manifest records now point to `content/<slug>.md`; intent-management and autonomous-networks swapped order (10/20) as the plan says.

Claims removed because the supplied sources do not contain them:
- "6G core normative specification expected in Release 21", sub-millisecond / very high throughput core claims, SA2 ownership statements (6G-Core.md). The core hub now says no 6G core design exists in the set.
- Waveform, learned components, AI-assisted scheduling and "learned waveforms" (ai-native-6g). Replaced by the 22.870 / 38.914 requirement areas and 38.745 / 23.700-04 study status.
- Autonomy-level scale and zero-touch wording (autonomous-networks, management). The pages say these were removed.
- Pre-existing glossary entries that remain unsupported (Sub-THz, FR3, RIS, Tbps, SenF wording, etc.) were NOT touched (append-only rule); they still need qa/fix handling.

## Honesty choices

- Every page has a `> **Status:**` blockquote separating normative (Release 20 TS), study (TR) and 6G study requirements (TR 22.870). Pages built on thin summaries say detail is limited: 23.435, 23.288, 23.482, 23.700-83, 23.700-43 (CAPIF phase 4), 28.541 (table of contents only), 28.552, 32.290, most SCAS specs.
- TR 23.947 and TR 23.700-83 / 33.778 state they are not to be implemented; the pages say so.
- Titles not captured: TS 24.368 (said on the policy page). TS 28.316, TR 33.926 and 33.730 are mentioned only at the level the summaries support.
- No numbers quoted beyond those in the sources (counts of key issues, solutions and requirement items, algorithm names, version stamps).
- The SBMA page mentions the external framework only as "ZSM" because 28.533 uses the abbreviation; "SEALDD NRM server" abbreviation is flagged as not expanded in the summary.

## Commands run and results (2026-12-17)

1. `python tools/diagrams.py` -> 172 written, 0 failed (92 earlier + 80 new).
2. `.agents/tasks/fitcheck2.py` (svgkit box overflow check on diagrams_b2) -> 0 overflow boxes, 0 images referenced by the 32 pages missing.
3. `python tools/make_all.py --quick` -> site.py wrote 81 pages (+404), chain length 66, 79 search entries, 82 sitemap urls, 12 warnings (all "unknown or unpublished slug" to BATCH-3 pages), 0 errors; build.py prerendered every md page; check_links: 84 html files, 23 problems, all `broken href` to BATCH-3 slugs (ims-voice-messaging, mission-critical-services, media-and-xr, verticals, positioning-and-location, v2x-services, ntn-radio-requirements, isac-architecture, isac-security-privacy-charging, satellite-voice-security-charging). None involves a slug outside the ia.md plan; they resolve once BATCH-3 is built.
4. `.agents/tasks/cov2.py`: all 32 pages have H1 = manifest title, Status callout, >= 2 figures with 80-200 char alt text, >= 3 glossary links, >= 4 internal links, desc 140-160 chars, seo_title 25-58 chars, 3-12 terms, 3-6 related; hubs 530-720 words, other pages 600+ words; every catalogue row assigned to batch 2 is a `sources`/`also` entry (0 uncovered).
5. `.agents/tasks/orig2.py 8` (8-word runs against the batch-2 source files plus 22.870 / 38.914): remaining hits are spec titles and algorithm names only (TS 23.503, TS 23.548, TR 23.700-04, TR 23.700-83 titles; 256-NEA4/5/6 lists).
6. `.agents/tasks/comp2.py` (company names, "Telcodex", PDF wording): none; the only "zero-touch" hits are the two sentences saying that wording was removed.

Not verified: in-browser rendering of the new SVGs (text fit checked by code only), dark-mode look, `check_originality.py` / `check_companies.py` (scripts do not exist yet; my own scripts above were used), strict link check (`--strict` fails until BATCH-3 exists).

## Pointers for later steps

- Cross-batch links I rely on from BATCH-3: ims-voice-messaging, mission-critical-services, media-and-xr, verticals, isac, isac-architecture, isac-security-privacy-charging, satellite-voice-security-charging, ntn-3gpp, ambient-iot, positioning-and-location (the last from batch 1).
- Scratch files in `.agents/tasks/`: `src3.py`, `ctx.py`, `fix2*.py`, `gloss2.py`, `cov2.py`, `orig2*.py`, `comp2.py`, `imgs2.py`, `fitcheck2.py`, `o_*.txt`.
