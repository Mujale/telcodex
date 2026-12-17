"""BATCH-1 diagrams (foundations, architecture, RAN, energy, start-here).

Original, simplified concept pictures built from svgkit primitives with a handful of generic
layouts (cards, flow, hub, bars, ring, timeline, stack, matrix, ruler, converge, routes).
None of them reproduces or re-lays-out any specification figure. Numbers shown are study
targets or stated values taken from the supplied summaries and are labelled as such.
"""
import math
from svgkit import canvas, PAL


def _bar_title(c, head, sub):
    c.title_bar(head, sub)


def cards(name, head, sub, desc, items, cols=3, bh=84, foot=None):
    rows = math.ceil(len(items) / cols)
    H = max(300, 76 + rows * (bh + 14) + (34 if foot else 14))
    c = canvas(name, 960, H, head, desc)
    _bar_title(c, head, sub)
    bw = (960 - 48 - (cols - 1) * 14) / cols
    for i, it in enumerate(items):
        label = it[0]
        s = it[1] if len(it) > 1 else None
        kind = it[2] if len(it) > 2 else "node"
        x = 24 + (i % cols) * (bw + 14)
        y = 72 + (i // cols) * (bh + 14)
        c.box(x, y, bw, bh, label, s, kind)
    if foot:
        c.text(480, H - 12, foot, "s")
    return c.render()


def flow(name, head, sub, desc, steps, per_row=4, bh=92, foot=None):
    n = len(steps)
    rows = math.ceil(n / per_row)
    H = max(300, 84 + rows * (bh + 40) + (30 if foot else 10))
    c = canvas(name, 960, H, head, desc)
    _bar_title(c, head, sub)
    gap = 34
    bw = (960 - 48 - (per_row - 1) * gap) / per_row
    for i, st in enumerate(steps):
        label = st[0]
        s = st[1] if len(st) > 1 else None
        kind = st[2] if len(st) > 2 else ("emph" if i == 0 else "node")
        r, k = divmod(i, per_row)
        x = 24 + k * (bw + gap)
        y = 84 + r * (bh + 40)
        c.box(x, y, bw, bh, label, s, kind)
        if k < per_row - 1 and i < n - 1:
            c.arrow(x + bw, y + bh / 2, x + bw + gap, y + bh / 2)
        elif k == per_row - 1 and i < n - 1:
            c.arrow(x + bw / 2, y + bh, 24 + bw / 2, y + bh + 40 + 0, None, True)
    if foot:
        c.text(480, H - 12, foot, "s")
    return c.render()


def hub(name, head, sub, desc, center, spokes, foot=None):
    H = 440
    c = canvas(name, 960, H, head, desc)
    _bar_title(c, head, sub)
    c.hub_spoke(480, 245, center, spokes, rx=330, ry=140, box_w=190, box_h=52)
    if foot:
        c.text(480, H - 10, foot, "s")
    return c.render()


def bars(name, head, sub, desc, items, unit="", foot=None):
    H = max(300, 96 + len(items) * 36 + (34 if foot else 14))
    c = canvas(name, 960, H, head, desc)
    _bar_title(c, head, sub)
    c.bars(40, 84, 880, items, unit, label_w=250)
    if foot:
        c.text(480, H - 12, foot, "s")
    return c.render()


def ring(name, head, sub, desc, center, items, foot=None):
    H = 470
    c = canvas(name, 960, H, head, desc)
    _bar_title(c, head, sub)
    c.ring(480, 262, 165, items, center)
    if foot:
        c.text(480, H - 8, foot, "s")
    return c.render()


def timeline(name, head, sub, desc, events, foot=None):
    H = 330
    c = canvas(name, 960, H, head, desc)
    _bar_title(c, head, sub)
    c.timeline(40, 190, 880, events)
    if foot:
        c.text(480, H - 12, foot, "s")
    return c.render()


def stack(name, head, sub, desc, items, foot=None, row_h=52):
    H = max(300, 78 + len(items) * (row_h + 8) + (30 if foot else 10))
    c = canvas(name, 960, H, head, desc)
    _bar_title(c, head, sub)
    c.layer_stack(60, 72, 840, items, row_h=row_h, gap=8)
    if foot:
        c.text(480, H - 12, foot, "s")
    return c.render()


def matrix(name, head, sub, desc, rows, cols, cells, foot=None, label_w=250):
    H = max(300, 110 + len(rows) * 34 + (34 if foot else 14))
    c = canvas(name, 960, H, head, desc)
    _bar_title(c, head, sub)
    c.matrix(30, 74, 900, rows, cols, cells, label_w=label_w)
    if foot:
        c.text(480, H - 12, foot, "s")
    return c.render()


def converge(name, head, sub, desc, left, target, foot=None, kind_t="emph"):
    H = max(300, 90 + len(left) * 64 + (30 if foot else 10))
    c = canvas(name, 960, H, head, desc)
    _bar_title(c, head, sub)
    mid = 72 + (len(left) * 64) / 2
    for i, it in enumerate(left):
        y = 74 + i * 64
        c.box(40, y, 380, 52, it[0], it[1] if len(it) > 1 else None, "node")
        c.arrow(420, y + 26, 560, mid)
    c.box(560, mid - 44, 360, 88, target[0], target[1] if len(target) > 1 else None, kind_t)
    if foot:
        c.text(480, H - 12, foot, "s")
    return c.render()


def routes(name, head, sub, desc, rows, foot=None):
    H = max(300, 84 + len(rows) * 84 + (30 if foot else 10))
    c = canvas(name, 960, H, head, desc)
    _bar_title(c, head, sub)
    for r, (label, steps) in enumerate(rows):
        y = 78 + r * 84
        c.box(24, y, 170, 62, label, None, "emph")
        n = len(steps)
        gap = 22
        bw = (960 - 24 - 214 - (n - 1) * gap) / n
        for k, st in enumerate(steps):
            x = 214 + k * (bw + gap)
            c.box(x, y, bw, 62, st, None, "node")
            if k < n - 1:
                c.arrow(x + bw, y + 31, x + bw + gap, y + 31)
    if foot:
        c.text(480, H - 12, foot, "s")
    return c.render()


def ruler(name, head, sub, desc, ticks, ranges, foot=None):
    """Log-scale frequency ruler. ticks: [(GHz, label, kind)], ranges: [(lo, hi, label, row, kind)]."""
    H = 120 + 52 * (1 + max([r[3] for r in ranges] + [0])) + 80
    c = canvas(name, 960, H, head, desc)
    _bar_title(c, head, sub)
    lo_f, hi_f = math.log10(0.3), math.log10(60)

    def X(f):
        return 40 + (math.log10(f) - lo_f) / (hi_f - lo_f) * 880

    ay = 96
    c.add(f'<line x1="40" y1="{ay}" x2="920" y2="{ay}" stroke="{PAL["line"]}" stroke-width="2"/>')
    for f, lab, kind in ticks:
        x = X(f)
        col = PAL["warn"] if kind == "warn" else PAL["g2"]
        c.add(f'<line x1="{x:.0f}" y1="{ay - 7}" x2="{x:.0f}" y2="{ay + 7}" stroke="{col}" stroke-width="2.4"/>')
        c.text(x, ay - 14, lab, "s")
    for lo, hi, lab, row, kind in ranges:
        x1, x2 = X(lo), X(hi)
        y = 120 + row * 52
        fill, stroke = {"node": (PAL["node"], PAL["node_s"]), "emph": (PAL["emph"], PAL["emph_s"]),
                        "warn": ("#2a2210", PAL["warn"]), "ok": ("#0f2a22", PAL["ok"])}[kind]
        c.add(f'<rect x="{x1:.0f}" y="{y}" width="{max(6, x2 - x1):.0f}" height="30" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>')
        tx = (x1 + x2) / 2
        if x2 - x1 < len(lab) * 6.6:
            c.text(x2 + 6, y + 20, lab, "l", "start") if x2 < 700 else c.text(x1 - 6, y + 20, lab, "l", "end")
        else:
            c.text(tx, y + 20, lab, "l")
    if foot:
        c.text(480, H - 12, foot, "s")
    return c.render()


DIAGRAMS = {}


def reg(fn, name, *a, **k):
    DIAGRAMS[name] = (lambda fn=fn, name=name, a=a, k=k: fn(name, *a, **k))


# ---------------------------------------------------------------- start-here
reg(cards, "start-here-status-chips.svg", "How to read the status labels", "Every page says what kind of material it explains",
    "Six status labels used on telcodex.io pages, from study report to unconfirmed, each with a one-line meaning.",
    [("Study", "Technical report. Findings are informative, not yet requirements.", "emph"),
     ("Normative", "Technical specification that defines behaviour or limits."),
     ("Stage 1", "Service requirements written from the user viewpoint."),
     ("Baseline", "5G and 5G-Advanced content that the 6G studies start from."),
     ("Legacy", "4G, 3G-era or IMS material that is still maintained."),
     ("Unconfirmed", "The supplied sources do not settle this point.", "warn")], cols=3)
reg(routes, "start-here-reading-routes.svg", "Three ways to read this site", "Pick the route that matches the time you have",
    "Three horizontal routes through the site: a ten minute tour, a system engineer route and a reference route.",
    [("10-minute tour", ["What is 6G?", "KPIs and targets", "5G core vs 6G core", "AI-native 6G"]),
     ("System route", ["Foundations", "Architecture", "Radio access", "Core and AI"]),
     ("Look-up route", ["Search", "A-Z index", "Spec lookup", "Glossary"])])

# ---------------------------------------------------------------- foundations
reg(cards, "foundations-two-studies.svg", "Two anchor studies", "6G foundations rest on one radio study and one service study",
    "Three columns: the radio scenarios and requirements study, the shared inputs to ITU-R, and the use case and service requirements study.",
    [("TR 38.914 (RAN)", "Radio scenarios, KPIs, architecture and operational requirements for the 6G radio.", "emph"),
     ("Shared direction", "Both reports align with ITU-R IMT-2030 work and the same six usage scenarios.", "node"),
     ("TR 22.870 (SA1)", "Use cases and stage 1 service requirements, grouped into consolidated requirements.", "emph")],
    cols=3, bh=110, foot="Both are studies, not specifications. No 6G system specification is in the supplied set.")
reg(ring, "what-is-6g-scenarios-ring.svg", "The six usage scenarios", "As listed in the 3GPP use case study",
    "A ring of six boxes around a centre box, one for each usage scenario of the 6G use case study.",
    "6G usage scenarios", ["Immersive communication", "Hyper reliable, low latency", "Massive communication",
                           "Ubiquitous connectivity", "AI and communication", "Integrated sensing and communication"])
reg(cards, "what-is-6g-principles.svg", "Four design principles", "Named in the study next to the usage scenarios",
    "Four boxes for sustainability, security and resilience, connecting the unconnected and ubiquitous intelligence.",
    [("Sustainability", "Energy and carbon become part of how service is judged."),
     ("Security and resilience", "Protection and continued operation under failure."),
     ("Connecting the unconnected", "Coverage for rural, remote and underserved places."),
     ("Ubiquitous intelligence", "AI available throughout the system and its services.")], cols=2, bh=76)
reg(flow, "releases-three-stages.svg", "The three-stage method", "From what the user needs to how bits are exchanged",
    "Three connected boxes: stage 1 service requirements, stage 2 architecture and procedures, stage 3 protocols.",
    [("Stage 1", "Service requirements. Mostly the 22 series."), ("Stage 2", "Architecture and procedures. Mostly the 23 series."),
     ("Stage 3", "Protocol detail. For example 24, 29 and the radio protocol specs.")], per_row=3, bh=100)
reg(cards, "spec-number-decoder.svg", "Spec number decoder", "What the series number in TS aa.bbb tells you",
    "A grid of twelve series numbers with a one-line meaning each, such as 22 service aspects and 38 New Radio.",
    [("21", "Requirements"), ("22", "Service aspects, stage 1"), ("23", "Technical realization, stage 2"), ("24", "UE to core signalling"),
     ("26", "Codecs"), ("28", "Management"), ("29", "Core network signalling"), ("32", "Charging"),
     ("33", "Security"), ("36", "LTE radio (E-UTRA)"), ("37", "Multi-RAT aspects"), ("38", "5G New Radio")], cols=4, bh=58,
    foot="The bbb part ranges as guidance: 800s are working reports, 900s are published reports.")
reg(cards, "tsg-wg-map.svg", "Who owns what", "Technical Specification Groups in the supplied set",
    "Three boxes for the RAN, SA and CT Technical Specification Groups with the kind of specifications each owns.",
    [("TSG RAN", "Radio access: 36 and 38 series, plus radio studies such as TR 38.914.", "emph"),
     ("TSG SA", "Services, architecture, security, management and charging: 21, 22, 23, 26, 28, 32, 33.", "node"),
     ("TSG CT", "Core network and terminals: signalling protocols such as the 24 and 29 series.", "node")],
    cols=3, bh=108, foot="Each group works through Working Groups; a Support Team manages the documents.")
reg(timeline, "timeline-study-milestones.svg", "Study milestones as stamped in the documents", "Dates come from document headers and change history",
    "A timeline of four document milestones from June 2025 to September 2026 for the radio and service studies.",
    [("Jun 2025", "TR 38.914 skeleton created"), ("Mar 2026", "TR 22.870 V20.0.0"),
     ("Jun 2026", "TR 38.914 v1.0.0 approved"), ("Sep 2026", "TR 38.914 V20.1.0")],
    foot="These are document stamps only. They are not a schedule for any commercial availability.")
reg(timeline, "timeline-release-stamps.svg", "Version stamps in the supplied set", "Release 20 studies and Release 21 stage 1 texts",
    "A timeline of four version stamps: working-methods report, use case study, radio study and Release 21 stage 1 specifications.",
    [("Dec 2025", "TR 21.900 V20.0.0"), ("Mar 2026", "TR 22.870 V20.0.0"),
     ("Sep 2026", "TR 38.914 V20.1.0"), ("Sep 2026", "Stage 1 specs V21.0.0")],
    foot="Release 21 stamps appear on eight stage 1 specifications; the set shows no later release.")
reg(cards, "standardization-who-does-what.svg", "Who studies what", "Groups that appear in the supplied documents",
    "Six boxes for the RAN, SA1, SA2, SA3, SA5 and CT groups with the topic area each covers.",
    [("RAN", "Radio scenarios, requirements, RF and RRM work.", "emph"), ("SA1", "Use cases and service requirements.", "emph"),
     ("SA2", "System architecture and procedures."), ("SA3", "Security and privacy studies."),
     ("SA5", "Management, charging and energy-efficiency work."), ("CT", "Core signalling protocols and interworking.")],
    cols=3, bh=76)
reg(flow, "standardization-study-to-spec.svg", "From study to specification", "Terms as defined in the working-methods report",
    "A chain of five steps: study item, technical report, work item, change requests and frozen or closed specification.",
    [("Study item", "Feasibility work"), ("Technical report", "Outcome of the study"), ("Work item", "Defines the normative job"),
     ("Change requests", "Edits under control"), ("Frozen, then closed", "Only fixes, then none")], per_row=5, bh=92)
reg(cards, "usage-scenarios-map.svg", "Scenarios and the 5G idea they extend", "Six usage scenarios in the use case study",
    "Six boxes, each a usage scenario with a note on the 5G scenario it expands or the new ground it covers.",
    [("Immersive communication", "Expands enhanced mobile broadband."), ("Hyper reliable, low latency", "Expands ultra-reliable low-latency."),
     ("Massive communication", "Extends massive machine-type."), ("Ubiquitous connectivity", "Rural, remote and indoor coverage."),
     ("AI and communication", "Network and AI serve each other.", "emph"), ("Sensing and communication", "Radio used to sense the world.", "emph")],
    cols=3, bh=76)
reg(bars, "use-case-clusters-bars.svg", "Use cases per cluster", "Counts as stated in the layout of the use case study",
    "A bar chart of use case counts: AI 62, industry 30, sensing 27, ubiquitous connectivity 21, immersive 19, other 5, massive 3.",
    [("AI", 62), ("Industry and verticals", 30), ("Integrated sensing", 27), ("Ubiquitous connectivity", 21),
     ("Immersive communication", 19), ("Other use cases", 5), ("Massive communication", 3)], " use cases",
    foot="Bar length is relative to the largest cluster.")
reg(cards, "key-6g-terms.svg", "Terms the study defines", "Eight of the defined terms in plain words",
    "Eight boxes naming defined terms such as AI Service, Computing Service, System Data, Intent and Network Digital Twin.",
    [("6G AI Service", "Training, management or inference offered by the network."), ("6G Computing Service", "Uses compute in a hosting environment."),
     ("6G System Data", "Data the system generates, apart from user traffic."), ("Intent", "Goals and limits without the how."),
     ("AI Agent", "Automated entity pursuing a goal for someone."), ("Network Digital Twin", "Virtual copy used to emulate part of a network."),
     ("Network Federation", "Autonomous 6G networks sharing resources."), ("Service Hosting Environment", "Operator-controlled place for hosted services.")],
    cols=4, bh=96)
reg(cards, "kpi-targets-overview.svg", "Headline KPI study targets", "Values quoted from the radio study; all are study targets",
    "Nine boxes with study targets: peak rates, spectral efficiency, user rate, latency, connection density, reliability, bandwidth, mobility interruption and positioning.",
    [("Peak data rate", "DL 36 and UL 18 Gbit/s"), ("Peak spectral efficiency", "DL 60 and UL 30 bit/s/Hz"),
     ("5th percentile user rate", "Dense urban: DL 300, UL 50 Mbit/s"),
     ("Latency", "User plane 4 ms or 1 ms; control 20 ms"), ("Connection density", "10^6 devices per km2"),
     ("Reliability", "1 - 10^-5 for 32 bytes in 1 ms"), ("Aggregated bandwidth", "At least 400 MHz"),
     ("Mobility interruption", "0 ms between TRxPs of one BS"), ("Positioning, horizontal", "0.75 m factory, 6 m urban macro")],
    cols=3, bh=70, foot="Study targets, not commitments. Conditions apply to each value.")
reg(bars, "kpi-latency-reliability.svg", "Latency study targets", "Milliseconds, unloaded conditions, as given in the radio study",
    "A bar chart of three latency study targets: 20 ms control plane, 4 ms user plane for the IC class and 1 ms for the HRLLC class.",
    [("Control plane", 20), ("User plane, IC", 4), ("User plane, HRLLC", 1)], " ms",
    foot="Reliability target in the same study: 1 - 10^-5 success for a 32-byte packet within 1 ms.")
reg(cards, "kpi-coverage-maxcl.svg", "Coverage study targets", "Maximum coupling loss (MaxCL) as a link-budget measure",
    "Three boxes: basic coverage of 143 dB, extended coverage of 153 dB and the link budget assumptions used.",
    [("Basic coverage: 143 dB", "DL 1 Mbps (2 Rx) or 250 kbps (1 Rx); UL 40 kbps.", "emph"),
     ("Extended coverage: 153 dB", "DL 100 kbps (2 Rx) or 25 kbps (1 Rx); UL 2 kbps.", "emph"),
     ("Assumptions", "UE 23 dBm, DL 46 dBm, BS noise figure 5 dB, UE noise figure 9 dB.")], cols=3, bh=104,
    foot="MaxCL is maximum transmit power minus receiver sensitivity. A higher figure means a harder link.")
reg(cards, "scenario-map.svg", "Fourteen evaluation scenarios", "Environments used to test radio proposals",
    "Fourteen small boxes naming the deployment scenarios, from indoor hotspot to single cell with large coverage.",
    [("Indoor hotspot",), ("Dense urban",), ("Rural",), ("Urban macro",), ("Sub-urban macro",), ("High speed train",), ("Extreme long distance",),
     ("Urban massive connection",), ("Air-to-ground",), ("Non-terrestrial",), ("Urban grid",), ("Highway",), ("Indoor factory",), ("Single large cell",)],
    cols=4, bh=44, foot="Scenarios are for evaluation only and do not mandate any deployment.")
reg(ruler, "scenario-frequency-bands.svg", "Carrier frequency proxies", "Log scale in GHz; proxies used for evaluation",
    "A logarithmic frequency ruler marking the proxy carriers around 0.7, 2, 4, 7, 15 and 30 GHz, with 15 GHz flagged as pending ITU-R.",
    [(0.7, "~0.7", "node"), (2, "~2", "node"), (4, "~4", "node"), (7, "~7", "node"), (15, "~15 pending", "warn"), (30, "~30", "node")],
    [(0.7, 15, "Macro layers (about 0.7 to 15 GHz)", 0, "node"), (4, 30, "Micro and indoor layers (about 4 to 30 GHz)", 1, "emph"),
     (15, 15.6, "15 GHz: pending ITU-R/WRC outcome", 2, "warn")],
    foot="Proxies are for evaluation. They do not allocate spectrum.")
reg(bars, "scenario-mobility-speeds.svg", "Maximum user speeds by scenario", "km/h, as listed in the scenario tables",
    "A bar chart of top speeds: indoor hotspot 3, rural 120, highway 200, high speed train 500 and air-to-ground 1500 km/h.",
    [("Indoor hotspot", 3), ("Rural (cars)", 120), ("Highway (top share)", 200), ("High speed train", 500), ("Air-to-ground", 1500)], " km/h",
    foot="Scenario parameters for evaluation. Some scenarios list several speed mixes.")
reg(hub, "features-map.svg", "Feature areas in the supplied sources", "Each area has its own pages on telcodex.io",
    "A hub with eight spokes: AI, sensing, ubiquitous connectivity, immersive, energy, resilience, digital twin and massive IoT.",
    "6G feature areas", ["AI and communication", "Integrated sensing", "Ubiquitous connectivity", "Immersive communication",
                         "Energy and sustainability", "Resilience", "Network digital twin", "Massive IoT"],
    foot="All are study-level in the supplied set unless a page says otherwise.")
reg(matrix, "features-status-matrix.svg", "Where each feature appears", "A tick means the supplied set has material at that level",
    "A matrix of seven feature areas against study report, stage 1 text and stage 2 or later baseline material.",
    ["AI and agents", "Sensing (ISAC)", "Ambient IoT", "Non-terrestrial access", "Energy efficiency", "Resilience", "Network digital twin"],
    ["Study report", "Stage 1 text", "Stage 2+ baseline"],
    [["yes", "yes", "yes"], ["yes", "yes", "-"], ["yes", "yes", "-"], ["yes", "yes", "yes"], ["yes", "yes", "yes"], ["yes", "yes", "yes"], ["yes", "yes", "-"]],
    foot="A dash means not found in the supplied summaries, not that it does not exist.")
reg(cards, "migration-paths.svg", "Moving from 5G to 6G radio", "Interworking statements in the radio and service studies",
    "Four boxes: standalone 6G radio, mobility with NR, mobility with LTE focused on IMS voice, and no interworking with 2G or 3G.",
    [("6G standalone RAN", "The radio study assumes a standalone design.", "emph"), ("With NR", "Inter-RAT mobility between 6G radio and NR.", "ok"),
     ("With LTE", "At least idle-mode mobility; connected 6G to 4G focused on IMS voice.", "ok"), ("2G and 3G", "No interworking is required.", "warn")],
    cols=2, bh=76)
reg(cards, "legacy-services-kept.svg", "Legacy services in the 6G studies", "Kept versus not required",
    "Eight boxes for legacy services to be supported and three for circuit-switched items that need not be supported.",
    [("Mission critical", None, "ok"), ("SMS and messaging", None, "ok"), ("IMS telephony", None, "ok"), ("Roaming", None, "ok"),
     ("Location, positioning", None, "ok"), ("Broadcast, multicast", None, "ok"), ("Emergency, warnings", None, "ok"), ("Lawful interception", None, "ok"),
     ("CS telephony", "Need not be supported", "warn"), ("CS fallback", "Need not be supported", "warn"), ("UTRAN CS continuity", "Not supported", "warn")],
    cols=4, bh=54)
reg(cards, "stage1-requirement-families.svg", "Four stage 1 baseline texts", "What each specification is about",
    "Four boxes for TS 22.261, TS 22.101, TS 22.011 and TS 22.268 with their themes.",
    [("TS 22.261", "5G service requirements: slicing, mobility, access, QoS, exposure, efficiency."),
     ("TS 22.101", "Service principles: shared networks, offload, efficient resource use."),
     ("TS 22.011", "Service accessibility: roaming, PLMN selection, access control."),
     ("TS 22.268", "Public warning system requirements.")], cols=2, bh=74,
    foot="22.011, 22.101 and 22.268 carry Release 21 stamps; 22.261 carries Release 20.")
reg(flow, "plmn-selection-flow.svg", "PLMN selection in outline", "A simplified reading of the accessibility specification",
    "Five steps: switch on, choose automatic or manual mode, pick from stored lists, register and keep trying periodically.",
    [("Switch on", "Last used mode is the default"), ("Mode", "Automatic or manual"), ("Stored lists", "Preferred networks first"),
     ("Register", "Location registration"), ("Keep trying", "Periodic attempts and reselection")], per_row=5, bh=92)
reg(flow, "pws-broadcast-concept.svg", "Public warning broadcast", "Concept only",
    "Four steps: warning provider, warning system in the core, broadcast to a notification area and presentation on the phone.",
    [("Warning provider", "Supplies text and area"), ("Warning system", "Core and cell broadcast functions"),
     ("Broadcast", "Cells in the notification area"), ("Phone", "Shows the alert without acknowledgement")], per_row=4, bh=92)

# ---------------------------------------------------------------- architecture
reg(stack, "architecture-layers.svg", "A layered reading of the system", "Conceptual layers; names are roles, not interfaces",
    "Five stacked layers: applications and exposure, control functions, user plane, access and management and data.",
    [("Applications and exposure", "Third parties reach network capabilities", "emph"), ("Control functions", "Access, session, policy and subscription roles", "node"),
     ("User plane", "Forwarding and anchoring of data", "node"), ("Access", "3GPP radio, non-3GPP, wireline, satellite", "node"),
     ("Management and data", "Operations, analytics and energy information", "node")])
reg(cards, "sba-bus-concept.svg", "Service-based idea", "Functions offer and consume services over one common fabric",
    "Eight network function boxes, such as AMF, SMF, PCF, UDM and NRF, sharing a common service-based bus.",
    [("AMF", "Access and mobility"), ("SMF", "Sessions"), ("PCF", "Policy"), ("UDM", "Subscriptions"),
     ("NRF", "Discovery"), ("NSSF", "Slice selection"), ("NEF", "Exposure"), ("AUSF", "Authentication")], cols=4, bh=58,
    foot="Any function can call another through the common framework; discovery finds the right instance.")
reg(converge, "access-types-converge.svg", "Many accesses, one core", "Access types in the 5G system architecture",
    "Four access types converge on one 5G core: 3GPP radio, non-3GPP, wireline and devices without 5G NAS.",
    [("3GPP radio", "NG-RAN and satellite"), ("Non-3GPP access", "Untrusted and trusted WLAN"), ("Wireline access", "Fixed network access"),
     ("N5CW devices", "Non-5G-capable over WLAN")], ("5G core", "Common control and user plane"))
reg(cards, "nf-roles-grid.svg", "Ten roles to know first", "Role names used throughout the architecture",
    "Ten boxes naming network function roles: AMF, SMF, UPF, PCF, UDM, AUSF, NRF, NSSF, NEF and NWDAF.",
    [("AMF", "Registration, mobility, reachability"), ("SMF", "PDU session management"), ("UPF", "Packet forwarding and anchoring"),
     ("PCF", "Policy rules"), ("UDM", "Subscription data"), ("AUSF", "Authentication server"), ("NRF", "Registry of NF instances"),
     ("NSSF", "Network slice selection"), ("NEF", "Exposure to third parties"), ("NWDAF", "Network data analytics")],
    cols=5, bh=76)
reg(cards, "procedure-families.svg", "Procedure families", "How the 5G procedures specification is organised",
    "Nine boxes grouping procedures: registration and mobility, sessions, handover, EPC interworking, exposure, policy, service framework, ATSSS and IoT.",
    [("Registration and mobility", "Connection management"), ("Sessions", "PDU session setup and change"), ("Handover", "Xn, N2 and inter-system"),
     ("EPC interworking", "With and without N26"), ("Exposure", "Events, AF influence, QoS"), ("Policy", "AM, SM and UE policy"),
     ("Service framework", "NRF, SCP, discovery"), ("ATSSS", "Multi-access PDU sessions"), ("Special services", "CIoT, timing, energy")],
    cols=3, bh=64)
reg(flow, "registration-flow-concept.svg", "Registration in outline", "Concept only; real procedures have many more steps",
    "Five steps: UE request, access node selects an AMF, authentication, subscription and policy retrieval, and acceptance.",
    [("UE request", "Registration request via radio"), ("AMF chosen", "Access node picks an AMF"), ("Authenticate", "Identity and keys checked"),
     ("Fetch data", "Subscription and policy"), ("Accept", "Registration area assigned")], per_row=5, bh=92)
reg(flow, "pdu-session-lifecycle.svg", "A data session over time", "Concept only",
    "Five steps: request, selection of session and user plane functions, tunnel set-up, data transfer and modify or release.",
    [("Request", "UE asks for a PDU session"), ("Select", "Session and user plane functions"), ("Set up", "Tunnels toward radio and data network"),
     ("Transfer", "QoS flows carry data"), ("Modify or release", "Changes or tear-down")], per_row=5, bh=92)
reg(cards, "core-5g-vs-6g-requirements.svg", "Side by side", "5G core today versus requirements named for 6G",
    "Eight boxes in two columns: five-G core features on the left and matching 6G requirements from the studies on the right.",
    [("5G: service-based functions", None, "node"), ("6G study: simpler network, fewer procedures", None, "emph"),
     ("5G: network slicing", None, "node"), ("6G study: slice enhancements, federation", None, "emph"),
     ("5G: exposure through NEF", None, "node"), ("6G study: System Data and information services", None, "emph"),
     ("5G: edge computing support", None, "node"), ("6G study: Computing Service in a hosting environment", None, "emph")],
    cols=2, bh=50, foot="No 6G core design is in the supplied set; the right column lists stated requirements only.")
reg(matrix, "sba-vs-requirements-matrix.svg", "Coverage by theme", "A tick means the supplied set has text on the theme",
    "A matrix of seven themes against the 5G core specifications and the 6G study requirements.",
    ["Network slicing", "Capability exposure", "Data and analytics", "AI agents and intent", "Compute hosting", "Network federation", "Local area networks"],
    ["5G core texts", "6G study text"],
    [["yes", "yes"], ["yes", "yes"], ["yes", "yes"], ["-", "yes"], ["yes", "yes"], ["-", "yes"], ["yes", "yes"]],
    foot="A dash means not found in the supplied 5G core summaries. Compute hosting in 5G refers to edge computing.", label_w=300)
reg(cards, "architecture-requirement-clusters.svg", "Requirement clusters", "Architecture-related requirements across the two studies",
    "Six boxes: simplification, flexible routing, service awareness, data and digital twin, autonomous management and access to partner networks.",
    [("Simplification", "Fewer signalling steps and faster set-up"), ("Flexible routing", "Traffic across several core networks of one PLMN"),
     ("Service awareness", "Adapt to application demand"), ("Data and twins", "Collection, exposure and digital twin use"),
     ("Autonomous management", "AI-enabled operations"), ("Partner access", "Services in partner networks")], cols=3, bh=80)
reg(hub, "open-interfaces-concept.svg", "Open interfaces named in the radio study", "Multi-vendor interworking as a requirement",
    "A central RAN box with four spokes: RAN to core, between RAN nodes, central and distributed unit split, and control and user plane separation.",
    "6G RAN", ["RAN to core", "Between RAN nodes", "CU and DU split", "CU-CP and CU-UP"],
    foot="Requirement, not a design. The 5G functional split is to be kept per the study.")
reg(cards, "epc-vs-5gc-roles.svg", "Roughly matching roles", "4G on the left of each box, 5G on the right",
    "Four boxes pairing 4G and 5G roles: MME with AMF, gateways with SMF and UPF, HSS with UDM, and bearers with QoS flows.",
    [("MME -> AMF", "Mobility and connection handling"), ("S-GW and P-GW -> SMF and UPF", "Session control and user plane split"),
     ("HSS -> UDM", "Subscription data"), ("EPS bearer -> QoS flow", "How traffic gets its quality")], cols=2, bh=74,
    foot="The mapping is approximate; the two systems differ in detail.")
reg(flow, "csfb-concept.svg", "Circuit-switched fallback", "Legacy voice path in 4G, concept only",
    "Five steps: phone on LTE, MME and MSC coordinate over SGs, move to a legacy cell, circuit-switched call, return to LTE.",
    [("On LTE", "Combined attach registers both domains"), ("Paging", "MME and MSC coordinate over SGs"), ("Fall back", "Phone moves to UTRAN or GERAN"),
     ("Call", "Circuit-switched voice"), ("Return", "Back to E-UTRAN afterwards")], per_row=5, bh=92)
reg(flow, "dns-selection-concept.svg", "DNS based node selection", "Concept only",
    "Four steps: request with an access point name, a DNS query built by the control node, a list of candidates and the chosen gateway.",
    [("Request", "Access point name and location"), ("Query", "Control node forms a DNS query"), ("Candidates", "DNS returns gateway records"),
     ("Choice", "Node picked by weight and capability")], per_row=4, bh=92)
reg(flow, "restoration-n4-concept.svg", "Restoration on the N4 link", "Concept only",
    "Four steps: heartbeat exchange between session and user plane functions, peer restart detected, sessions re-established and normal service.",
    [("Heartbeat", "SMF and UPF exchange messages"), ("Detect", "Silence or restart is noticed"), ("Recover", "Sessions released or rebuilt"),
     ("Normal", "Traffic flows again")], per_row=4, bh=92)
reg(cards, "failure-detection-concept.svg", "Ways failures are noticed", "Mechanisms named in the restoration specification",
    "Four boxes: heartbeat on N4, path monitoring on user plane tunnels, reselection on service-based interfaces and partial failure handling.",
    [("Heartbeat", "N4 between SMF and UPF"), ("Path monitoring", "User plane tunnels on N3 and N9"),
     ("Service reselection", "Pick another instance on SBI"), ("Partial failure", "Identify affected sessions by group")], cols=2, bh=74)
reg(cards, "resilience-requirements.svg", "Resilience requirement themes", "Study level, from the use case report",
    "Six boxes: less degradation, power outage handling, on-demand provisioning, disaster minimisation, signalling after failure and autonomous recovery.",
    [("Less degradation", "Abnormal user path conditions"), ("Power outage", "Regulated services keep working"), ("On-demand service", "Rollout and rollback in hours"),
     ("Disasters", "Keep disruption small"), ("Quiet recovery", "Less signalling after failure"), ("Self-healing", "Detect, isolate, recover")], cols=3, bh=76)

# ---------------------------------------------------------------- ran
reg(cards, "ran-spec-map.svg", "Where the radio topics live", "Specification families used on the RAN pages",
    "Seven boxes: scenarios study, UE RF, base station RF, radio resource management, mobility study, repeaters and IAB, and conformance testing.",
    [("TR 38.914", "Scenarios and requirements", "emph"), ("UE RF", "38.101 family and 38.307"), ("Base station RF", "38.104 and tests"),
     ("RRM", "TS 38.133"), ("Mobility", "TR 38.745 and RRM"), ("IAB and repeaters", "38.174 and 38.115-2"),
     ("Conformance", "38.508, 38.521, 38.522")], cols=4, bh=76)
reg(ruler, "spectrum-ranges-ruler.svg", "Frequency ranges mentioned", "Log scale in GHz, from the supplied radio reports",
    "A logarithmic frequency ruler with the terrestrial range of the radio study, NTN carriers, the 36 to 37 GHz protected band and the 37 to 40.5 GHz band.",
    [(0.41, "0.41", "node"), (2, "2", "node"), (7, "7", "node"), (15, "15", "warn"), (36, "36", "node"), (52.6, "52.6", "node")],
    [(0.41, 52.6, "Terrestrial range in the radio study: 410 MHz to 52.6 GHz", 0, "emph"),
     (1.5, 30, "NTN study carriers: about 1.5 to 30 GHz", 1, "node"),
     (36, 37, "EESS 36-37", 2, "ok"), (37, 40.5, "37-40.5 GHz", 3, "warn")],
    foot="No terahertz or sub-THz range appears in the supplied set.")
reg(flow, "coexistence-eess-concept.svg", "Protecting passive satellite sensing", "Unwanted emission limits in the 36 to 37 GHz band",
    "Three steps: transmitters operate at 37 to 40.5 GHz, unwanted emissions are limited to minus 13 dBm per MHz, and passive Earth sensing at 36 to 37 GHz is protected.",
    [("Operate at 37-40.5 GHz", "UE, base station, IAB and repeaters"), ("Limit emissions in 36-37 GHz", "-13 dBm/MHz and +7 dBm/GHz"),
     ("Protect EESS", "Passive Earth exploration sensing")], per_row=3, bh=100)
reg(flow, "hpue-coexistence-concept.svg", "High-power UE coexistence study", "Fixed wireless access with up to 32 dBm",
    "Four steps: high power UE with four transmit antennas, simulations in macro layouts, required adjacent channel leakage and agreed values.",
    [("HPUE, 32 dBm", "FWA with four Tx"), ("Simulate", "19 sites, 3 sectors; 2.6, 4, 7 GHz"), ("Derive ACLR", "Needed to protect neighbours"),
     ("Conclude", "FWA ACLR values agreed")], per_row=4, bh=92)
reg(cards, "ue-rf-spec-parts.svg", "UE RF specification parts", "Which text covers which case",
    "Five boxes: FR1 standalone, FR2 standalone, interworking, release-independent bands and capability overview.",
    [("TS 38.101-1", "FR1 standalone"), ("TS 38.101-2", "FR2 standalone"), ("TS 38.101-3", "FR1 and FR2 with other radios: EN-DC, NR-DC, V2X"),
     ("TS 38.307", "Release-independent bands"), ("TS 38.106", "Capability overview (limited summary)", "warn")], cols=3, bh=76)
reg(flow, "ue-power-concept.svg", "How UE transmit power is bounded", "Concept only",
    "Four steps: power class, maximum output power, reductions for waveform and band and the configured transmitted power.",
    [("Power class", "Sets the ceiling"), ("Maximum output", "Per class and band"), ("MPR and A-MPR", "Allowed reductions"), ("Configured power", "What is actually used")],
    per_row=4, bh=92)
reg(flow, "receiver-tests-concept.svg", "Receiver characteristics", "What the receiver chapters check",
    "Four steps: reference sensitivity, adjacent channel selectivity, blocking and spurious emissions.",
    [("Sensitivity", "Weakest signal still decoded"), ("Adjacent channel", "Neighbour channel tolerance"), ("Blocking", "Strong out-of-band signals"),
     ("Spurious", "Unwanted emissions from receiver")], per_row=4, bh=92)
reg(cards, "bs-types-concept.svg", "Four base station requirement sets", "Where requirements are defined",
    "Four boxes: type 1-C conducted FR1, type 1-H conducted and radiated FR1, type 1-O radiated FR1 and type 2-O radiated FR2.",
    [("BS type 1-C", "FR1, conducted at antenna connectors"), ("BS type 1-H", "FR1, conducted at array boundary and radiated"),
     ("BS type 1-O", "FR1, radiated only"), ("BS type 2-O", "FR2, radiated only")], cols=2, bh=74)
reg(cards, "conducted-vs-radiated.svg", "Conducted versus radiated", "Two ways to define and test a requirement",
    "Two boxes comparing conducted requirements measured at a connector with radiated requirements measured over the air.",
    [("Conducted", "Measured at a connector. Simple set-up, no antenna effects.", "node"),
     ("Radiated (OTA)", "Measured over the air at a reference boundary. Needed when antennas are integrated.", "emph")], cols=2, bh=100,
    foot="Test tolerances relax the minimum requirement to a test requirement.")
reg(stack, "bs-classes-ladder.svg", "Base station classes", "Five classes named in the base station specification",
    "Five stacked rows: wide area, medium range, local area, HAPS and air-to-ground base station classes.",
    [("Wide area", "Largest coverage", "node"), ("Medium range", None, "node"), ("Local area", "Smallest cells", "node"),
     ("HAPS", "High-altitude platform", "emph"), ("Air-to-ground", "Aircraft coverage", "emph")], row_h=44)
reg(cards, "rrm-state-map.svg", "RRM by connection state", "What the 38.133 chapters cover",
    "Three boxes: idle state reselection, inactive state with small data, and connected state mobility and signalling.",
    [("Idle", "Cell selection, reselection and idle measurements"), ("Inactive", "Mobility plus small data transmission"),
     ("Connected", "Handover, re-establishment, random access, L1 and L2 mobility, link monitoring")], cols=3, bh=108)
reg(flow, "measurement-gap-concept.svg", "Measurement gaps", "Concept only",
    "Four steps: data on the serving cell, a gap is configured, the UE measures another frequency or RAT, then returns.",
    [("Serving cell", "Data being exchanged"), ("Gap", "Short pause configured"), ("Measure", "Other frequency or RAT"), ("Return", "Resume on serving cell")],
    per_row=4, bh=92)
reg(cards, "rrm-variants-map.svg", "Variants with their own RRM text", "Appearing in the contents of TS 38.133",
    "Eight boxes: RedCap, NTN, ATG, low-power wake-up receiver, sidelink V2X, SBFD, NR-DC and multi-USIM.",
    [("RedCap", None), ("NTN", None), ("ATG", None), ("LP-WUR", None), ("Sidelink V2X", None), ("SBFD", None), ("NR-DC", None), ("Multi-USIM gaps", None)],
    cols=4, bh=52)
reg(flow, "ltm-concept-flow.svg", "Lower-layer triggered mobility", "Concept only",
    "Four steps: UE measures candidates, network prepares cells ahead, lower-layer signal triggers the switch, UE continues on the new cell.",
    [("Measure", "Candidate cells reported"), ("Prepare", "Cells configured ahead"), ("Trigger", "L1 or L2 signalling"), ("Continue", "UE on the new cell")],
    per_row=4, bh=92)
reg(cards, "handover-types-compare.svg", "Mobility tools in the RRM tests", "One line each",
    "Five boxes: conditional handover, conditional PSCell change, LTM, dual active protocol stack handover and redirection.",
    [("Conditional handover", "Executed when a condition is met"), ("Conditional PSCell change", "Same idea for the secondary cell group"),
     ("LTM", "Triggered by lower-layer signalling"), ("DAPS", "Keeps source link during the switch"),
     ("Redirection", "Network points UE to another frequency")], cols=3, bh=76)
reg(matrix, "feature-families-matrix.svg", "Where families appear", "A tick means the supplied summaries mention it in that specification family",
    "A matrix of ten radio feature families against UE RF, RRM and base station specifications.",
    ["Carrier aggregation", "Dual connectivity", "Supplementary uplink", "UL MIMO", "Sidelink V2X", "RedCap", "LP-WUS/WUR", "NTN", "ATG", "SBFD"],
    ["UE RF", "RRM", "BS RF"],
    [["yes", "yes", "yes"], ["yes", "yes", "-"], ["yes", "-", "yes"], ["yes", "-", "-"], ["yes", "yes", "-"], ["yes", "yes", "-"], ["yes", "yes", "-"],
     ["yes", "yes", "-"], ["yes", "yes", "yes"], ["-", "yes", "yes"]],
    foot="A dash means not confirmed in the supplied summaries.")
reg(hub, "feature-family-map.svg", "Radio feature families", "Cross-cutting capabilities that appear in several specifications",
    "A hub with eight spokes: carrier aggregation, dual connectivity, sidelink, reduced capability, low-power wake-up, NTN and ATG, duplex evolution and repeaters with IAB.",
    "Radio feature families", ["Carrier aggregation", "Dual connectivity", "Sidelink V2X", "Reduced capability", "Low-power wake-up", "NTN and ATG", "Full-duplex style SBFD", "Repeaters and IAB"])
reg(cards, "iab-node-model.svg", "IAB node model", "One node plays two radio roles",
    "Three boxes: parent node, an IAB node containing a mobile termination and a distributed unit, and the UEs it serves.",
    [("Parent node", "Donor or upstream IAB node"), ("IAB node", "IAB-MT faces the parent; IAB-DU serves children and UEs", "emph"), ("UEs and child nodes", "Served by the IAB-DU")],
    cols=3, bh=100)
reg(cards, "repeater-types.svg", "Repeater types in the test specification", "Equipment types named in the radiated test text",
    "Three boxes: RF repeater type 2-O, NCR type 1-H and NCR type 2-O.",
    [("RF repeater 2-O", "Radiated requirements only, FR2"), ("NCR 1-H", "Network-controlled repeater, conducted and radiated, FR1"),
     ("NCR 2-O", "Network-controlled repeater, radiated only, FR2")], cols=3, bh=96)
reg(cards, "lte-ue-rf-parts.svg", "LTE UE RF text", "Four part files plus a release-independent companion",
    "Five boxes: general requirements, transmitter and receiver, performance, annexes and TS 36.307.",
    [("General", "Scope, bands, channels"), ("Tx and Rx", "RF requirements"), ("Performance", "Receiver performance"), ("Annexes", "Channels and test material"),
     ("TS 36.307", "Release-independent bands and features")], cols=3, bh=68)
reg(flow, "release-independent-bands.svg", "Release-independent features", "Mechanism described for both LTE and NR",
    "Three steps: a feature is introduced in a release, it applies back to an earlier release, and the companion specification points to the defining text.",
    [("Introduced in release N", "Requirements defined there"), ("Applies from release M", "M is earlier than N"), ("Pointer text", "Earlier specs stay untouched")],
    per_row=3, bh=96)
reg(stack, "conformance-pyramid.svg", "Conformance building blocks", "From shared set-up to individual tests",
    "Four stacked layers: applicability, test cases, test-point derivation and common test environment.",
    [("Applicability", "Which tests apply to a UE (TS 38.522)", "emph"), ("Test cases", "RF tests (TS 38.521 series)", "node"),
     ("Test points", "How points were derived (TR 38.905)", "node"), ("Common environment", "Default settings and states (TS 38.508)", "node")])
reg(flow, "test-setup-concept.svg", "A test set-up", "Concept only",
    "Four steps: test system emulates a network, UE under test, measurement equipment and verdict with tolerance.",
    [("Test system", "Emulates the network"), ("UE under test", "In a defined state"), ("Measure", "Power, quality, sensitivity"), ("Verdict", "Compared with test limits")],
    per_row=4, bh=92)
reg(flow, "applicability-flow.svg", "Which test applies?", "Concept only",
    "Five steps: UE declares capabilities, applicability tables are checked, test points are selected, tests run and results are compared with tolerances.",
    [("Declare", "Capabilities in the ICS"), ("Check", "Applicability tables"), ("Select", "Test points"), ("Run", "Test cases"), ("Judge", "Limits with tolerance")],
    per_row=5, bh=92)

# ---------------------------------------------------------------- energy
reg(cards, "energy-requirements-map.svg", "Energy as a service criterion", "Topics in the Release 20 energy study",
    "Six boxes: carbon-aware service options, UE energy saving, carbon footprint exposure, energy supply mix, tolerance to QoS reduction and green delivery.",
    [("Carbon-aware options", "Energy information in service choices"), ("UE energy saving", "Service options that save battery"),
     ("Footprint exposure", "Subscriber carbon information"), ("Energy supply mix", "Adjust service to supply"),
     ("Tolerance to QoS change", "Trade quality for energy"), ("Green delivery", "Non-time-critical content")], cols=3, bh=76)
reg(flow, "energy-kpi-concept.svg", "Energy efficiency as a ratio", "Definitions as used in the management specification",
    "Three boxes: energy consumption as power over time, energy efficiency as performance over energy, and a radio study KPI for relative savings at a given load.",
    [("Energy consumption", "Power integrated over time"), ("Energy efficiency", "Performance divided by energy consumption"),
     ("Radio KPI", "Relative saving at the same load, including unloaded")], per_row=3, bh=100)
reg(cards, "energy-ese-architecture.svg", "Energy saving enablement service", "A service layer for vertical applications",
    "Three boxes: application client and server, the energy saving server and client functions, and network energy information sources.",
    [("Vertical application", "Wants energy data and status"), ("ESE server and client", "Collects, processes and reports", "emph"),
     ("Energy sources", "Core energy information and management measurements")], cols=3, bh=100)
reg(flow, "energy-data-flow.svg", "Application energy information", "Concept only",
    "Four steps: provisioning by the service provider, network energy collected, application server energy collected and collated results exposed.",
    [("Provision", "Provider sets what to collect"), ("Network energy", "From the energy information function"),
     ("App energy", "From the application server"), ("Collate and expose", "Combined view for the provider")], per_row=4, bh=92)
reg(cards, "energy-saving-states.svg", "Energy saving tools", "Examples from the energy-efficiency management specification",
    "Six boxes: capacity booster cells, off-peak edge UPF switch-off, multi-carrier grouping, compensation, rationing information and intent-driven RAN saving.",
    [("Capacity booster cells", "Switch off when not needed"), ("Edge UPF off-peak", "Switch off in quiet hours"), ("Carrier grouping", "Order of deactivation"),
     ("Compensation", "Cover gaps from switched-off cells"), ("Rationing", "Energy limits managed"), ("Intent-driven", "Goals drive RAN saving")], cols=3, bh=76)
