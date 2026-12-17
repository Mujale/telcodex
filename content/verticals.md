# Verticals and public safety

Vertical services are the applications that organisations build on a mobile network for their own purposes: emergency responders, vehicle makers, drone operators and others. The 3GPP specifications do not build a separate network for each. They define shared building blocks, application enablers, and a few complete service families. This hub shows how those pieces stack and sends you to five pages with the detail.

> **Status:** All five linked topics are Release 20 content (with stage 1 mission-critical requirements stamped Release 21) and belong to the 5G and 4G baseline. The 6G radio study keeps several of them in view, for example by saying that LTE V2X and NR sidelink are reused as they are and that mission-critical services reuse existing multicast, broadcast and sidelink. No 6G design for verticals exists in the supplied sources.

![A strip showing the learning path stage that contains the verticals section. This is an original telcodex.io diagram.](images/path-verticals.svg "Where the verticals section sits in the learning path")

## A layered picture

At the bottom is the 5G or 4G system, with its radio access, core, quality of service and exposure capabilities. Above it sits an enabler layer, [SEAL](glossary.html#g-seal), that offers common services such as location, groups, configuration, identity, keys and data delivery. On top of SEAL sit application enablers for specific domains, for example the vehicle application enabler or the drone application enabler. Mission-critical services follow a related but separate pattern with their own common core.

![A stack showing the 3GPP system at the bottom, common enabler services in the middle and domain enablers and applications on top. This is an original telcodex.io diagram.](images/vertical-stack.svg "How vertical services stack on the system")

The common enabler layer, described in [SEAL and application enablement](seal-and-application-enablement.html), requires its interactions to follow the API framework explained on [CAPIF and exposure](capif-and-exposure.html). It also takes satellite access into account, including coverage that is not continuous and [store-and-forward](glossary.html#g-store-and-forward) operation in the 4G system, which links to [NTN in 3GPP](ntn-3gpp.html).

## The topics in this section

- [Mission-critical services](mission-critical-services.html): push-to-talk, video and data for public safety and other critical users, including their common architecture, interworking with [land mobile radio](glossary.html#g-lmr) and security.
- [V2X services](v2x-services.html): vehicle communication over direct and network links, and the application enabler for it.
- [Proximity services and relays](prose-and-relays.html): direct discovery and communication between devices, and relays that extend coverage.
- [UAS and drones](uas-and-drones.html): how drones are controlled and tracked, and the supplier services that authorise them.
- [SEAL and application enablement](seal-and-application-enablement.html): the common services, data delivery, [spatial anchor](glossary.html#g-spatial-anchor)s and the usage guidance studies.

## What the 6G study says about verticals

The 6G radio study lists requirement areas for unmanned aerial vehicles, vehicle services and mission-critical services. For vehicles, it keeps LTE [V2X](glossary.html#g-v2x) and NR [sidelink](glossary.html#g-sidelink) as they are. For mission-critical services it keeps the existing push-to-talk, video and data services, together with 5G broadcast, NR multicast and NR sidelink as they are. For drones it asks for coverage, high-capacity connectivity and mobility, in dedicated and non-dedicated deployments. These statements show the 6G work expects to carry vertical services, not redefine them.

## How to read this section

Start with SEAL if you are new, because its vocabulary shows up on all other pages. Then choose the service family you need. Mission-critical services is the largest page and has the longest list of specifications.

## Links to the rest of the site

Multicast delivery for critical services is described on [multicast and broadcast services](multicast-broadcast-services.html), slice support on [network slicing](network-slicing.html), and sensing-based drone and map use cases on [ISAC architecture](isac-architecture.html).

## In short

- Vertical services reuse a common enabler layer, with domain enablers and mission-critical services on top.
- The set covers mission critical, vehicles, proximity, drones and the common enabler services.
- The 6G study keeps these services in view but reuses existing 5G features for most of them.

## Where to look in the specifications

- TS 23.434: the common enabler layer.
- TS 23.280 and TS 22.280: common mission-critical architecture and requirements.
- TS 23.286 and TS 23.287: vehicle application enabler and 5G architecture for V2X.
- TS 23.255 and TS 23.304: drone enabler and proximity services.
- TR 38.914: requirement areas for the 6G radio study.
