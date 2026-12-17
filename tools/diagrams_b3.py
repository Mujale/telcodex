"""BATCH-3 diagrams (ntn, sensing, iot, voice, verticals, media).

Original, simplified concept pictures built from the generic layouts of diagrams_b1 on svgkit
primitives. None of them reproduces or re-lays-out any specification figure; they show roles and
relationships only. Numbers shown are taken from the supplied summaries and labelled as such.
"""
from diagrams_b1 import cards, flow, hub, ring, stack, routes, matrix, converge, timeline, bars

DIAGRAMS = {}


def reg(fn, name, *a, **k):
    DIAGRAMS[name] = (lambda fn=fn, name=name, a=a, k=k: fn(name, *a, **k))


# ------------------------------------------------------------------ ntn
reg(flow, "ntn-architecture-concept.svg", "Satellite access in one picture", "Service link, feeder link and the ground side",
    "A device connects over a service link to a satellite, which connects over a feeder link to a ground gateway and the core.",
    [("Device", "Talks over the service link.", "emph"), ("Satellite", "Transparent or regenerative payload."), ("Ground gateway", "End of the feeder link."), ("Core network", "Same 5G core.", "ok")],
    per_row=4, bh=92, foot="Transparent: radio node on the ground. Regenerative: radio node on board.")
reg(stack, "ntn-orbits-ladder.svg", "Orbit families in the 6G radio study", "From very low Earth orbit up to the geostationary orbit",
    "A ladder of orbit families: very low Earth orbit, low Earth orbit, medium Earth orbit and geostationary orbit.",
    [("GSO / geostationary", "Highest orbit in the list", "node"), ("MEO / medium", "Between low and geostationary", "node"),
     ("LEO / low", "Includes the 600 km and 1200 km examples", "emph"), ("VLEO / very low", "Lowest orbit in the list", "node")],
    foot="Ladder is qualitative. Study scenario also covers HAPS.", row_h=50)
reg(flow, "tn-ntn-handover-concept.svg", "Moving between ground and satellite", "Three kinds of movement named in the sources",
    "Idle reselection, connected handover and access choice between a ground cell and a satellite cell.",
    [("Idle: reselection", "Pick a better cell.", "emph"), ("Connected: handover", "Move the session, also conditional."), ("Access choice", "Ground or satellite for one service.", "ok")],
    per_row=3, bh=96, foot="Tested through the RRM requirements, not through planning rules.")
reg(cards, "multi-orbit-continuity.svg", "Continuity across orbit layers", "Use cases of the phase 4 satellite study",
    "Four boxes: service continuity, switching in remote areas, traffic distribution and combined ground and multi-orbit access.",
    [("Service continuity", "Keep the session when the orbit layer changes.", "emph"), ("Remote-area switching", "Choose between orbit networks."),
     ("Traffic distribution", "Spread traffic over several orbits."), ("Ground plus orbits", "Combine terrestrial and satellite access.")], cols=4, bh=110)
reg(matrix, "ntn-spec-family.svg", "Four specifications in a grid", "NR and LTE, device and satellite access node",
    "A two by two grid: NR device TS 38.101-5, NR satellite node TS 38.108, LTE device TS 36.102, LTE satellite node TS 36.108.",
    ["NR", "LTE"], ["Device", "Satellite access node"],
    [["TS 38.101-5", "TS 38.108"], ["TS 36.102", "TS 36.108"]],
    foot="TR 38.863 and TR 36.764 are the studies behind the limits.", label_w=140)
reg(cards, "san-types-concept.svg", "Satellite access node types", "Where the requirements are defined",
    "Three boxes: type 1-H with connector and radiated points, type 1-O with radiated points only and type 2-O.",
    [("Type 1-H", "Conducted at connectors plus over the air.", "node"), ("Type 1-O", "Over the air only.", "node"), ("Type 2-O", "Named in the NR document.", "node"),
     ("Class: GEO", "Geostationary satellite.", "emph"), ("Class: LEO", "Low orbit, 600 km or 1200 km in LTE text.", "emph")], cols=5, bh=120)
