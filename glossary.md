# 6G & 3GPP Glossary

**Short answer:** This glossary defines the 6G and 3GPP terms used on telcodex.io in one or two plain sentences each, from releases and study items to core network functions such as the AMF and NWDAF. Each term has its own link anchor, so you can point straight at a definition.

A plain-language reference to the terms and abbreviations used across this site. Where a term
maps to a 3GPP specification or concept, it is noted. Terms are grouped for easier scanning.

## Releases and bodies

- **6G** — The mobile generation after 5G that 3GPP is studying in Release 20, with first normative specifications planned for Release 21; 3GPP aligns it with ITU-R IMT-2030.
- **3GPP** — The partnership of regional standards bodies that develops mobile specifications. It produces Technical Reports and Technical Specifications, not legally binding standards on their own.
- **Release (Rel-NN)** — A numbered set of 3GPP specifications that is frozen together. Release 20 holds the 6G study phase; Release 21 is planned to carry the first normative 6G specifications.
- **Study Item / Work Item** — A study item explores feasibility and produces a Technical Report (TR); a work item produces normative Technical Specifications (TS).
- **TR / TS** — Technical Report (study output) / Technical Specification (normative output).
- **Stage 1 / 2 / 3** — Service requirements (Stage 1), system architecture (Stage 2), and detailed protocols (Stage 3).
- **ITU-R IMT-2030** — The international framework that defines the high-level vision and requirements for 6G, which 3GPP then specifies.

## Spectrum and radio

- **Sub-THz** — Very high frequencies around 100–300 GHz, offering huge bandwidth over short ranges.
- **Upper mid-band (FR3)** — Roughly 7–24 GHz, balancing coverage and capacity for wide-area 6G.
- **mmWave (FR2)** — The millimetre-wave range used in 5G, up to around 52.6 GHz.
- **Waveform** — The signal shape used to carry data; 5G uses cyclic-prefix OFDM.
- **Channel coding** — Error-protection coding; 5G uses LDPC for data and Polar codes for control.
- **Massive MIMO** — Using large antenna arrays to serve many beams and users at once.
- **RIS** — Reconfigurable Intelligent Surface: a tunable surface that steers radio waves without an active transmitter.
- **Beamforming** — Focusing radio energy in a direction rather than broadcasting everywhere.

## Access network (RAN)

- **RAN** — Radio Access Network: the base stations and radio link to devices.
- **gNB** — The 5G NR base station, which connects devices over the radio interface and links to the core over NG.
- **CU / DU** — Central Unit and Distributed Unit: the functional split of the gNB. The CU hosts higher layers; the DU hosts lower layers.
- **CU-CP / CU-UP** — The control-plane and user-plane parts of the Central Unit.
- **F1 / E1** — Interfaces between the DU and CU (F1) and between the CU control and user planes (E1).
- **NG** — The interface between the base station and the core network.
- **Uu** — The radio interface between the device and the base station.

## Core network

- **5GC / Core** — The 5G Core network, the service-based core specified in TS 23.501; a 6G core is under study as its successor, with no design specified yet.
- **SBA** — Service-Based Architecture: the design where network functions expose services over common interfaces.
- **NF** — Network Function: a modular piece of core functionality.
- **AMF** — Access and Mobility Management Function: handles registration, authentication anchoring, and mobility.
- **SMF** — Session Management Function: manages data sessions, addressing, and QoS.
- **UPF** — User Plane Function: forwards user traffic and enforces QoS.
- **PCF** — Policy Control Function: sets session, access, and device policies.
- **NEF** — Network Exposure Function: the secure gateway to outside applications.
- **UDM / UDR** — Unified Data Management / Repository: subscriber data and the store behind it.
- **NWDAF** — Network Data Analytics Function: the 5G core function that collects network data and provides analytics, including ML-based analytics, to other functions.
- **NRF** — Network Repository Function: how functions discover each other.

## 6G concepts and features

