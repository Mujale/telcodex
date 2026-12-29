"""Single source of truth for the telcodex.io page set.

GROUPS      - the sections of the learning path (order = `path`).
STATUS_CHIPS- honest-status vocabulary shown as chips on every page.
SITE        - brand constants.
load_pages()- concatenates the per-batch page lists.

Page record keys (see .agents/tasks/ia.md section 3 and tools/ENGINE.md):
  slug, title, seo_title, desc, keywords, group, kind, order, md, sources, also,
  status, prereqs, next, related, terms, images, added, updated, ads,
  in_sitemap, noindex, redirect_to, summary_only
"""
import importlib

SITE = {
    "name": "telcodex.io",
    "tagline": "The 6G Standards & Architecture Codex",
    "base": "https://telcodex.io",
    "adsense_client": "ca-pub-1740697015974190",
    "email": "contact@telcodex.io",
    # SEO / structured data
    "og_image": "/images/og-image.png",
    "og_image_alt": "telcodex.io - The 6G Standards & Architecture Codex",
    "logo": "/images/telcodex-logo-512.png",
    "same_as": [],
    "author": {"name": "Cian F.", "url": "https://telcodex.io/about.html#author",
               "bio_short": "Writer with more than twenty-five years in telecommunications research and development, "
                            "from 2G to 6G; writes telcodex.io independently, in a personal capacity, from public 3GPP material."},
    "home_title": "6G Standards in 3GPP: Timeline & Architecture",
    "home_desc": "Plain-language guide to 6G in 3GPP: Release 20 study, Release 21 timeline, architecture, RAN, core, AI and management, with a glossary and spec lookup.",
}

# id, nav name, path position, hub slug, blurb
GROUPS = [
    {"id": "start", "name": "Start here", "path": 0, "hub": "start-here",
     "blurb": "How the site is organised and the order in which to read it."},
    {"id": "foundations", "name": "6G Foundations", "path": 1, "hub": "foundations",
     "blurb": "What 6G is, the targets and scenarios under study, the release timeline and the baseline service requirements."},
    {"id": "architecture", "name": "System Architecture", "path": 2, "hub": "architecture",
     "blurb": "The 5G system that 6G starts from, its procedures, the 4G baseline and what 6G is expected to need."},
    {"id": "ran", "name": "Radio Access Network", "path": 3, "hub": "ran",
     "blurb": "Spectrum, UE and base-station radio, resource management, mobility, feature families and conformance testing."},
    {"id": "core", "name": "Core Network & Exposure", "path": 4, "hub": "core",
     "blurb": "Network function service APIs, policy, slicing, edge computing, exposure and multicast."},
    {"id": "ai", "name": "AI & Analytics", "path": 5, "hub": "ai-and-analytics",
     "blurb": "AI-native networks, analytics, AI/ML enablement and lifecycle in the radio, core and operations."},
    {"id": "management", "name": "Management & Automation", "path": 6, "hub": "management",
     "blurb": "Intent, autonomy, closed loops, digital twins, management models, provisioning and performance data."},
    {"id": "energy", "name": "Energy & Sustainability", "path": 7, "hub": "energy-and-sustainability",
     "blurb": "Energy as a service criterion and the tools used to save energy in the network."},
    {"id": "security", "name": "Security & Privacy", "path": 8, "hub": "security",
     "blurb": "5G security, assurance, stronger algorithms, post-quantum study and security for new services."},
    {"id": "charging", "name": "Charging", "path": 9, "hub": "charging-architecture",
     "blurb": "Charging architecture and converged charging for 5G, IMS, APIs and new services."},
    {"id": "ntn", "name": "Satellite & NTN", "path": 10, "hub": "ntn-3gpp",
     "blurb": "Satellite and other non-terrestrial access and how it joins the terrestrial network."},
    {"id": "sensing", "name": "Sensing & Positioning", "path": 11, "hub": "isac",
     "blurb": "Integrated sensing and communication, and how the network locates devices."},
    {"id": "iot", "name": "IoT & Ambient IoT", "path": 12, "hub": "ambient-iot",
     "blurb": "Battery-free devices, small data and cellular IoT."},
    {"id": "voice", "name": "IMS, Voice & Messaging", "path": 13, "hub": "ims-voice-messaging",
     "blurb": "IMS, voice over the packet network and messaging services."},
    {"id": "verticals", "name": "Verticals & Public Safety", "path": 14, "hub": "verticals",
     "blurb": "Mission-critical services, vehicles, proximity services, drones and service enabler layers."},
    {"id": "media", "name": "Media, XR & Codecs", "path": 15, "hub": "media-and-xr",
     "blurb": "Streaming, real-time communication, extended reality and avatars."},
    {"id": "reference", "name": "Reference", "path": 99, "hub": "topics",
     "blurb": "Indexes, lookup tables, the glossary and the site policies."},
]
GROUP_BY_ID = {g["id"]: g for g in GROUPS}

# Navigation layout (group ids). Remaining groups appear in the dropdowns.
NAV_MAIN = ["foundations", "architecture", "ran", "core", "ai", "management", "security"]
NAV_SPECIAL = ["ntn", "sensing", "iot", "voice", "verticals", "media"]
NAV_MORE = ["energy", "charging"]

# Learning-path stages shown on start-here and the home page.
STAGES = [
    ("A", "Basics", "What 6G is and where the work is happening", ["start", "foundations"]),
    ("B", "System", "Architecture, radio and core", ["architecture", "ran", "core"]),
    ("C", "Intelligence and operations", "AI, management, energy, security and charging",
     ["ai", "management", "energy", "security", "charging"]),
    ("D", "Specialised features", "Satellite, sensing, IoT, voice, verticals and media",
     ["ntn", "sensing", "iot", "voice", "verticals", "media"]),
    ("E", "Reference", "Indexes, lookup tables and the glossary", ["reference"]),
]

# value -> (label, css class suffix)
STATUS_CHIPS = {
    "study": "Study report",
    "normative": "Normative",
    "stage1": "Stage 1 requirements",
    "rel21": "Release 21 stamp",
    "baseline": "5G baseline",
    "legacy": "Legacy",
    "6g-study": "6G study",
    "summary-only": "Limited detail",
    "unconfirmed": "Partly unconfirmed",
}

DEFAULTS = {
    "seo_title": None, "desc": "", "keywords": "", "kind": "guide", "order": 10,
    "md": None, "sources": [], "also": [], "status": [], "prereqs": None, "next": None,
    "related": [], "terms": [], "images": [], "added": "2026-12-17", "updated": "2026-12-17",
    "ads": None, "in_sitemap": True, "noindex": False, "redirect_to": None,
    "summary_only": False, "handwritten": False,
}


def load_pages():
    pages = []
    for mod in ("batch1", "batch2", "batch3", "refpages"):
        m = importlib.import_module("manifest." + mod)
        pages.extend(m.PAGES)
    return importlib.import_module("manifest.seo").apply(pages)
