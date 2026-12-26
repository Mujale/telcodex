"""SEO overlay: per-page FAQ lists and update dates, merged into the batch records by load_pages().

`faq` is a list of {"q", "a"}. tools/site.py renders it as a visible "Frequently asked questions"
block on the page and emits FAQPage JSON-LD from the same strings, so the two cannot diverge.
Only add questions that the page body already answers, with answers checked against 3GPP material.
"""

EDITED = "2026-12-26"

OVERLAY = {
    "6g-timeline": {"updated": EDITED, "faq": [
        {"q": "When will 3GPP finish the 6G standard?",
         "a": "The 3GPP documents behind this site do not confirm a freeze date or a launch date for 6G. They show that "
              "Release 20 holds the 6G studies and that Release 21 is where the first normative 6G specifications are planned."},
        {"q": "What is the difference between Release 20 and Release 21 for 6G?",
         "a": "Release 20 holds the 6G study phase, including the radio study TR 38.914 and the use case study TR 22.870. "
              "Release 21 is where normative 6G specifications are planned, and several Release 21 stage 1 texts are already "
              "stamped 21.0.0."},
        {"q": "What does it mean when a 3GPP release is frozen?",
         "a": "A frozen specification accepts only essential corrections. A closed specification accepts no changes at all. "
              "Both words describe the state of a document and are used for every release."},
    ]},
    "what-is-6g": {"updated": EDITED, "faq": [
        {"q": "What is 6G in 3GPP?",
         "a": "6G is the mobile generation that 3GPP is studying after 5G, aligned with the ITU-R IMT-2030 framework. "
              "It is at the study and requirements stage in Release 20, and no finished 6G design exists yet."},
        {"q": "What are the six 6G usage scenarios?",
         "a": "Immersive communication, hyper reliable and low-latency communication, massive communication, ubiquitous "
              "connectivity, AI and communication, and integrated sensing and communication."},
        {"q": "Has the 6G radio design been decided?",
         "a": "No. The radio study TR 38.914 lists waveform, numerology and channel coding as items for later work, so these "
              "choices are not stated in the sources."},
    ]},
    "5g-core-vs-6g-core": {"updated": EDITED, "faq": [
        {"q": "How is the 6G core different from the 5G core?",
         "a": "No 6G core design has been specified yet. The 6G studies ask a future core for simplification, flexible routing, "
              "service awareness, federation, data, AI and computing services, local area networks, interworking with 5G and 4G, "
              "and autonomous management. Many of these extend features the 5G core already has."},
        {"q": "Is there a 6G core architecture specification?",
         "a": "Not in the material behind this site. The 5G core is normative in TS 23.501 and TS 23.502, while the 6G side is "
              "study-level requirements from TR 22.870 and TR 38.914."},
    ]},
    "ran": {"updated": EDITED, "faq": [
        {"q": "Is the 6G air interface specified yet?",
         "a": "No. The Release 20 radio study TR 38.914 lists targets and requirements for the 6G radio (6GR), and decisions on "
              "waveform, numerology and channel coding are still open. The normative radio baseline is the Release 20 NR and LTE "
              "specifications."},
        {"q": "What is 6GR?",
         "a": "6GR is the name the 3GPP radio study uses for the 6G radio, the air interface being studied for 6G."},
    ]},
    "6g-vs-5g": {"added": EDITED, "updated": EDITED, "faq": [
        {"q": "What is the main difference between 6G and 5G?",
         "a": "5G is a normative 3GPP system, while 6G is still under study in Release 20, with the first normative 6G "
              "specifications planned for Release 21. A comparison today sets a specified system against study targets."},
        {"q": "Does 6G use a new waveform?",
         "a": "Not decided. 5G NR uses a cyclic-prefix OFDM waveform with LDPC and polar coding, while the 6G radio study "
              "TR 38.914 leaves waveform, numerology and channel coding as open study items."},
        {"q": "Will 6G support 5G services?",
         "a": "The 6G studies assume that 6G supports existing 5G services unless a requirement says otherwise, and that "
              "interworking and service continuity with 5G stay as simple as possible."},
    ]},
    "standardization": {"updated": EDITED},
    "architecture": {"updated": EDITED},
    "core": {"updated": EDITED},
    "glossary": {"updated": EDITED},
}


def apply(pages):
    for p in pages:
        extra = OVERLAY.get(p.get("slug"))
        if extra:
            p.update(extra)
    return pages