reg(cards, "ntn-bands-concept.svg", "Satellite band families", "Numbered downward from 256",
    "Three boxes: NR range FR1-NTN, NR range FR2-NTN and the LTE satellite bands.",
    [("FR1-NTN", "410 MHz to 14500 MHz, n256 downward.", "node"), ("FR2-NTN", "10700 MHz to 30000 MHz, up to n512.", "node"),
     ("LTE satellite bands", "Numbered down from 256, with band 249 TDD and 246 broadcast.", "emph")], cols=3, bh=110)
reg(flow, "gnss-loss-concept.svg", "When satellite positioning is lost", "What the device can no longer do",
    "Without a position the device cannot predict delay and frequency shift, so uplink arrives at the wrong time and frequency.",
    [("Position lost", "Jamming, blockage or poor geometry.", "warn"), ("No pre-compensation", "Delay and Doppler unknown."), ("Uplink misaligned", "Wrong time and frequency at the satellite."), ("Study response", "Assistance, stored location, new procedures.", "ok")],
    per_row=4, bh=100)
reg(cards, "initial-access-solution-families.svg", "Three solution families", "Initial access without a position",
    "Preamble changes, uncertainty reduction with pre-compensation and implementation-based approaches.",
    [("Group 1", "Change random access, for example several preambles.", "emph"), ("Group 2", "Reduce uncertainty and pre-compensate.", "emph"), ("Group 3", "Implementation-based.", "node")], cols=3, bh=110,
    foot="Solutions are numbered 1A-1G, 2A-2F and 3 in the study.")
reg(hub, "satellite-use-case-map.svg", "Satellite use cases by theme", "Phase 4 study",
    "A hub with themes: voice and notification, public safety, multi-orbit access, relay nodes and broadcast.",
    "Satellite use cases", ["Voice and notification", "Public safety", "Multi-orbit access", "Mobile base station relay", "Broadcast and warning"])
reg(flow, "multi-orbit-switch.svg", "Switching between orbit layers", "A device picks the better link",
    "The device monitors a low-orbit link and a geostationary link and switches when conditions change.",
    [("Low-orbit link", "Lower delay.", "emph"), ("Monitor", "Check link conditions."), ("Switch", "Move to the better layer."), ("Geostationary link", "Wide coverage.", "ok")], per_row=4, bh=92)
reg(hub, "mbsr-concept.svg", "A relay with several backhaul options", "Mobile base station relay",
    "A moving relay node connected to low-orbit, geostationary and ground backhaul links.",
    "Mobile relay node", ["Low-orbit satellite", "Geostationary satellite", "Ground link", "Served devices"])
reg(flow, "satellite-ims-voice-path.svg", "Voice path for narrowband satellite access", "Studied architecture",
    "Device to satellite to ground station to the EPC and IMS.",
    [("Device", "Narrowband IoT access.", "emph"), ("Geostationary satellite", "Long delay."), ("EPC", "Default bearer carries voice and signalling."), ("IMS", "Call control.", "ok")], per_row=4, bh=100)
reg(cards, "ulbc-concept.svg", "Two limits for a satellite codec", "Delay and bit rate",
    "Delay of about 250 to 280 ms of propagation plus bundling, and a kilobit-scale bit rate.",
    [("Delay", "Propagation plus 80, 160 or 320 ms bundling.", "warn"), ("Bit rate", "Roughly 1 to 5 kbit/s from simulated block sizes.", "warn"), ("Codec study", "Asks if a new ultra-low bit rate codec is needed.", "emph")], cols=3, bh=110)
reg(cards, "saf-nas-security.svg", "Separate counters per satellite", "Store-and-forward NAS security",
    "A device, two satellites with their own counters and a ground node that keeps them in step.",
    [("Device", "Keeps counters per satellite.", "emph"), ("Satellite A", "Own counter pair.", "node"), ("Satellite B", "Own counter pair.", "node"), ("Ground node", "Synchronises and re-runs authentication.", "ok")], cols=4, bh=100)
# ------------------------------------------------------------------ sensing
reg(flow, "isac-concept.svg", "Sensing from radio signals", "The echo carries the information",
    "A node sends a signal, an object reflects it and a receiver turns the echo into a result.",
    [("Transmitter", "Sends a radio signal.", "emph"), ("Object", "Reflects or scatters it."), ("Receiver", "Measures the echo."), ("Result", "Position, speed, distance.", "ok")], per_row=4, bh=92,
    foot="The object does not need to be a network user.")
