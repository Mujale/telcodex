import re
ROOT = r"c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards"
p = ROOT + r"\glossary.md"
t = open(p, encoding="utf8").read()
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
have = {slug(m) for m in re.findall(r"^- \*\*(.+?)\*\*", t, re.M)}
TERMS = [
 ("SAN", "Satellite access node: the radio node on the satellite side of a non-terrestrial network; its radio requirements are specified separately from those of the device."),
 ("GEO", "Geostationary Earth orbit: the highest satellite orbit in the studies, with a very long delay between device and satellite."),
 ("LEO", "Low Earth orbit: satellite orbits much closer to the Earth than the geostationary orbit; the supplied texts use 600 km and 1200 km as examples."),
 ("MEO", "Medium Earth orbit: satellite orbits between the low and geostationary orbits."),
 ("VSAT", "Very small aperture terminal: a small earth station used for data, voice and video over satellite."),
 ("HAPS", "High altitude platform station: a platform in the stratosphere that can offer radio access, treated alongside satellites in coexistence and requirement studies."),
 ("Transparent payload", "A satellite design in which the satellite mostly relays the signal and the radio access node stays on the ground."),
 ("Regenerative payload", "A satellite design in which the radio access node functions run on board the satellite."),
 ("Feeder link", "The link between a satellite and its ground gateway."),
 ("Service link", "The link between a satellite and the user device."),
 ("GNSS", "Global navigation satellite system: the source of position fixes that earlier NTN releases require before a device may transmit on the uplink."),
 ("Timing advance", "An offset by which a device sends its uplink early so that the signal arrives in the right time window at the receiver."),
 ("Store-and-forward", "Satellite operation in which messages are held on board until a ground station is in view."),
 ("ULBC", "Ultra-low bit rate codec: a speech codec studied for voice over very narrow satellite links."),
 ("MBSR", "Mobile base station relay: a moving radio node that gets its backhaul from satellites of several orbits."),
 ("Monostatic", "Sensing arrangement in which one node both sends the signal and receives its echo."),
 ("Bistatic", "Sensing arrangement in which one node sends the signal and another receives it."),
 ("Multistatic", "Sensing arrangement in which several transmitters or receivers cooperate."),
 ("SenE", "Sensing entity: the node, in Release 20 only a gNB, that sends or receives sensing signals and reports sensing data."),
 ("Sensing result", "Processed sensing data delivered to a sensing service consumer, such as the position and speed of an object."),
 ("LCS-UPP", "Location services user plane protocol: carries positioning messages between a device and a location function over a secured user plane connection."),
 ("SLPKMF", "Sidelink positioning key management function: offers discovery authorisation and key services for sidelink positioning."),
 ("AIOTF", "Ambient IoT function: the core function that terminates signalling with ambient IoT devices, authorises requests and coordinates readers."),
 ("ADM", "Ambient IoT data management function: handles stored device profiles and application authorisation data."),
 ("DO-A", "Device-originated autonomous traffic: a traffic type in which an ambient IoT device starts communication on its own."),
 ("Backscatter", "Replying by reflecting a carrier wave instead of generating a radio signal."),
 ("Energy harvesting", "Collecting small amounts of energy from radio waves, light, motion, heat or other sources to power a device."),
 ("MSGin5G", "A messaging service for massive IoT with servers, message gateways and several message models."),
 ("PIN", "Personal IoT network: a set of devices that belong together, managed through an application enabler, with a gateway to the 5G system."),
 ("PEMC", "PIN element with management capability: the element that manages a personal IoT network."),
 ("PEGC", "PIN element with gateway capability: the element that connects a personal IoT network to the 5G system."),
 ("CSCF", "Call session control function: the proxy (P), interrogating (I) and serving (S) functions that handle SIP signalling in IMS."),
 ("HSS", "Home subscriber server: the subscriber database used by IMS, reached over the Cx and Sh interfaces."),
 ("SIP", "Session initiation protocol: the signalling protocol used by IMS to set up and control sessions."),
 ("MMTel", "Multimedia telephony: the standard IMS calling service for speech, video and text, with supplementary services."),
 ("IMS data channel", "A data channel that runs next to an IMS call so that applications can exchange data during the session."),
 ("USSD", "Unstructured supplementary service data: menu-style service entered through short codes."),
 ("IP-SM-GW", "IP short message gateway: interworks between IP-based devices and the short message centre."),
 ("MSRP", "Message session relay protocol: carries session-based messages in IMS."),
 ("MCPTT", "Mission-critical push to talk: group and private voice service for critical users."),
 ("MCVideo", "Mission-critical video: video streaming service for critical users."),
 ("MCData", "Mission-critical data: short data, file distribution, streaming and IP connectivity for critical users."),
 ("LMR", "Land mobile radio: traditional radio systems such as those used by public safety, which can be interworked with mission-critical services."),
 ("V2X", "Vehicle to everything: communication between vehicles and other road users, infrastructure and servers."),
 ("PC5", "The direct link between nearby devices used for sidelink communication such as V2X and proximity services."),
 ("ProSe", "Proximity services: direct discovery and communication between nearby devices, and relays."),
 ("UAS", "Uncrewed aerial system: a drone together with its controller and supporting services."),
 ("UAV", "Uncrewed aerial vehicle: the drone itself."),
 ("USS", "UAS service supplier: authorises and supports drone operations."),
 ("SEAL", "Service enabler architecture layer for verticals: a set of common services shared by vertical applications."),
 ("SEALDD", "SEAL data delivery: the enabler for storage and delivery of vertical application data."),
 ("Spatial anchor", "A place in three dimensions linked to service information for mobile metaverse services."),
 ("5GMS", "5G media streaming: the architecture for downlink and uplink streaming with network cooperation."),
 ("DASH", "Dynamic adaptive streaming over HTTP: a method of streaming in which the client picks media segments to suit its conditions."),
 ("XR", "Extended reality: virtual, augmented and mixed reality services."),
 ("RTC", "Real-time communication: delivery of delay-sensitive media between peers, as in the real-time media architecture."),
 ("WebRTC", "A framework for real-time communication in browsers and applications that the real-time media architecture builds on."),
 ("HEVC", "High efficiency video coding: a video codec family examined for new coding tools."),
 ("Avatar", "A digital representation of a person that can be animated in calls and shared virtual spaces."),
]
TERMS += [
 ("LMF", "Location management function: the core function that handles positioning for a device."),
 ("MCLoc", "Mission-critical location management: a protocol and service set for reporting and managing location in mission-critical systems."),
 ("Sidelink", "The direct radio link between nearby devices, used for vehicle and proximity services."),
 ("Bloom filter", "A compact data structure used in group paging so that devices can test whether they are addressed without a full list of identifiers."),
 ("UAC", "Unified access control: a mechanism that restricts access attempts by category."),
 ("PCRF", "Policy and charging rules function: the 4G policy function, whose role the policy function takes in 5G."),
]
out = []  # section header already added by the first run
skipped = []
for term, d in TERMS:
    if slug(term) in have:
        skipped.append(term)
        continue
    have.add(slug(term))
    out.append(f"- **{term}** \u2014 {d}")
open(p, "a", encoding="utf8", newline="\n").write("\n".join(out) + "\n")
print("added", len(TERMS) - len(skipped), "skipped", skipped)