- **AI-native** — Designing AI/ML into the network from the start, not adding it afterward.
- **ISAC** — Integrated Sensing and Communication: using the mobile network's radio signals to sense objects and the environment as well as to carry traffic.
- **SenF** — Sensing Function: the 5G core network function for sensing defined in TS 23.137 (Release 20, normative), which may be split into a control part (SenF-C) and a processing part (SenF-P).
- **Ambient IoT** — Battery-free devices powered by harvested energy.
- **Network Digital Twin (NDT)** — A live software replica of the network used to simulate changes safely.
- **NTN** — Non-Terrestrial Network: satellite and high-altitude access integrated with the ground network.
- **Intent-driven management** — Operating the network by stating goals (intent) rather than configuring each parameter.
- **Closed control loop** — Automated collect → decide → act cycles that keep the network meeting its targets.

## Performance terms

- **KPI** — Key Performance Indicator: a measurable target such as latency or accuracy.
- **Latency** — The delay between sending and receiving data; the 6G studies list latency targets per scenario (see KPIs and targets).
- **Tbps** — Terabits per second; a unit used when 6G peak-rate ambitions are discussed, not a confirmed 3GPP requirement.
- **Positioning accuracy** — How precisely the network can locate a device or object.
- **Energy efficiency** — Performance delivered per unit of energy; a first-class 6G design goal.

## Foundations, architecture, radio and energy terms

- **6GR** — The name the radio study uses for the 6G radio, the air interface being studied for 6G.
- **TSG** — Technical Specification Group: one of the top-level 3GPP groups, such as RAN for radio, SA for services and architecture, CT for core network and terminals.
- **WG** — Working Group: a subgroup of a TSG that does the detailed technical work, for example SA1 for service requirements.
- **CR** — Change Request: a formal proposal on a standard form to change a specification that is under change control.
- **MaxCL** — Maximum coupling loss: transmit power minus receiver sensitivity, used as a link-budget measure of coverage. A higher value means a harder link.
- **PLMN** — Public Land Mobile Network: the network of one operator in a country. Roaming and network selection rules are written in terms of home and visited PLMNs.
- **PWS** — Public Warning System: the broadcast of emergency alerts to all compatible phones in an area, without acknowledgement.
- **IMS** — IP Multimedia Subsystem: the framework for voice, video and messaging over packet networks.
- **PDU session** — The association between a device and a data network in 5G, carrying traffic as QoS flows.
- **EPS / EPC** — Evolved Packet System and its core, the 4G system. The EPC is the 4G core network.
- **6G System Data** — Data that the 6G system itself generates or collects, as distinct from user traffic, as defined in the 6G use case study.
- **MRSS** — Multi-radio spectrum sharing: the idea of sharing the same carrier between two radio technologies, such as 6G radio and NR.
- **FWA** — Fixed wireless access: delivering home or business broadband over a mobile radio link.
- **EESS** — Earth Exploration Satellite Service: passive satellite sensing of the Earth that needs protection from unwanted emissions of mobile transmitters.
- **HPUE** — High power user equipment: a device allowed a higher maximum output power than the usual limit, studied up to 32 dBm for fixed wireless access.
- **OTA** — Over the air: a requirement or test measured through the radio interface at a reference boundary, instead of at a cable connector.
- **ACLR** — Adjacent channel leakage ratio: how much of a transmitter's power spills into the neighbouring channel.
- **RRM** — Radio resource management: the requirements on measurements, mobility, timing and link handling that a device and the radio network must meet.
- **RLM** — Radio link monitoring: the device checking whether its radio link to the serving cell is still good enough.
- **BWP** — Bandwidth part: a portion of the carrier bandwidth a device is configured to use at a given time.
- **LTM** — Lower-layer triggered mobility: switching the serving cell with layer 1 or layer 2 signalling, using cells prepared in advance.
- **RedCap** — Reduced capability: simpler NR devices with lower bandwidth and fewer antennas, plus an enhanced version.
- **EN-DC** — E-UTRA NR dual connectivity: a device connected to an LTE master node and an NR secondary node at the same time.
- **NB-IoT** — Narrowband IoT: a low-power, narrow-bandwidth cellular technology for simple devices.
- **IAB** — Integrated access and backhaul: an NR node that relays traffic over the same radio technology, with an IAB-MT facing its parent and an IAB-DU serving its children.
- **NCR** — Network controlled repeater: a repeater that receives control information from the network.
- **ICS** — Implementation conformance statement: the table in which a device declares which features it supports, used to decide which tests apply.
- **EIF** — Energy Information Function: the core function that provides energy consumption information.
- **ESE** — Energy saving enablement: a service enabler that collects, processes and reports energy data for vertical applications.