reg(hub, "isac-page-map.svg", "The sensing section", "Hub and five pages",
    "Hub with explainer, requirements, architecture, security and charging, and positioning pages.",
    "ISAC hub", ["ISAC explained", "Service requirements", "Architecture", "Security, privacy, charging", "Positioning and location"])
reg(cards, "sensing-modes.svg", "Three arrangements", "Transmitter and receiver",
    "Monostatic uses one node, bistatic uses two nodes and multistatic uses several.",
    [("Monostatic", "One node sends and receives.", "node"), ("Bistatic", "One sends, another receives.", "node"), ("Multistatic", "Several senders or receivers cooperate.", "emph")], cols=3, bh=104)
reg(flow, "isac-how-it-works.svg", "From request to result", "Sensing function in the middle",
    "Application, sensing function, gNB entities and result delivery.",
    [("Application", "Asks for an area and time.", "emph"), ("Sensing function", "Authorises, selects gNBs."), ("gNB sensing entities", "Collect sensing data."), ("Result", "One-time, periodic or event.", "ok")], per_row=4, bh=100)
reg(cards, "service-categories-map.svg", "Requirement areas of stage 1", "TS 22.137 structure",
    "Tiles: operation modes, configuration and authorisation, exposure, security and privacy, charging and KPIs.",
    [("Operation modes", "Mono, bi, multistatic."), ("Configuration", "Authorise and revoke transmitters and receivers."), ("Exposure", "Requests and results for third parties."),
     ("Security and privacy", "Protect data and identities.", "emph"), ("Charging", "For example by KPI and duration."), ("KPIs and categories", "Seven categories.", "emph")], cols=3, bh=84)
reg(flow, "sensing-exposure-flow.svg", "The exposure pattern", "Third party to results",
    "A third party requests sensing, the network authorises and senses, and results return with context.",
    [("Third party", "Parameters: area, rate, KPIs.", "emph"), ("Authorise", "Check the request."), ("Sense", "Network collects data."), ("Result with context", "Reported when conditions are met.", "ok")], per_row=4, bh=96)
reg(bars, "sensing-kpis-concept.svg", "Service categories per group", "How many of the seven categories fall in each group",
    "Bars: object detection and tracking has four categories, environment monitoring one and motion monitoring two.",
    [("Object detection and tracking", 4), ("Environment monitoring", 1), ("Motion monitoring", 2)], unit=" categories",
    foot="Counts only; targets are in the specification table.")
reg(hub, "isac-architecture-concept.svg", "Functions in the sensing architecture", "Release 20 view",
    "Sensing function in the centre with exposure function, application function, repository function and gNB entities.",
    "Sensing function (SenF)", ["NEF", "Application function", "NRF", "gNB sensing entity", "Trusted-domain AF"])
reg(flow, "sensing-session-flow.svg", "Establishing a sensing session", "Subscribe, authorise, select, report",
    "Subscribe, authorise, select gNBs, generate result and notify.",
    [("Subscribe", "AF or NEF to SenF.", "emph"), ("Authorise", "Type, area, time."), ("Select gNBs", "Candidate list."), ("Generate result", "Combine sensing data."), ("Notify", "Result or status.", "ok")], per_row=5, bh=96)
reg(cards, "sensing-for-verticals.svg", "Sensing results for verticals", "TR 23.700-15 key issues",
    "Common enabler, drone services, spatial maps and high-definition maps.",
    [("Common enabler", "Expose and enrich results.", "emph"), ("Drone services", "Tracking, detect and avoid, no-drone zones."), ("Spatial maps", "Presence and localisation."), ("HD maps for V2X", "Vehicles without modules.")], cols=4, bh=104)
reg(hub, "sensing-threat-map.svg", "Five threat areas", "Security study for sensing",
    "Authorisation, operations security, privacy, active attacks and unauthorised passive sensing.",
    "Sensing security", ["Authorisation and exposure", "Operation security", "Privacy", "Active attacks", "Passive sensing"])
reg(flow, "sensing-charging-flow.svg", "Charging around a request", "Five use cases",
    "Request and result, performance parameters, data, cancellation and quality target.",
    [("Request and result", "Converged charging.", "emph"), ("Performance", "Accuracy and detection."), ("Sensing data", "Duration or volume."), ("Cancellation", "By AF or network."), ("Quality target", "SenF checks it.", "ok")], per_row=5, bh=96,
    foot="Charged party: consumer. Charging party: operator.")
