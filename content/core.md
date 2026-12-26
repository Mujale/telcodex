# Core network and exposure

**Short answer:** No 6G core design has been specified in the 3GPP material behind this site. The normative baseline is the 5G core (Release 20 texts), a service-based set of network functions such as the AMF, SMF, UPF, PCF, NEF and NWDAF. The 6G use case study lists requirements for a future core, including simplification, federation, AI and computing services and interworking with 5G and 4G, and those are study-level only.

The core network is the part of the system that knows who a subscriber is, decides what that subscriber may do and carries data between the radio side and the outside world. This section covers the 5G core as it is specified today, because the 6G studies describe what they want to change in it rather than a new design. You will find the service catalogue, policy, slicing, edge, exposure and multicast pages here.

> **Status:** Baseline normative content (5G core, Release 20 texts) plus study-level requirements. The supplied specification set contains no 6G core design. Where this section mentions 6G, it means requirements that the use case study lists, and each such statement is labelled as a study item.

![A strip showing the learning path stage that contains the core section. This is an original telcodex.io diagram.](images/path-core.svg "Where the core section sits in the learning path")

## What does "core network" mean in 3GPP?

In the 5G system the core is built as a set of cooperating network functions, each offering services to the others over a common request and response model. This is the [service-based architecture](glossary.html#g-sba). The overall design is in TS 23.501 and the flows between functions are in TS 23.502, both summarised in [5G system architecture](5g-system-architecture.html) and [5G procedures](5g-procedures.html). Functions such as the [AMF](glossary.html#g-amf), [SMF](glossary.html#g-smf) and [UPF](glossary.html#g-upf) handle access, sessions and user data, while the [NRF](glossary.html#g-nrf) lets functions find each other.

![A simplified picture of core functions sharing one service bus with exposure and policy on the sides. This is an original telcodex.io diagram.](images/core-sba-concept.svg "Core functions share a common service bus")

## What do the 6G studies ask of the core network?

The use case study (TR 22.870) lists network aspects that a future system should handle. Examples are simpler network operation, flexible routing of traffic, awareness of the service being carried, data collection, a network digital twin and access to services offered by a partner network. These are potential requirements, not a design. For a comparison with today's design, read [5G core versus 6G core](5g-core-vs-6g-core.html) and [6G architecture requirements](6g-architecture-requirements.html).

## The pages in this section

- [NF service APIs](nf-service-apis.html): a catalogue of smaller service interfaces defined in stage 3 specifications, such as equipment identity checks and unstructured data storage.
- [Policy control and URSP](policy-control-and-ursp.html): how the policy function steers sessions and how the device learns its route selection rules.
- [Network slicing](network-slicing.html): slices as a service requirement, slice-aware policy and exposure of slice capabilities.
- [Edge computing](edge-computing.html): discovering a nearby application server and the application layer that supports it.
- [CAPIF and exposure](capif-and-exposure.html): one common way to publish and call northbound interfaces.
- [Multicast and broadcast services](multicast-broadcast-services.html): sending the same content to many devices efficiently.

## How the pieces fit

A request from an application first meets the exposure layer, where the [NEF](glossary.html#g-nef) or a common framework authenticates the caller. The policy function then decides how the traffic should be treated, the session and user plane functions apply that decision, and analytics from the [NWDAF](glossary.html#g-nwdaf) can feed back into policy. Slicing and edge placement add choices about where and how the traffic is carried. The [AI and analytics](ai-and-analytics.html) and [management](management.html) sections show the data and automation around this loop.

## Reading order

New readers should go through [5G system architecture](5g-system-architecture.html) first, then the policy and slicing pages, then edge and exposure. The catalogue page is a reference you can dip into when you meet an unfamiliar service name. Security of these interfaces is covered in [5G security architecture](5g-security-architecture.html).

## In short

- The core in this set is the 5G service-based core, specified in the 23 series (stage 2) and 29 series (stage 3).
- 6G core ideas appear only as study requirements in TR 22.870, never as a finished design.
- Six pages explain the catalogue, policy, slicing, edge, exposure and multicast.

## Where to look in the specifications

- TS 23.501 and TS 23.502 - architecture and procedures that all pages in this section build on.
- TS 23.503 - the policy and charging control framework.
- TS 29.500 and TS 29.501 - how services are realised and defined (referenced by the stage 3 specifications).
- TR 22.870 - the study that lists network-level requirements for a future system.
