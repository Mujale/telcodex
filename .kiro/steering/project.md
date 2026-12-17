# Project: telcodex.io — The 6G Standards & Architecture Codex

Standing context and rules for this project. These apply to every session; you do not need to
be reminded of them.

## What this is

An independent informational website about 6G standardization in 3GPP, published at
**https://telcodex.io/**. It explains the 6G timeline, features, network architecture, RAN, core,
and network management, plus a growing set of articles and a glossary. The site is monetised with
Google AdSense.

## Durable facts

- **Site name / brand:** telcodex.io (always write "telcodex.io", never bare "Telcodex").
- **Tagline:** The 6G Standards & Architecture Codex.
- **Domain:** https://telcodex.io/
- **Contact email:** contact@telcodex.io
- **Hosting:** Netlify, connected to GitHub repo `https://github.com/Mujale/telcodex.git` (branch `main`). Pushing to `main` triggers a Netlify rebuild.
- **AdSense Publisher ID:** ca-pub-1740697015974190 (verification tag is in the `<head>` of every page; `ADS_CLIENT` set in `assets/page.js`).
- **Google site-verification file:** `google04eda253032fa913.html` at the root.
- **ads.txt** present at root with the publisher line.

## Content rules (strict)

1. **3GPP-only.** Use only public 3GPP material (plus ITU-R where 3GPP references it). No
   company-internal or proprietary content.
2. **No verbatim copying.** Paraphrase; never reproduce 3GPP specification text or figures
   verbatim. Spec numbers and defined terms (AMF, gNB, NWDAF, etc.) are fine — they are
   identifiers, not copyrightable prose.
3. **No 3GPP diagrams/images.** Draw original SVG diagrams instead, in the site's colour theme.
4. **Flag status honestly.** Distinguish what is normative vs under study vs planned. If a fact
   can't be confirmed from 3GPP, say so rather than asserting it.
5. **No boilerplate "source/scope" footers** in articles (these were deliberately removed).
6. Prefer SpecTracker (MCP) to ground and fact-check technical content. It occasionally drops its
   session — retry rather than abandon.

## Design / theme

- **Font:** Arial, Helvetica, system fallback. Compact spacing, high readability.
- **Theme:** light surface on a light-gray page, blue (#2563eb) → purple (#7c3aed) accents; dark
  mode supported via `prefers-color-scheme`.
- Content fills the column width (no big empty side margins); mobile-responsive (Phase 1 done).
- Header title text must be white (it sits on the gradient — a past bug made it invisible).

## Architecture / how the site is built

- **Static site, no server-side build on Netlify.** Everything is committed as static files.
- **Shared engine:** `assets/page.css` (all styling) and `assets/page.js` (markdown renderer,
  TOC, related-topics, consent/CMP logic). Editing these propagates to all pages.
- **Content lives in Markdown** under `content/` (plus the policy `.md` files and `glossary.md` at the root).
- **Pre-render step:** `python tools/build.py` bakes the Markdown into each page's HTML (for SEO,
  content works without JS). **Always run it after editing any `.md`.**
- **Pages are generated from the manifest.** Add `content/<slug>.md` and a record in
  `tools/manifest/batchN.py` (reference pages: `tools/manifest/refpages.py`), then run
  `python tools/make_all.py`. It regenerates the HTML shells, nav, home grid, footer, search
  index, `sitemap.xml` (with lastmod), prerenders markdown and checks links. Do not hand-edit
  generated `*.html`. See `.agents/tasks/engine-notes.md`.
- There is no ISAC PDF or PDF tooling; the ISAC content lives on the `isac` page only.
- AdSense readiness notes: `tools/ADSENSE_CHECKLIST.md` (not in sitemap).

## Pages

Pages are grouped (learning-path order): Start here, 6G Foundations, System Architecture, Radio
Access Network, Core Network & Exposure, AI & Analytics, Management & Automation, Energy &
Sustainability, Security & Privacy, Charging, Satellite & NTN, Sensing & Positioning (isac),
IoT & Ambient IoT, IMS Voice & Messaging, Verticals & Public Safety, Media XR & Codecs.
Reference: topics, a-z-index, spec-lookup, glossary, whats-new, site-map, search, articles.
Support: about, editorial-policy, contact, policy (privacy/cookie/terms via `?doc=`), 404.

## Consent / AdSense status

- Built-in GDPR consent banner is active; ads/analytics load only after opt-in.
- `USE_GOOGLE_CMP = false` and must STAY false until the Google Funding Choices (certified CMP)
  snippet is created in the AdSense account and pasted into the STEP 2 slot — only then flip it.
- Legal/policy text is template-level; recommend professional review before relying on it. Do not
  claim the site is "legally compliant" — state technical readiness only.

## Local preview

`python -m http.server 8000` from the project root, then open `http://localhost:8000/`.
The site needs a server (not `file://`) because pages fetch `.md` and assets. On Netlify it just
works.

## Deploy

```
git add .
git commit -m "<message>"
git push
```
Exclude working files if using `git add .`: `backlog.xlsx`, `prompts.txt`,
`ad_supported_website_policies.md` are not part of the site.

## Working style (to save credits)

- Batch related changes; act on them together rather than one tweak per turn.
- Match verification to risk: light (diagnostics) for trivial CSS/text edits, thorough (serve +
  check) for consent/AdSense/live-affecting changes.