reg(cards, "positioning-methods-concept.svg", "Families of positioning", "Where the position comes from",
    "Radio measurements, satellite navigation and sidelink ranging.",
    [("Radio-based", "Measurements by the radio network.", "node"), ("Satellite navigation", "Assisted by the network.", "node"), ("Sidelink ranging", "Between nearby devices; key service in TS 29.586.", "emph")], cols=3, bh=104)
reg(stack, "lcs-up-stack-concept.svg", "User plane location stack", "Device to location function",
    "Positioning messages over a secured connection over a data session.",
    [("LCS-UPP positioning messages", "Device and location function", "emph"), ("UPP-CM connection management", "Binding and release", "node"), ("TLS secured connection", "Protects the exchange", "node"), ("Data session", "Provided by the 5G system", "zone")], row_h=48)
# ------------------------------------------------------------------ iot
reg(flow, "aiot-concept.svg", "Readers, devices and the core", "Ambient IoT in one picture",
    "An energy source and reader serve small devices, with results flowing to a core function.",
    [("Energy source", "Radio, light, motion or heat.", "emph"), ("Reader", "RAN node or device."), ("AIoT device", "Harvests energy, replies."), ("Core function", "Inventory and command.", "ok")], per_row=4, bh=96)
reg(hub, "aiot-page-map.svg", "The IoT section", "Hub and four pages",
    "Hub with architecture, radio study, security and data, and small data pages.",
    "Ambient IoT hub", ["AIoT architecture", "AIoT radio study", "Security and data", "Small data and personal IoT"])
reg(hub, "aiot-system-architecture.svg", "Core functions for ambient IoT", "TS 23.369 view",
    "AIoT function in the centre with the radio network, AMF, NEF, NRF and data management function.",
    "AIoT function (AIOTF)", ["NG-RAN reader", "AMF", "NEF", "NRF", "Data management (ADM)"])
reg(flow, "aiot-services-flow.svg", "An inventory request", "Start to aggregated results",
    "Application request, authorisation, reader selection, reading and aggregated results.",
    [("Request", "Application asks via NEF.", "emph"), ("Authorise", "AIoT function checks."), ("Select readers", "Assistance to the radio network."), ("Read devices", "Identifiers collected."), ("Results", "Aggregated and reported.", "ok")], per_row=5, bh=96)
reg(stack, "aiot-enablement-layers.svg", "Where the enablement layer sits", "Three layers",
    "Applications on top, enablement layer in the middle and system AIoT services below.",
    [("Third-party applications", "Think in objects and events", "node"), ("AIoT enablement layer (TS 23.370)", "Scenarios, monitoring, statistics, history", "emph"), ("System AIoT services (TS 23.369)", "Inventory, command, container transfer", "node")], row_h=54)
reg(matrix, "aiot-device-types.svg", "Device classes", "Radio study",
    "Table of Device 1, 2a, 2b and C with power, amplification and how the return signal is produced.",
    ["Device 1", "Device 2a", "Device 2b", "Device C"], ["Peak power", "Return signal"],
    [["about 1 uW", "external carrier"], ["few hundred uW", "external carrier"], ["few hundred uW", "self-generated"], ["1 to 10 mW", "self-generated"]],
    foot="Values as given in the radio study summary.", label_w=160)
reg(cards, "aiot-link-directions.svg", "Two link directions", "Reader and device",
    "Reader to device and device to reader, with an external carrier wave option.",
    [("Reader to device", "Carries commands and a carrier.", "emph"), ("Device to reader", "Backscatter or self-generated reply.", "emph"), ("External carrier wave", "Supplied by another node for some devices.", "node")], cols=3, bh=104)
reg(cards, "aiot-coexistence.svg", "Coexistence arrangements", "Spectrum placement",
    "Ambient IoT in-band with NR, in a guard band or standalone.",
    [("In-band with NR", "Shares a carrier.", "node"), ("Guard band", "Beside NR or LTE.", "node"), ("Standalone", "Its own spectrum.", "node")], cols=3, bh=104, foot="FR1 licensed FDD in the study.")
