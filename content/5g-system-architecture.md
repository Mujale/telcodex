# 5G system architecture

The 5G system architecture is the base that 6G studies measure themselves against. It is defined in TS 23.501, a large stage 2 specification stamped Release 20. This page gives you the working vocabulary: the principles, the main network function roles, the ways devices connect, and the families of special services built on top.

> **Status:** Normative baseline (TS 23.501, version 20.3.0, September 2026). It describes 5G and 5G-Advanced, not 6G. The supplied summary of this specification condenses large tables, so the page stays at the level of roles and features.

## Principles in one paragraph

The architecture separates control from user traffic, lets functions be developed and scaled independently, and has functions offer services to each other over a common framework instead of fixed point-to-point links. The specification covers reference architectures for the common case and for many variants: roaming, interworking with the 4G core, non-3GPP access, SMS, IMS, location services, 5G LAN-type service and time-sensitive communication.

![Eight network function boxes on a common service-based bus. This is an original telcodex.io diagram titled Service-based idea.](images/sba-bus-concept.svg "The service-based idea: functions share one fabric")

## Roles to know

[AMF](glossary.html#g-amf) handles registration, connection and mobility. [SMF](glossary.html#g-smf) manages data sessions. [UPF](glossary.html#g-upf) forwards and anchors user data. [PCF](glossary.html#g-pcf) provides policy. [UDM](glossary.html#g-udm-udr) holds subscription data. NRF registers and discovers function instances. NSSF helps select network slices, [NEF](glossary.html#g-nef) exposes capabilities to third parties and NWDAF supplies analytics. The specification also describes how functions discover and select each other and defines the service framework that governs how they communicate.

![Ten role boxes: AMF, SMF, UPF, PCF, UDM, AUSF, NRF, NSSF, NEF and NWDAF. This is an original telcodex.io diagram titled Ten roles to know first.](images/nf-roles-grid.svg "Ten roles to know first")

## Many accesses, one core

Devices can attach through 3GPP radio, through untrusted or trusted non-3GPP access such as WLAN, through wireline access, and, for devices without 5G signalling, through a dedicated arrangement for non-5G-capable devices. Traffic can be steered, switched or split across two accesses using the ATSSS feature, and a simplified non-seamless WLAN offload also exists. Satellite access and satellite backhaul have their own clauses.

![Four access types converging on one 5G core. This is an original telcodex.io diagram titled Many accesses, one core.](images/access-types-converge.svg "Many accesses, one core")

## Feature families

Beyond the basics, TS 23.501 covers network slicing with admission control, edge computing support, policy control, charging, load and congestion control, non-public networks, cellular IoT, time-sensitive communication with TSN and DetNet bridging, XR and interactive media, multi-USIM devices, remote credential provisioning, disaster roaming, reduced-capability devices, personal IoT networks, AI/ML assistance for application-layer operations, network controlled repeaters, a mobile base station with wireless backhaul, small femto cells, energy efficiency and saving, and user plane media distribution. Each of these has its own clause, and many show up again on later pages, for example [network slicing](network-slicing.html), [edge computing](edge-computing.html) and [energy saving](energy-saving-architecture.html).

## Mobility and session basics

Registration and connection management track a device's presence. Mobility restrictions and radio frequency selection policy shape where it may go. Session management creates PDU sessions with a QoS model that maps traffic to flows. The procedures that realise these are in TS 23.502; read [5G procedures](5g-procedures.html) next. For the legacy equivalent, see [EPC and 4G baseline](epc-4g-baseline.html).

## Why 6G pages come back to this

The [6G architecture requirements](6g-architecture-requirements.html) mention simplification, flexible routing and service awareness. You can only judge those against the 5G design described here. The [5G core vs 6G core](5g-core-vs-6g-core.html) page makes that comparison directly.

## In short

- The 5G architecture separates control and user plane and uses service-based interactions.
- Access can be 3GPP, non-3GPP, wireline or satellite.
- A long list of special services builds on the basic design.

## Where to look in the specifications

- TS 23.501 clauses 4.1 to 4.4 - principles and reference architecture.
- TS 23.501 clause 5 - system-wide functions such as sessions, slicing, QoS and edge.
- TS 23.501 clauses 6 and 7 - network function descriptions and service framework.
