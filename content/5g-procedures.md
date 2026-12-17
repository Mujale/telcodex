# 5G procedures

If the architecture page tells you who the actors are, the procedures specification tells you what they do together. TS 23.502 is the companion to TS 23.501 and describes the end-to-end flows of the 5G system, plus the services each network function offers. This page groups those procedures into families so you can find the right clause quickly.

> **Status:** Normative baseline (TS 23.502, version 20.3.0, September 2026). It is a very large document, and the supplied summary lists features by clause rather than reproducing flows. This page therefore describes families and purpose, not step-by-step message sequences.

## The big picture

TS 23.502 has two main halves. Clause 4 covers procedures: flows that cross several network functions. Clause 5 defines the services each function exposes, and the operations behind them. Annexes add drafting rules and special topics. When you read a procedure, remember that it is built from those service operations.

![Nine boxes grouping procedures into families. This is an original telcodex.io diagram titled Procedure families.](images/procedure-families.svg "Procedure families in the 5G procedures specification")

## Registration, connection and mobility

This family describes how a device registers, becomes reachable, moves between areas and is released. It includes the connection management states, mobility updates, handover between radio nodes, and location reporting from the radio. Its steps link the [AMF](glossary.html#g-amf), the authentication and subscription functions and the radio network.

![Five steps of a registration outline from request to acceptance. This is an original telcodex.io diagram titled Registration in outline.](images/registration-flow-concept.svg "Registration in outline")

## Session management

Session procedures create, modify and release PDU sessions and coordinate the [SMF](glossary.html#g-smf) with the [UPF](glossary.html#g-upf). They cover the N4 interaction between those two, user profile handling, and security checks such as ME identity check. A variant with an intermediate or visited SMF supports areas where the main SMF does not serve.

![Five steps of a data session from request to release. This is an original telcodex.io diagram titled A data session over time.](images/pdu-session-lifecycle.svg "A data session over time")

## Interworking and special access

Procedures for interworking with the 4G core cover the case with the N26 interface and the case without it, and the handling of untrusted and trusted non-3GPP access and devices without 5G signalling. See [EPC and 4G baseline](epc-4g-baseline.html) for the other side. Several services get dedicated flows, among them SMS carried in NAS, emergency calls, voice over IMS, location services, 5G LAN-type services and dual connectivity.

## Exposure and policy

Network exposure procedures let external applications subscribe to events, provision parameters, influence traffic routing, request QoS and name a chargeable party. They connect to the exposure work on the [core pages](core.html) such as [capability exposure](capif-and-exposure.html). The policy framework covers access and mobility policy, session management policy and UE policy associations, plus background data transfer and spending limits with the charging function. The [policy page](policy-control-and-ursp.html) goes deeper.

## The service framework

The framework procedures register functions with the repository function, support discovery and selection, and allow indirect communication through a proxy. A subset handles the management of packet flow descriptions and updates to device parameters, and reports secondary radio usage.

## Multi-access, IoT, timing and energy

Further families include multi-access PDU sessions that use more than one access at once, cellular IoT data delivery with control-plane data and non-IP data delivery through exposure, context transfer between functions, subscription-based timing distribution, and the collection and exposure of energy consumption. The latter links to [energy saving architecture](energy-saving-architecture.html).

## Reading tips

Start with the table of procedures in clause 4 and follow the references to clause 5 services. The [glossary](glossary.html#g-nrf) lists the main function names. For resilience-related flows see [restoration and resilience](restoration-and-resilience.html).

## In short

- TS 23.502 has procedures in clause 4 and function services in clause 5.
- Families: registration and mobility, sessions, interworking, exposure, policy, service framework, multi-access, IoT, timing and energy.
- It is a large baseline text; use clause numbers to navigate.

## Where to look in the specifications

- TS 23.502 clause 4.2 and 4.3 - connection, registration, mobility and session management.
- TS 23.502 clause 4.11 - interworking with the 4G core.
- TS 23.502 clauses 4.15 to 4.17 - exposure, policy and the service framework.
- TS 23.502 clause 5.2 - network function services.