reg(hub, "aiot-threat-map.svg", "Five key issues", "TR 33.714",
    "Intermediate reader, device authentication, data protection, identifier protection and paging amplification.",
    "AIoT security", ["Reader authorisation", "Device authentication", "Information protection", "Identifier protection", "Paging amplification"])
reg(cards, "aiot-data-storage-concept.svg", "Identifiers and stored data", "Two approaches plus the repository",
    "Stored temporary identifiers, Bloom filter group paging and the data repository holding profiles.",
    [("Stored temporary ID", "Device keeps an identifier.", "node"), ("Bloom filter paging", "Group paging without naming devices.", "node"), ("Data repository", "Profiles, AF authorisation, identifier info.", "emph")], cols=3, bh=104)
reg(hub, "msgin5g-concept.svg", "Servers and gateways", "MSGin5G",
    "Messaging server with application servers and three gateways.",
    "MSGin5G server", ["Application server", "Legacy 3GPP gateway", "Non-3GPP gateway", "Broadcast gateway"])
reg(cards, "small-data-paths.svg", "Three ways to move small data", "Compared",
    "Messaging service, non-IP delivery and personal network gateway.",
    [("Messaging service", "Server and gateways, several models.", "emph"), ("Non-IP delivery", "Skips IP headers for small payloads.", "node"), ("Personal IoT network", "Gateway element links to 5G.", "node")], cols=3, bh=104)
reg(hub, "pin-architecture-concept.svg", "A personal IoT network", "Elements and server",
    "Management element and gateway element in a personal network with a server in the data network.",
    "Personal IoT network", ["Management element (PEMC)", "Gateway element (PEGC)", "Other elements", "PIN server"])
# ------------------------------------------------------------------ voice
reg(stack, "ims-layers-concept.svg", "IMS above any access", "Three layers",
    "Access networks at the bottom, IP connectivity above and IMS control with application servers on top.",
    [("IMS control and application servers", "Registration, sessions, services", "emph"), ("IP connectivity", "Bearers and quality of service", "node"), ("Access networks", "NR, LTE, fixed, satellite", "zone")], row_h=54)
reg(hub, "ims-page-map.svg", "The voice and messaging section", "Hub and four pages",
    "Hub with architecture and security, restoration, MMTel and media, and SMS and messaging.",
    "IMS hub", ["Architecture and security", "Restoration", "MMTel and media handling", "SMS and messaging"])
reg(cards, "ims-entities-concept.svg", "Main IMS functions", "Release 20",
    "Proxy, interrogating and serving session control functions, subscriber database, application servers and media resources.",
    [("P-CSCF", "First contact point.", "node"), ("I-CSCF", "Home network entry.", "node"), ("S-CSCF", "Serving function.", "emph"), ("HSS", "Subscriber data.", "node"), ("Application servers", "Run services.", "node"), ("MRF", "Conferences and announcements.", "node")], cols=3, bh=84)
reg(flow, "ims-registration-concept.svg", "The idea of registration", "Simplified",
    "Device to proxy, interrogating function, serving function and subscriber database.",
    [("Device", "Sends registration.", "emph"), ("P-CSCF", "Forwards it."), ("I-CSCF + HSS", "Finds a serving function."), ("S-CSCF", "Registers the user.", "ok")], per_row=4, bh=92)
reg(cards, "ims-security-associations.svg", "Protecting IMS access", "Signalling and media",
    "Authentication, IPsec protection of signalling, topology hiding and media security.",
    [("IMS AKA", "Authenticate user and network.", "emph"), ("IPsec protection", "Device to proxy signalling.", "node"), ("Topology hiding", "Keep network structure private.", "node"), ("Media security", "SRTP, TLS, DTLS.", "node")], cols=4, bh=100,
    foot="TS 33.203 describes five security associations.")
reg(flow, "ims-restoration-flow.svg", "Restoring a serving function", "Registration case",
    "Failure detected, new serving function assigned, registration continues.",
    [("Failure", "Serving function does not answer.", "warn"), ("Ask HSS", "Capabilities for reselection."), ("Reassign", "New serving function."), ("Registration continues", "State rebuilt.", "ok")], per_row=4, bh=96)
reg(cards, "pcscf-failure-options.svg", "Options for proxy recovery", "TS 23.380",
    "Inform the device, keep-alive, subscriber-database based and policy-function based restoration.",
    [("Inform the device", "Tell it the proxy failed.", "node"), ("Keep-alive", "Device notices itself.", "node"), ("HSS-based", "3GPP access.", "emph"), ("Policy-based", "Policy function drives it.", "emph")], cols=4, bh=100)
