# Ambient IoT

Ambient IoT, written A-IoT or AIoT in the specifications, covers very simple devices that have no regular battery. They scavenge a little energy from their surroundings, for example light, heat, vibration or radio signals, and they use it to answer a reader or to send a short message. This hub explains the idea and sends you to four pages that cover the architecture, the radio study, the security study with its data storage, and the neighbouring small-data services.

> **Status:** Mixed. The system architecture (TS 23.369), the enablement layer (TS 23.370) and the stage 3 data repository usage (TS 29.506) are Release 20 specifications; the architecture is described in the sources as the Release 19 baseline that the Release 20 studies extend. The RAN study (TR 38.769), the second-phase architecture and application studies (TR 23.700-30, TR 23.700-26) and the security study (TR 33.714) are informative reports. The supplied sources do not say which release first made AIoT normative beyond these references, so this site does not either.

![A strip showing the learning path stage that contains the IoT section. This is an original telcodex.io diagram.](images/path-iot.svg "Where the IoT section sits in the learning path")

## The idea in one picture

An [ambient IoT](glossary.html#g-ambient-iot) device has no conventional power supply. A reader, which may be a radio access node or a device acting as an intermediate reader, sends a signal. The device harvests energy from it or from another source, and replies by reflecting a carrier wave ([backscatter](glossary.html#g-backscatter)) or by generating a weak signal itself, depending on the device type. The network offers two main services: an inventory, which discovers and collects the identifiers of devices in an area, and a command, which sends an instruction such as a read or a write.

![A drawing of a reader, an energy source, several small devices and a core function that receives results. This is an original telcodex.io diagram.](images/aiot-concept.svg "Readers, devices and the core in ambient IoT")

The radio study lists device classes by how much power they have. Device 1 works at about one microwatt and reflects an external carrier. Devices of the second class work at up to a few hundred microwatts and can amplify, with variants that either reflect an external carrier or generate their own. A later class works at one to ten milliwatts and was studied for outdoor use. Traffic types are described with short codes: device-terminated, device-originated but triggered by the network, and device-originated and autonomous.

## What the pages cover

- [AIoT architecture](aiot-architecture.html): the new core function, the readers, the inventory and command services, and the application enablement layer.
- [AIoT radio study](aiot-radio-study.html): device types, the physical layer in both directions, availability of devices, coexistence with other radio systems and outdoor operation.
- [AIoT security and data](aiot-security-and-data.html): the security study for intermediate readers and autonomous devices, and the data repository usage for device profiles.
- [Small data and personal IoT](small-data-and-personal-iot.html): messaging for massive IoT, data without IP, and [personal IoT network](glossary.html#g-pin)s.

![A map of the IoT section with the hub in the centre and four pages around it. This is an original telcodex.io diagram.](images/aiot-page-map.svg "The pages of this section")

## Two deployment styles

The architecture supports two settings. One is an isolated private network, such as a non-public network that does not interact with a public one, which uses its own security specification. The other is a public network that supports devices with a subscriber card for autonomous operation. Both appear in the system architecture, and the security study re-examines the second setting. For wider context on private networks and energy, see [energy and sustainability](energy-and-sustainability.html).

## How AIoT relates to the rest of the site

The radio side builds on the NR air interface covered in [NR radio feature families](nr-radio-feature-families.html), and the coexistence of AIoT with NR and LTE is part of the study. The service-based interfaces follow the pattern on [NF service APIs](nf-service-apis.html). The enablement layer reuses the common API framework that is explained on [CAPIF and exposure](capif-and-exposure.html). For the 6G study, the radio requirements document says that the 6G work should not overlap with ambient IoT, which keeps the topic in the 5G-Advanced domain.

## In short

- Ambient IoT is a service for battery-free or battery-light devices read by a network node or a device.
- Core services are inventory and command; devices differ by power, receiver and transmit method.
- Architecture is normative in Release 20; radio and security work is mostly study.

## Where to look in the specifications

- TS 23.369: AIoT architecture, entities, services and procedures.
- TS 23.370: the application enablement layer for AIoT.
- TR 38.769: RAN study for indoor and outdoor ambient IoT.
- TR 33.714: security study for the second phase.
- TS 29.506: usage of the [unified data repository](glossary.html#g-udm-udr) for AIoT data.