## Core, AI, management, charging and security terms

- **SCP** — Service communication proxy: a core function that helps network functions reach each other through indirect communication.
- **SEPP** — Security edge protection proxy: the function at the edge of an operator network that protects signalling exchanged with other operators.
- **UDSF** — Unstructured data storage function: a core function where other functions can store data of their own format and run timers.
- **NSSF** — Network slice selection function: the core function that helps choose which slices serve a device.
- **AUSF** — Authentication server function: the core function that carries out primary authentication with the home network.
- **5G-EIR** — 5G equipment identity register: an optional core function that checks whether a device identity is allowed.
- **UCMF** — UE radio capability management function: stores a dictionary that maps radio capability identifiers to the capabilities themselves.
- **AAnF** — AKMA anchor function: stores key material for authentication and key management for applications and provides application keys.
- **BSF** — Binding support function: helps find which policy function serves a given session.
- **PFD** — Packet flow description: a description of an application's traffic that the session side can use to recognise it.
- **NIDD** — Non-IP data delivery: sending data that is not IP packets between a device and an application through the core.
- **EASDF** — Edge application server discovery function: takes part in name resolution so that a device is directed to a nearby edge server.
- **EES / ECS / EEC** — Edge enabler server, edge configuration server and edge enabler client: the entities of the application-layer edge enabler architecture.
- **CAPIF** — Common API framework: a shared way to publish, discover and authorise northbound service interfaces.
- **API invoker** — The application or function that calls a northbound service interface in the common API framework.
- **AEF** — API exposing function: hosts service interfaces and enforces access rules when they are called.
- **MBS** — Multicast and broadcast services: sending the same content once so that many devices can receive it.
- **TMGI** — Temporary mobile group identity: an identifier for a multicast or broadcast session.
- **URSP** — UE route selection policy: rules in the device that map traffic to a session, slice or access type.
- **PCC** — Policy and charging control: the rules that tie traffic to quality and charging treatment.
- **Network slice** — A logical network with its own capabilities, built on shared infrastructure.
- **S-NSSAI** — The identifier of one network slice (expanded in the specifications as single network slice selection assistance information).
- **NSI / NSSI** — Network slice instance and network slice subnet instance: the deployed slice and its parts.
- **Intent** — A statement of expectations, goals and constraints that does not say how to achieve them.
- **AI agent** — An automated intelligent entity that works toward a goal on behalf of another entity, as the use case study defines it.
- **AIMLE** — AI/ML enablement service: an application-layer service for model handling, training and inference.
- **ADAE** — Application data analytics enablement: an application-layer service that produces analytics about applications.
- **Federated learning** — Training a model on several clients that keep their data locally and share only model updates.
- **HFL** — Horizontal federated learning: federated learning where clients hold different samples of the same kind of data.
- **MnS** — Management service: a management capability that a producer offers to authorised consumers.
- **SBMA** — Service-based management architecture: management organised as services offered by producers to consumers.
- **NRM** — Network resource model: the information model that describes managed objects and their attributes.
- **Solution set** — A concrete encoding of an information model, such as OpenAPI or YANG.
- **CCL** — Closed control loop: a management function that monitors, analyses, decides and executes without human involvement.
- **SON** — Self-organising network: automated functions that configure and optimise the radio network.
- **MRO** — Mobility robustness optimisation: automatic tuning of handover settings to reduce failures.
- **ANR** — Automatic neighbour relation: automatic management of the list of neighbouring cells.
- **MDA** — Management data analytics: analysis of management data that produces recommendations for a management consumer.
- **RBAC** — Role-based access control: permissions are given to roles, and roles are assigned to identities.
- **Plug and connect** — The procedure by which a newly powered-up network element obtains connectivity and connects to its management system.
- **MDT** — Minimisation of drive tests: collecting measurements from ordinary devices instead of dedicated test drives.
- **Trace** — Recording the activity of a particular subscriber or piece of equipment across network elements.
- **CHF** — Charging function: the service-based function that handles online and offline charging in the 5G core.
- **CTF** — Charging trigger function: the part of a network function that generates charging requests.
- **CDR** — Charging data record: a record of usage produced for billing.
- **Offline charging** — Charging in which usage records are collected and processed after the service was used.
- **Converged charging** — Charging in which one system handles both real-time credit control and records.
- **Rating group** — An identifier that groups traffic so that it is charged in the same way.
- **SECAM** — Security assurance methodology: the scheme for evaluating the security of 3GPP network products.
- **SCAS** — Security assurance specification: requirements and test cases for one class of network product.
- **NPCD** — Network product class description: the part of a security assurance specification that describes the product class.
- **STRIDE** — A threat classification approach used for the threat catalogue of security assurance.
- **AKA** — Authentication and key agreement: the procedure by which a device and the network authenticate each other and derive keys.
- **5G AKA** — One of the two primary authentication methods of the 5G system.
- **SUPI** — Subscription permanent identifier: the permanent identity of a subscriber.
- **SUCI** — Subscription concealed identifier: the concealed form of the permanent identifier sent over the radio.
- **IPUPS** — Inter-PLMN user plane security: protection of user plane traffic between networks of different operators.
- **NDS/IP** — Network domain security for IP: protection of signalling between network elements using IP security.
- **TEID** — Tunnel endpoint identifier: identifies one end of a user plane tunnel.
- **NEA / NIA / NCA** — Naming of encryption, integrity and combined authenticated encryption algorithms.
- **AEAD** — Authenticated encryption with associated data: one operation that provides confidentiality and integrity.
- **PQC** — Post-quantum cryptography: methods intended to remain secure against quantum computers.
- **MIKEY-SAKKE** — A key management method that uses identity-based cryptography; examined in the post-quantum study.
- **WAB** — Wireless access backhaul: using a wireless node to provide backhaul for radio access.
- **Femto** — A small radio node installed at customer premises that connects over broadband backhaul.
- **SeGW** — Security gateway: terminates protected tunnels between a network and nodes outside the operator domain.