reg(cards, "ims-resiliency-solutions.svg", "Seven candidate solutions", "Who detects the failure",
    "Device back-off, proxy notification, session release, access restriction, indication at session setup, exceptional handling and a mobile-originated variant.",
    [("Back-off timer", "Device detects.", "node"), ("Notification", "Via configuration options.", "node"), ("Session release", "By the session function.", "node"), ("Access restriction", "Dedicated access category.", "node"),
     ("Setup indication", "In session establishment.", "node"), ("Exceptional handling", "Configuration options.", "node"), ("MO-based recovery", "Variant of release.", "node")], cols=4, bh=84)
reg(stack, "mmtel-service-stack.svg", "Layers of the telephony service", "From user to signalling",
    "User-visible service, supplementary services, media handling and IMS signalling.",
    [("Multimedia telephony service", "Speech, video, text", "emph"), ("Supplementary services", "Diversion, waiting, hold, barring, conference", "node"), ("Media handling (TS 26.114)", "Codecs, negotiation, adaptation", "node"), ("IMS signalling", "SIP and session description", "zone")], row_h=48)
reg(flow, "sdp-negotiation-concept.svg", "Negotiating media", "Offer and answer",
    "Offer lists codecs and bandwidth, answer selects, then media flows.",
    [("Offer", "Codecs, bandwidth, quality.", "emph"), ("Answer", "Selection that fits both."), ("Media flows", "RTP with adaptation.", "ok")], per_row=3, bh=96)
reg(flow, "data-channel-concept.svg", "A data channel beside a call", "MMTel with data channel",
    "Audio and video run beside a data channel to an application server.",
    [("Call", "Audio and video.", "emph"), ("Data channel", "Application data in parallel."), ("Application server", "Serves the app.", "ok")], per_row=3, bh=96)
reg(flow, "sms-sbi-flow.svg", "A mobile-originated message", "Service interfaces",
    "Device to SMS function to interworking function to message centre.",
    [("Device", "Sends the message.", "emph"), ("SMS function", "Core function."), ("Interworking function", "Niwmsc service."), ("Message centre", "Stores and forwards.", "ok")], per_row=4, bh=92)
reg(cards, "character-sets-concept.svg", "Character sets and sizes", "TS 23.038",
    "GSM 7-bit up to 160 characters, 8-bit data up to 140 octets, UCS2 up to 70 characters and shift tables.",
    [("GSM 7-bit", "Up to 160 characters.", "node"), ("8-bit data", "Up to 140 octets.", "node"), ("UCS2", "Up to 70 characters.", "node"), ("Shift tables", "National language extension.", "emph")], cols=4, bh=96)
reg(flow, "ussd-over-ims.svg", "USSD in an IMS session", "Mobile-initiated mode",
    "String sent in a SIP session to an application server and the answer returned.",
    [("User string", "Entered on the device.", "emph"), ("SIP session", "INFO package transports it."), ("Application server", "Handles the string."), ("Text back", "Displayed on device.", "ok")], per_row=4, bh=92)
# ------------------------------------------------------------------ verticals
reg(stack, "vertical-stack.svg", "How vertical services stack", "Layers",
    "3GPP system at the bottom, common enablers, domain enablers and applications on top.",
    [("Vertical applications", "Vehicles, drones, public safety", "node"), ("Domain enablers", "V2X, UAS, mission-critical core", "emph"), ("Common enabler layer (SEAL)", "Location, groups, keys, data delivery", "emph"), ("3GPP system", "Radio, core, QoS, exposure", "zone")], row_h=48)
reg(hub, "mc-service-family.svg", "The mission-critical family", "Common core and services",
    "Common architecture with push-to-talk, video, data, LMR interworking and 5G.",
    "Common MC architecture", ["MCPTT", "MCVideo", "MCData", "LMR interworking", "5G system"])
reg(flow, "mc-group-call-concept.svg", "A group call", "Floor control",
    "A user requests to talk, the server arbitrates and others listen.",
    [("Request to talk", "User presses to talk.", "emph"), ("Floor arbitration", "Priority and queue."), ("Talk granted", "Media flows to group."), ("Release", "Floor free.", "ok")], per_row=4, bh=96)
