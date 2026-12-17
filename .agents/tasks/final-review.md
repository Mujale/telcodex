# telcodex.io expansion: 109-page 6G reference site

The change expands telcodex.io from a handful of pages to 109 generated pages, grouped into a 16-stage learning path. It adds 260 original SVGs, a 205-term glossary, search, A-Z, spec lookup and what's new. AdSense artefacts are in place (robots, sitemap, ads.txt, policies, about, editorial policy, 404, checklist). The ISAC PDF is gone. Evidence in fix-notes.md and qa-report.md is complete and consistent. I did not re-run the suites. I spot-checked these items directly: no .pdf files remain, `USE_GOOGLE_CMP = false`, no bare "Telcodex" in content or articles, and no "legally compliant" claim outside the steering rule that forbids it.

Watch for: (1) scratch files left in the repo root that `git add .` would publish (confirmed); (2) originality evidence only covers 8-word exact runs against the features.md corpus, so close paraphrase is not ruled out (confirmed limit); (3) dark mode and mobile rendering were never checked in a browser (confirmed).

**Verdict**: APPROVED

## High-level view

Structure and navigation are covered by tooling and an HTTP pass. All 109 pages have breadcrumbs (the home page is exempt by design). The 94-page chain has prev/next, hubs list their children, and 107 search entries load. The tooling reported 0 problems.

Copyright and company hygiene rest on automated checks. The first originality run flagged 65 files, and 30 passages were rewritten until it reported none. The company-name scan covered 479 files with 0 findings. Google appears only as the ad vendor in the policies, which AdSense requires. Raster, hotlinked and embedded images are checked for. Every SVG has a title and desc, and none contains `<image>` or external references.

Consent and legal posture are unchanged. The built-in banner is still active, the Google CMP flag is false, and policy text is described as template-level with professional review advised.

## Issues (4)

1. **Scratch files in repo root** (confirmed). `_tmp_verify.py`, `_tmp_verify2.py` and `.chk1-5.log` still exist, and probably the other logs listed in fix-notes. Delete them or add them to `.gitignore` before `git add .`.
2. **Originality check limits** (confirmed). The tool only detects exact 8-word runs against the features.md corpus. Do a manual paraphrase read of the most source-dense pages (spec-catalogue style and glossary) before relying on it.
3. **Unverified rendering** (confirmed). Dark mode SVG legibility, the 375px layout and the mobile nav were never viewed. Check a few pages in a browser.
4. **Status-flagging not machine-checked** (possible). No tool checks that normative, under-study and planned labels are used consistently. A manual read of the timeline and features pages is advisable.

<details>
<summary>File map</summary>

Review basis is the evidence files plus narrow spot-checks. The full diff was not read.

</details>
