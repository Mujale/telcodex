"""SEO overlay: per-page update dates, merged into the batch records by load_pages().

FAQ content no longer lives here. A page's FAQ is a visible '## Frequently asked questions'
section in its markdown; tools/site.py parses that section and emits FAQPage JSON-LD from it.

UPDATED_2026_12_27 lists every slug whose markdown or record was changed on 2026-12-27;
apply() sets their 'updated' date. Never change 'added'.
"""

EDITED = "2026-12-26"

OVERLAY = {
    "6g-timeline": {"updated": EDITED},
    "what-is-6g": {"updated": EDITED},
    "5g-core-vs-6g-core": {"updated": EDITED},
    "ran": {"updated": EDITED},
    "6g-vs-5g": {"added": EDITED, "updated": EDITED},
    "standardization": {"updated": EDITED},
    "architecture": {"updated": EDITED},
    "core": {"updated": EDITED},
    "glossary": {"updated": EDITED},
}

UPDATED_2026_12_27 = [
    "6g-timeline",
    "what-is-6g",
    "5g-core-vs-6g-core",
    "ran",
    "6g-vs-5g",
    "about",
]


def apply(pages):
    for p in pages:
        extra = OVERLAY.get(p.get("slug"))
        if extra:
            p.update(extra)
        if p.get("slug") in UPDATED_2026_12_27:
            p["updated"] = "2026-12-27"
    return pages