reg(cards, "mc-deployments.svg", "Deployment modes", "On-network, off-network, relay",
    "Through the core, directly between devices and through a relay.",
    [("On-network", "Via the network core.", "emph"), ("Off-network", "Directly between devices.", "node"), ("Relay", "Through another device.", "node")], cols=3, bh=104)
reg(cards, "v2x-pc5-uu-concept.svg", "Two paths for V2X", "Direct and network",
    "PC5 direct link and Uu network link.",
    [("PC5 direct", "Sidelink between nearby devices; broadcast, groupcast, unicast.", "emph"), ("Uu network", "Through the radio network; unicast and multicast.", "node"), ("Roadside unit", "Implementation option.", "node")], cols=3, bh=110)
reg(flow, "v2x-qos-pc5.svg", "Quality handling for PC5", "Model in outline",
    "Message gets a quality identifier, which maps to a flow and rules.",
    [("Message", "V2X application data.", "emph"), ("Quality identifier", "PQI."), ("Flow and rules", "PFI and PC5 QoS rules."), ("Radio handling", "Applied on sidelink.", "ok")], per_row=4, bh=96)
reg(stack, "v2x-enabler-layers.svg", "Enabler layers for V2X", "Layers",
    "V2X applications on the application enabler and SEAL on the 3GPP system.",
    [("V2X applications", "Vehicle services", "node"), ("V2X application enabler + SEAL", "Registration, messaging, monitoring", "emph"), ("3GPP system", "PC5 and Uu", "zone")], row_h=54)
reg(flow, "prose-relay-concept.svg", "A relay extends reach", "UE-to-network relay",
    "Remote device connects through a relay device to the network.",
    [("Remote device", "Poor or no coverage.", "emph"), ("Relay device", "Forwards traffic."), ("Network", "Core and services.", "ok")], per_row=3, bh=96)
reg(cards, "prose-discovery-models.svg", "Open and restricted discovery", "Compared",
    "Open discovery without per-device permission and restricted discovery with permission.",
    [("Open", "Announce so anyone nearby can find the device.", "node"), ("Restricted", "Network authorises who may find whom.", "emph")], cols=2, bh=104)
reg(cards, "prose-service-apis.svg", "Core services for proximity", "Three functions",
    "Anchor, name management and key management.",
    [("Anchor function", "Context, authorisation, user ID resolution.", "emph"), ("Name management", "Discovery names across networks.", "node"), ("Key management", "Keys for the direct link.", "node")], cols=3, bh=104)
reg(hub, "uas-architecture-concept.svg", "Participants in a drone service", "Enabler view",
    "Enabler server with drone, controller, service supplier and network.",
    "UAS enabler server", ["Drone (UAV)", "Controller", "Service supplier (USS)", "3GPP network"])
reg(flow, "c2-mode-switching.svg", "Switching the control path", "Network and direct",
    "Client monitors and switches between network and direct control links.",
    [("Network path", "Primary link.", "emph"), ("Monitor", "Is the direct link available?"), ("Switch", "Client decides immediately."), ("Direct path", "Secondary link.", "ok")], per_row=4, bh=92)
reg(cards, "seal-service-set.svg", "Common SEAL services", "Shared by verticals",
    "Location, group, configuration, identity, key, resource, notification, slice, data delivery, analytics.",
    [("Location", "Where users are."), ("Group", "Manage groups."), ("Configuration", "Device settings."), ("Identity and keys", "Who and how to protect."), ("Data delivery", "SEALDD.", "emph"), ("Slice and analytics", "Capability and data.")], cols=3, bh=84)
reg(cards, "sealdd-modes.svg", "Delivery modes", "Pull and push",
    "Downlink pull, downlink push, uplink pull and uplink push.",
    [("Downlink pull", "Client fetches."), ("Downlink push", "Server sends."), ("Uplink pull", "Server fetches."), ("Uplink push", "Client sends.")], cols=4, bh=90)
reg(cards, "spatial-anchor-concept.svg", "Anchors and maps", "Mobile metaverse services",
    "Spatial anchors tied to places and a spatial map built from data sources.",
    [("Spatial anchor", "A place linked to service information.", "emph"), ("Spatial map", "Built from processed sensor data.", "node"), ("Data sources", "Registered with the map server.", "node")], cols=3, bh=104)
