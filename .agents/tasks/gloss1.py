ROOT = r"c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards"
p = ROOT + "\\glossary.md"
t = open(p, encoding="utf8").read()
marker = "## Foundations, architecture, radio and energy terms"
if marker in t:
    raise SystemExit("already appended")
terms = [
 ("6GR", "The name the radio study uses for the 6G radio, the air interface being studied for 6G."),
 ("TSG", "Technical Specification Group: one of the top-level 3GPP groups, such as RAN for radio, SA for services and architecture, CT for core network and terminals."),
 ("WG", "Working Group: a subgroup of a TSG that does the detailed technical work, for example SA1 for service requirements."),
 ("CR", "Change Request: a formal proposal on a standard form to change a specification that is under change control."),
 ("MaxCL", "Maximum coupling loss: transmit power minus receiver sensitivity, used as a link-budget measure of coverage. A higher value means a harder link."),
 ("PLMN", "Public Land Mobile Network: the network of one operator in a country. Roaming and network selection rules are written in terms of home and visited PLMNs."),
 ("PWS", "Public Warning System: the broadcast of emergency alerts to all compatible phones in an area, without acknowledgement."),
 ("IMS", "IP Multimedia Subsystem: the framework for voice, video and messaging over packet networks."),
 ("PDU session", "The association between a device and a data network in 5G, carrying traffic as QoS flows."),
 ("EPS / EPC", "Evolved Packet System and its core, the 4G system. The EPC is the 4G core network."),
 ("6G System Data", "Data that the 6G system itself generates or collects, as distinct from user traffic, as defined in the 6G use case study."),
 ("MRSS", "Multi-radio spectrum sharing: the idea of sharing the same carrier between two radio technologies, such as 6G radio and NR."),
 ("FWA", "Fixed wireless access: delivering home or business broadband over a mobile radio link."),
 ("EESS", "Earth Exploration Satellite Service: passive satellite sensing of the Earth that needs protection from unwanted emissions of mobile transmitters."),
 ("HPUE", "High power user equipment: a device allowed a higher maximum output power than the usual limit, studied up to 32 dBm for fixed wireless access."),
 ("OTA", "Over the air: a requirement or test measured through the radio interface at a reference boundary, instead of at a cable connector."),
 ("ACLR", "Adjacent channel leakage ratio: how much of a transmitter's power spills into the neighbouring channel."),
 ("RRM", "Radio resource management: the requirements on measurements, mobility, timing and link handling that a device and the radio network must meet."),
 ("RLM", "Radio link monitoring: the device checking whether its radio link to the serving cell is still good enough."),
 ("BWP", "Bandwidth part: a portion of the carrier bandwidth a device is configured to use at a given time."),
 ("LTM", "Lower-layer triggered mobility: switching the serving cell with layer 1 or layer 2 signalling, using cells prepared in advance."),
 ("RedCap", "Reduced capability: simpler NR devices with lower bandwidth and fewer antennas, plus an enhanced version."),
 ("EN-DC", "E-UTRA NR dual connectivity: a device connected to an LTE master node and an NR secondary node at the same time."),
 ("NB-IoT", "Narrowband IoT: a low-power, narrow-bandwidth cellular technology for simple devices."),
 ("IAB", "Integrated access and backhaul: an NR node that relays traffic over the same radio technology, with an IAB-MT facing its parent and an IAB-DU serving its children."),
 ("NCR", "Network controlled repeater: a repeater that receives control information from the network."),
 ("ICS", "Implementation conformance statement: the table in which a device declares which features it supports, used to decide which tests apply."),
 ("EIF", "Energy Information Function: the core function that provides energy consumption information."),
 ("ESE", "Energy saving enablement: a service enabler that collects, processes and reports energy data for vertical applications."),
]
add = "\n" + marker + "\n\n" + "\n".join(f"- **{k}** \u2014 {v}" for k, v in terms) + "\n"
open(p, "w", encoding="utf8", newline="\n").write(t.rstrip("\n") + "\n" + add)
print("appended", len(terms))