## NTN, sensing, IoT, voice, verticals and media terms

- **SAN** — Satellite access node: the radio node on the satellite side of a non-terrestrial network; its radio requirements are specified separately from those of the device.
- **GEO** — Geostationary Earth orbit: the highest satellite orbit in the studies, with a very long delay between device and satellite.
- **LEO** — Low Earth orbit: satellite orbits much closer to the Earth than the geostationary orbit; the supplied texts use 600 km and 1200 km as examples.
- **MEO** — Medium Earth orbit: satellite orbits between the low and geostationary orbits.
- **VSAT** — Very small aperture terminal: a small earth station used for data, voice and video over satellite.
- **HAPS** — High altitude platform station: a platform in the stratosphere that can offer radio access, treated alongside satellites in coexistence and requirement studies.
- **Transparent payload** — A satellite design in which the satellite mostly relays the signal and the radio access node stays on the ground.
- **Regenerative payload** — A satellite design in which the radio access node functions run on board the satellite.
- **Feeder link** — The link between a satellite and its ground gateway.
- **Service link** — The link between a satellite and the user device.
- **GNSS** — Global navigation satellite system: the source of position fixes that earlier NTN releases require before a device may transmit on the uplink.
- **Timing advance** — An offset by which a device sends its uplink early so that the signal arrives in the right time window at the receiver.
- **Store-and-forward** — Satellite operation in which messages are held on board until a ground station is in view.
- **ULBC** — Ultra-low bit rate codec: a speech codec studied for voice over very narrow satellite links.
- **MBSR** — Mobile base station relay: a moving radio node that gets its backhaul from satellites of several orbits.
- **Monostatic** — Sensing arrangement in which one node both sends the signal and receives its echo.
- **Bistatic** — Sensing arrangement in which one node sends the signal and another receives it.
- **Multistatic** — Sensing arrangement in which several transmitters or receivers cooperate.
- **SenE** — Sensing entity: the node, in Release 20 only a gNB, that sends or receives sensing signals and reports sensing data.
- **Sensing result** — Processed sensing data delivered to a sensing service consumer, such as the position and speed of an object.
- **LCS-UPP** — Location services user plane protocol: carries positioning messages between a device and a location function over a secured user plane connection.
- **SLPKMF** — Sidelink positioning key management function: offers discovery authorisation and key services for sidelink positioning.
- **AIOTF** — Ambient IoT function: the core function that terminates signalling with ambient IoT devices, authorises requests and coordinates readers.
- **ADM** — Ambient IoT data management function: handles stored device profiles and application authorisation data.
- **DO-A** — Device-originated autonomous traffic: a traffic type in which an ambient IoT device starts communication on its own.
- **Backscatter** — Replying by reflecting a carrier wave instead of generating a radio signal.
- **Energy harvesting** — Powering a device with tiny amounts of energy taken from its surroundings, such as light, heat, vibration or radio signals.
- **MSGin5G** — A messaging service for massive IoT with servers, message gateways and several message models.
- **PIN** — Personal IoT network: a set of devices that belong together, managed through an application enabler, with a gateway to the 5G system.
- **PEMC** — PIN element with management capability: the element that manages a personal IoT network.
- **PEGC** — PIN element with gateway capability: the element that connects a personal IoT network to the 5G system.
- **CSCF** — Call session control function: the proxy (P), interrogating (I) and serving (S) functions that handle SIP signalling in IMS.
- **HSS** — Home subscriber server: the subscriber database used by IMS, reached over the Cx and Sh interfaces.
- **SIP** — Session initiation protocol: the signalling protocol used by IMS to set up and control sessions.
- **MMTel** — Multimedia telephony: the standard IMS calling service for speech, video and text, with supplementary services.
- **IMS data channel** — A data channel that runs next to an IMS call so that applications can exchange data during the session.
- **USSD** — Unstructured supplementary service data: menu-style service entered through short codes.
- **IP-SM-GW** — IP short message gateway: interworks between IP-based devices and the short message centre.
- **MSRP** — Message session relay protocol: carries session-based messages in IMS.
- **MCPTT** — Mission-critical push to talk: group and private voice service for critical users.
- **MCVideo** — Mission-critical video: video streaming service for critical users.
- **MCData** — Mission-critical data: short data, file distribution, streaming and IP connectivity for critical users.
- **LMR** — Land mobile radio: traditional radio systems such as those used by public safety, which can be interworked with mission-critical services.
- **V2X** — Vehicle to everything: communication between vehicles and other road users, infrastructure and servers.
- **PC5** — The direct link between nearby devices used for sidelink communication such as V2X and proximity services.
- **ProSe** — Proximity services: direct discovery and communication between nearby devices, and relays.
- **UAS** — Uncrewed aerial system: a drone together with its controller and supporting services.
- **UAV** — Uncrewed aerial vehicle: the drone itself.
- **USS** — UAS service supplier: authorises and supports drone operations.
- **SEAL** — Service enabler architecture layer for verticals: a set of common services shared by vertical applications.
- **SEALDD** — SEAL data delivery: the enabler for storage and delivery of vertical application data.
- **Spatial anchor** — A place in three dimensions linked to service information for mobile metaverse services.
- **5GMS** — 5G media streaming: the architecture for downlink and uplink streaming with network cooperation.
- **DASH** — Dynamic adaptive streaming over HTTP: a method of streaming in which the client picks media segments to suit its conditions.
- **XR** — Extended reality: virtual, augmented and mixed reality services.
- **RTC** — Real-time communication: delivery of delay-sensitive media between peers, as in the real-time media architecture.
- **WebRTC** — A framework for real-time communication in browsers and applications that the real-time media architecture builds on.
- **HEVC** — High efficiency video coding: a video codec family examined for new coding tools.
- **Avatar** — A digital representation of a person that can be animated in calls and shared virtual spaces.
- **LMF** — Location management function: the core function that handles positioning for a device.
- **MCLoc** — Mission-critical location management: a protocol and service set for reporting and managing location in mission-critical systems.
- **Sidelink** — The direct radio link between nearby devices, used for vehicle and proximity services.
- **Bloom filter** — A compact data structure used in group paging so that devices can test whether they are addressed without a full list of identifiers.
- **UAC** — Unified access control: a mechanism that restricts access attempts by category.
- **PCRF** — Policy and charging rules function: the 4G policy function, whose role the policy function takes in 5G.