# ------------------------------------------------------------------ media
reg(hub, "media-landscape.svg", "Media topics", "Supplied specifications",
    "Streaming, real-time communication, XR enablers, video coding and avatars around the 5G system.",
    "5G system", ["Streaming (5GMS)", "Real-time communication", "XR enablers", "Video coding tools", "Avatars and codec APIs"])
reg(hub, "5gms-architecture-concept.svg", "Streaming architecture", "Main parts",
    "Content provider, application function and server, the 5G network and the client.",
    "5GMS system", ["Content provider", "Application function", "Application server", "Client on device"])
reg(flow, "streaming-session-flow.svg", "A streaming session", "Steps",
    "Provision, get service access information, start, report and update policy.",
    [("Provision", "Provider sets up.", "emph"), ("Access info", "Client obtains it."), ("Start session", "Stream flows."), ("Report", "Metrics and consumption."), ("Policy update", "Network cooperation.", "ok")], per_row=5, bh=96)
reg(flow, "multicast-abr-concept.svg", "Multicast with unicast repair", "Adaptive streaming",
    "Segments sent over multicast to many clients, with unicast for repair.",
    [("Source", "ABR segments.", "emph"), ("Multicast path", "Sent once, many receive."), ("Client", "Switches unicast and multicast."), ("Unicast repair", "Fills gaps.", "ok")], per_row=4, bh=92)
reg(flow, "rtc-architecture-concept.svg", "Real-time communication", "Endpoints and functions",
    "Two endpoints with signalling and media paths and an application function and server.",
    [("Endpoint A", "RTC client or server.", "emph"), ("RTC function and server", "Trusted data network."), ("Signalling and media", "WebRTC based."), ("Endpoint B", "Peer.", "ok")], per_row=4, bh=96)
reg(flow, "qoe-reporting-concept.svg", "Reporting and policy", "Loop",
    "Client reports quality and consumption, the function adjusts policy.",
    [("Client", "Measures experience.", "emph"), ("Report", "Quality and consumption."), ("Application function", "Interprets."), ("Policy", "Network adapts.", "ok")], per_row=4, bh=92)
reg(cards, "xr-traffic-concept.svg", "XR flows with different shapes", "Examples from the study",
    "Video about every 16.7 ms at 60 frames per second, audio about every 21 ms and haptic data.",
    [("Video", "Frame about every 16.7 ms at 60 fps; intra frames 2 to 3 times larger.", "emph"), ("Audio", "Packet about every 21 ms for high-fidelity audio.", "node"), ("Haptics", "Small, time-critical data.", "node")], cols=3, bh=110)
reg(cards, "video-scenarios-map.svg", "Scenarios in the video study", "TR 26.966",
    "Stereoscopic 3D, photography, multi-bit-rate delivery, pose correction, alpha, depth and segmentation.",
    [("Stereoscopic 3D", "Streaming and low delay."), ("High quality photography", "Still images."), ("Multi-bit-rate delivery", "Efficiency."), ("Pose correction", "Optimisation."),
     ("Alpha", "Changeable background."), ("Depth", "Refocusable video."), ("Segmentation", "Semantic maps.")], cols=4, bh=84)
reg(converge, "immersive-kpi-concept.svg", "A composite requirement", "Evaluated together",
    "Rate, delay and reliability parts combine into one immersive communication requirement.",
    [("Data rate part", "Downlink and uplink rates."), ("Delay part", "Latency targets."), ("Reliability part", "Success share of users.")],
    ("Immersive communication", "One composite requirement"))
reg(flow, "avatar-pipeline.svg", "From capture to avatar", "Pipeline",
    "Capture, animation data, transport and rendering.",
    [("Capture", "Face, body and voice.", "emph"), ("Animation data", "Compact description."), ("Transport", "Data channel or RTP."), ("Render", "Avatar on the far side.", "ok")], per_row=4, bh=92)
reg(flow, "codec-api-concept.svg", "A common codec interface", "Study idea",
    "An application calls a common interface that selects a speech or audio codec.",
    [("Application", "Needs encode or decode.", "emph"), ("Common interface", "Uniform primitives."), ("Codec", "Speech or audio.", "ok")], per_row=3, bh=92)
