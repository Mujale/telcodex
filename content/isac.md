# Integrated sensing and communication (ISAC)

Integrated sensing and communication, or [ISAC](glossary.html#g-isac), means that a mobile network uses its radio signals not only to carry data but also to learn about the surroundings: where objects are, how they move and what the environment looks like. This hub explains what the supplied 3GPP documents say about it and sends you to five pages that go deeper, from a quick explainer to security and charging. It is the page to open first if you want one coherent view of sensing in the set.

> **Status:** Three layers exist side by side. The stage 1 requirements (TS 22.137) are normative and the supplied version is stamped Release 21, which adds explicit 6G sensing requirements. The stage 2 architecture (TS 23.137) is a Release 20 specification. The studies (TR 23.700-14, TR 23.700-15, TR 33.777, TR 28.893) are informative. The 6G radio study (TR 38.914) lists sensing as a requirement area and gives KPIs as study targets.

![A strip showing the learning path stage that contains the sensing section. This is an original telcodex.io diagram.](images/path-sensing.svg "Where the sensing section sits in the learning path")

## What sensing means here

In the requirements document, sensing is the ability to obtain information about objects and the environment from radio signals that were reflected, refracted or scattered. The object does not need to be connected to the network. The result may be a position, a speed, a distance or a shape, and the signals can be sent and received by network nodes or by devices. Information from non-3GPP sensors such as cameras or LiDAR is treated as a separate kind of data that may be combined with the radio results.

![A drawing of a radio node sending a signal, an object reflecting it and a receiver turning the echo into a result. This is an original telcodex.io diagram.](images/isac-concept.svg "Sensing from radio signals")

## One topic, three levels of documents

- **What users need.** [ISAC service requirements](isac-service-requirements.html) covers the stage 1 text: the operation modes, configuration and authorisation, exposure, security and privacy, charging, [KPIs](glossary.html#g-kpi) and seven service categories, plus the Release 21 additions for 6G.
- **How the system does it.** [ISAC architecture](isac-architecture.html) covers the stage 2 text: a new [sensing function](glossary.html#g-senf) in the core, [gNB](glossary.html#g-gnb)-based sensing, authorisation and exposure procedures and the studies that preceded them.
- **How to keep it safe and billable.** [Security, privacy and charging for sensing](isac-security-privacy-charging.html) covers the security study and the charging study.

The short version of the idea is on [ISAC explained](isac-explained.html), and the neighbouring subject of finding devices is on [positioning and location](positioning-and-location.html).

![A map of the sensing section showing the hub in the centre and five pages around it. This is an original telcodex.io diagram.](images/isac-page-map.svg "The pages of this section")

## What is in scope for the first architecture

The Release 20 architecture is deliberately narrow. It supports only network-based sensing in which a gNB takes the part of the [sensing entity](glossary.html#g-sene), only 3GPP access, and only the detection and tracking of aerial objects such as drones. Requests may arrive from an application function and results are reported once, periodically or when an event happens. Wider capabilities appear in the requirements and in the 6G study but are not part of that first architecture.

## How it connects to 6G

The 6G radio study asks for at least the detection and tracking of passive objects such as drones, people, vehicles and automated guided vehicles, together with assistance for communication, and it recommends a common sensing framework. The Release 21 text of TS 22.137 states that the 5G sensing requirements apply to 6G as well, reading new radio signals as the 6G radio signals, and it adds requirements on sensing target density, energy-efficient operation, sensing over shared radio networks and prediction of target characteristics. The supplied sources do not say how any of this is realised, and they do not link sensing to other topics such as new spectrum or digital twins, so this site does not either. For the broader 6G picture, see [6G usage scenarios](6g-usage-scenarios.html) and [6G KPIs and targets](6g-kpis-and-targets.html).

## Related areas

Application-level use of [sensing result](glossary.html#g-sensing-result)s, for example for drones, maps and vehicles, is studied together with enablers on [ISAC architecture](isac-architecture.html) and on [UAS and drones](uas-and-drones.html). Charging fits into the overall picture of [charging for new services](charging-for-new-services.html), and exposure follows the framework on [CAPIF and exposure](capif-and-exposure.html).

## In short

- Sensing uses radio signals to learn about objects and the environment, without the objects being network users.
- Requirements (TS 22.137, Release 21) and architecture (TS 23.137, Release 20) are normative; studies are informative.
- The first architecture handles gNB-based detection and tracking of aerial objects only.

## Where to look in the specifications

- TS 22.137: service requirements, KPIs, service categories and 6G sensing requirements.
- TS 23.137: stage 2 architecture and procedures.
- TR 23.700-14 and TR 23.700-15: architecture and vertical-use studies.
- TR 33.777 and TR 28.893: security, privacy and charging studies.
- TR 38.914: sensing KPIs and requirement area for the 6G radio study.
