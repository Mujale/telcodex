# Small data and personal IoT

Not every connected thing sends video. Many send a few bytes now and then, and a smart home or a body-area network may need its own local structure. This page covers three related pieces of the supplied set: a messaging service for massive IoT, delivery of data that is not IP packets, and the application layer for [personal IoT network](glossary.html#g-pin)s.

> **Status:** TS 29.538 and TS 23.542 are Release 20 specifications. For NIDD, the supplied summary of TS 29.542 gives only its title and TS 29.541 has no title captured, so this page treats them lightly. Nothing here is specific to 6G.

## MSGin5G: messages for massive IoT

[MSGin5G](glossary.html#g-msgin5g) is an application-layer service for massive IoT communication, both thing to thing and person to thing. TS 29.538 is the stage 3 definition of its HTTP and JSON interfaces, while the architecture and flows are in TS 23.554. It supports several messaging models: one-to-one exchange, traffic between an application and a single device in either direction, group messages, broadcast messages and topic-based messages.

![A diagram of an application server, a messaging server and three gateways for legacy, non-3GPP and broadcast delivery. This is an original telcodex.io diagram.](images/msgin5g-concept.svg "Servers and gateways in the messaging service")

The pieces are a messaging server, which exchanges messages with application servers, gateways and other servers, and message gateways, which link different delivery mechanisms and keep messages intact. Three gateway types exist: legacy 3GPP, non-3GPP and broadcast. The service APIs fall into three groups.

- **Registration.** An application server registers and deregisters. Registration carries an identifier, optionally an application identifier, a target address for messages and reports, an expiry time and a list of groups the server will control. The response is a created resource and an acknowledgement, and redirection to another server is allowed.
- **Message delivery.** The server accepts messages and delivery reports from application servers, from the legacy and non-3GPP gateways acting for their devices, and from other servers; the broadcast gateway sends reports only. The summary mentions segmentation and [store-and-forward](glossary.html#g-store-and-forward) parameters for messages that are large or whose receiver is unavailable.
- **Topic list events.** Parties subscribe to a list of messaging topics or to a single topic and receive notifications.

The gateway APIs deliver messages through the legacy, non-3GPP and broadcast routes. The specification also covers common API conventions, security with the common API framework and the use of network capabilities. Its security usage is consistent with [CAPIF and exposure](capif-and-exposure.html).

## Data without IP

Some devices send data that is not formatted as IP packets. What the session function offers for [non-IP data delivery](glossary.html#g-nidd) is specified in TS 29.542, and a related specification, TS 29.541, is also in the set with its title not captured. In the satellite voice study, non-IP data was one way of saving header bytes, as described on [voice, security and charging over satellite](satellite-voice-security-charging.html). The wider catalogue of services is on [NF service APIs](nf-service-apis.html).

![A comparison of three small-data paths: messaging through a server, non-IP delivery through the core and personal network traffic through a gateway. This is an original telcodex.io diagram.](images/small-data-paths.svg "Three ways to move small data")

## Personal IoT networks

A personal IoT network (PIN) is a set of devices that belong together, such as a wearable and a phone, with a gateway to the 5G system. TS 23.542 specifies the application enabler layer for it. A PIN has at least one element with management capability ([PEMC](glossary.html#g-pemc)) and at least one with gateway capability ([PEGC](glossary.html#g-pegc)). The enabler has a client in the PIN elements and a server in the data network, and the server talks to application servers through the common API framework.

![A diagram of a personal network with a management element, a gateway element and ordinary elements, connected to a server in the data network. This is an original telcodex.io diagram.](images/pin-architecture-concept.svg "Elements and server of a personal IoT network")

The specification lists reference points PIN-1 to PIN-12, cardinality rules, identities and profiles. The procedures cover:

- discovery of the PIN server, registration of elements and creation, deletion and modification of a network;
- discovery of networks and management of elements joining, leaving and being removed;
- status subscription, activation, deactivation, heartbeat and connectivity subscription;
- enabling communication through the 5G system and switching a service between elements;
- discovery and registration of application servers, service continuity and authorisation;
- exposure of information such as a tethering group.

Architectural requirements stress protected communication, authentication and privacy, and they ask elements to publish the key performance indicators they need or support. For the enabler layer in general see [SEAL and application enablement](seal-and-application-enablement.html).

## In short

- MSGin5G offers servers and gateways for small messages in several models and routes.
- Non-IP data delivery avoids IP headers for small payloads.
- Personal IoT networks are managed by an application enabler with a client, a server and gateway and management elements.

## Where to look in the specifications

- TS 29.538: MSGin5G service APIs.
- TS 29.542 and TS 29.541: non-IP data delivery services (limited detail in the supplied set).
- TS 23.542: application layer support for personal IoT networks.
