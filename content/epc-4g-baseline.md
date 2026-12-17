# EPC and the 4G baseline

The 4G core, the Evolved Packet Core, is still specified in Release 20, and 5G and 6G both have to work with it. This page explains the pieces you need to follow interworking: the EPS architecture, voice fallback, direct subscription-data interworking, packet data network interworking and the DNS-based selection of gateways. It is labelled legacy because the material describes the 4G era.

> **Status:** Legacy baseline, normative Release 20 texts (TS 23.401, 23.272, 23.632, 29.061, 29.303, 29.336). TS 23.401 is very large and the summary condenses tables. The 6G studies require mobility with the 4G core, not a new 4G design.

## The EPS architecture model

TS 23.401 describes the Evolved Packet System for LTE access. Its main entities are the MME for mobility and session control, the serving and packet gateways for the user plane, the HSS for subscriptions and the eNodeB on the radio side. It defines how a device attaches, how bearers carry traffic with their QoS, and how mobility works across idle and connected states, tracking areas and handovers. It also covers many features that 5G later reworked: local breakout, dual connectivity with NR, dedicated core networks, cellular IoT, satellite access and disaster roaming.

![Four boxes pairing 4G roles with their 5G counterparts. This is an original telcodex.io diagram titled Roughly matching roles.](images/epc-vs-5gc-roles.svg "Roughly matching roles in 4G and 5G")

## Voice fallback

CS fallback, specified in TS 23.272, lets a device on LTE use the circuit-switched network for voice by moving to a legacy cell when a call is made or received. It uses an interface between the MME and the circuit-switched switching centre to coordinate registration and paging, and it also supports SMS over that interface. The 6G studies say circuit-switched fallback need not be supported; see [migration and interworking](6g-migration-and-interworking.html) and the modern alternative on the [IMS pages](ims-voice-messaging.html).

![Five steps of circuit-switched fallback from LTE to a legacy cell and back. This is an original telcodex.io diagram titled Circuit-switched fallback.](images/csfb-concept.svg "Circuit-switched fallback concept")

## Direct interworking of subscription data

TS 23.632 describes how the 5G subscription database function and the 4G subscription server work together directly, using defined reference points and service-based interfaces. It covers identifiers, authentication, mobility between the two cores, IMS and SMS interworking, and exposure of events. It is the data-side companion to the mobility procedures in [5G procedures](5g-procedures.html).

## Packet data network interworking

TS 29.061 defines how the mobile packet network connects to external networks: classification of interworking, subscription checking, protection against address spoofing and message screening, plus older technologies such as X.25 and point-to-point protocol. TS 29.336 defines the Diameter interfaces between the HSS and application platforms, including the S6m and S6n interfaces used for exposure and identity lookup.

## DNS-based selection

TS 29.303 describes how a control node uses the domain name system to choose gateways, based on names built from the access point and location. It covers selection of serving and packet gateways and the extra rules for interworking with the 5G system. It excludes device-initiated discovery.

![Four steps of DNS-based node selection. This is an original telcodex.io diagram titled DNS based node selection.](images/dns-selection-concept.svg "DNS-based node selection")

## How to use this baseline

When a 6G requirement says mobility with the 4G core, the procedures here and in [5G procedures](5g-procedures.html) are the starting point. Terms such as the [PDU session](glossary.html#g-pdu-session) and [EPS](glossary.html#g-eps-epc) are defined in the glossary, and the [5G system architecture](5g-system-architecture.html) shows the modern counterparts such as the [AMF](glossary.html#g-amf).

## In short

- The 4G core remains specified in Release 20 and must interwork with 5G and 6G.
- Key pieces: EPS architecture, CS fallback, direct subscription data interworking, PDN interworking and DNS-based selection.
- The 6G studies keep 4G mobility but do not require circuit-switched fallback.

## Where to look in the specifications

- TS 23.401 - EPS architecture and procedures.
- TS 23.272 - circuit-switched fallback and SMS over SGs.
- TS 23.632 - direct interworking between the 5G and 4G subscription functions.
- TS 29.061, TS 29.303, TS 29.336 - PDN interworking, DNS procedures, HSS Diameter interfaces.
