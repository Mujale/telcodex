# V2X services

Vehicle-to-everything, or [V2X](glossary.html#g-v2x), covers communication between vehicles and other road users or infrastructure: vehicles, pedestrians, roadside units and application servers. The supplied specifications split the topic into two layers. One is an application enabler that helps V2X applications use the 3GPP system, and the other is the 5G system architecture that provides the direct and network communication paths. This page explains both and notes what the 6G study keeps.

> **Status:** TS 23.286 and TS 23.287 are Release 20 normative specifications. They apply to 4G and 5G and are baseline content. The 6G radio study keeps LTE V2X and NR sidelink as they are, which is the only 6G statement relevant to this page.

## Two communication paths

V2X can use two paths. The direct path, called [PC5](glossary.html#g-pc5), connects devices that are near one another and can work without the network, using NR or LTE [sidelink](glossary.html#g-sidelink). The network path, called Uu, goes through the radio access network, as unicast and, for NR, also through [multicast and broadcast](glossary.html#g-mbs). A device may use either path independently for sending and for receiving, and a roadside unit is an implementation choice, not an architectural function.

![A diagram showing two vehicles communicating directly over PC5, a vehicle reaching an application server over Uu and a roadside unit near the road. This is an original telcodex.io diagram.](images/v2x-pc5-uu-concept.svg "Direct and network paths for V2X")

## The 5G architecture for V2X: TS 23.287

TS 23.287 explains the enhancements of the 5G system for V2X. The main topics are:

- **Architecture and roles.** Reference models for non-roaming and roaming (local breakout and home routed), the functions that take part and their interworking with 4G.
- **Authorisation and provisioning.** How a device learns whether it may use V2X and receives the policies and parameters, such as the radio parameters for each region.
- **Communication over PC5.** Broadcast, groupcast and unicast modes, with identifiers and privacy, and a state for operation without service coverage.
- **Communication over Uu.** Unicast, and multicast or broadcast delivery through the 5G multicast and broadcast service described on [multicast and broadcast services](multicast-broadcast-services.html).
- **Server discovery.** Finding the V2X application server, including localised servers.
- **Quality of service.** A model for PC5 with a PC5 quality identifier, a flow identifier, quality rules, range and aggregate bit rate; for Uu, the usual quality flows with analytics on whether quality can be sustained and alternative service requirements.
- **Other features.** Subscription, power-efficient reception for pedestrian devices, carrier aggregation for NR sidelink and control and user plane stacks.

![A diagram of the PC5 quality model: a message gets a quality identifier, which maps to a flow and then to rules applied on the radio. This is an original telcodex.io diagram.](images/v2x-qos-pc5.svg "Quality handling for PC5")

Policies and parameters travel to the device through the policy mechanisms described on [policy control and URSP](policy-control-and-ursp.html).

## The application enabler: TS 23.286

TS 23.286 specifies the V2X application enabler (VAE) layer. It sits between V2X applications and the 3GPP system and uses the common services of [SEAL](seal-and-application-enablement.html). It covers business relationships and deployment models, identities (user, device, service, group and geographic), and these procedures:

- device registration and application-level location tracking;
- message delivery in downlink, group and uplink forms, and file distribution through multicast;
- providing system information to the application, such as radio parameters for PC5;
- network monitoring by the device, switching the mode of V2V communication and service discovery with several service providers;
- service continuity, resource management and dynamic group management;
- monitoring and reporting the network situation and quality, and negotiating service with the network;
- parameters in multi-operator scenarios and groupcast or broadcast configuration;
- support for dynamic information in high-definition maps, including [sensing result](glossary.html#g-sensing-result)s, which links to [ISAC architecture](isac-architecture.html);
- zones for vulnerable road users, power-efficient communication for pedestrians and session-oriented services;
- a set of APIs.

![A layered diagram with V2X applications on top, the V2X application enabler and SEAL services in the middle, and the 3GPP system with PC5 and Uu below. This is an original telcodex.io diagram.](images/v2x-enabler-layers.svg "Enabler layers for V2X")

## Edge and deployment

Both documents have annexes on edge computing and roadside unit options, which tie to [edge computing](edge-computing.html).

## In short

- V2X uses two paths: direct PC5 and network Uu, which can be used independently.
- TS 23.287 defines the 5G architecture, policy, quality and server discovery for V2X.
- TS 23.286 defines the application enabler with registration, messaging, monitoring and map support.

## Where to look in the specifications

- TS 23.287: 5G system architecture enhancements for V2X.
- TS 23.286: application layer support for V2X.
- TR 38.914: the statement that LTE V2X and NR sidelink are reused as they are.
