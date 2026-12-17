# Mission-critical services

Mission-critical communication is the family of services built for people who cannot afford a failed call: police, fire and ambulance crews, but also transport and utility operators. The supplied 3GPP set describes push-to-talk, video and data services, a common architecture that they share and the way they are carried on 4G and 5G. This page organises the many documents by service so you can find the right one quickly.

> **Status:** Stage 1 requirements TS 22.179 and TS 22.280 are stamped Release 21 in the supplied set; the architecture and protocol specifications are Release 20 normative texts. TR 23.700-39 (logging and recording) is a study. TS 22.179 notes that many of its original requirements were moved into the common requirements document and are now void. The supplied summary of TS 23.280 is large, so only its structure is described here.

## The service family

Three services share a common core. [MCPTT](glossary.html#g-mcptt) is push-to-talk voice. [MCVideo](glossary.html#g-mcvideo) covers streaming and pull or push of video. [MCData](glossary.html#g-mcdata) covers short data, file distribution, streaming and IP connectivity. They are described in stage 1 by TS 22.179 and the common requirements in TS 22.280, and in stage 2 by one common architecture plus one document per service.

![A map showing the common architecture in the middle and three services around it, with the 5G and land mobile radio documents beside it. This is an original telcodex.io diagram.](images/mc-service-family.svg "The mission-critical service family")

## Stage 1: what users need

TS 22.179 describes MCPTT: group affiliation and the call model, request queuing, the user and device profile, priority, private calls with or without floor control, emergency and imminent-peril handling, floor control and override, transmit time limits, regrouping, audio performance indicators such as access time and mouth-to-ear latency, ambient listening, remotely initiated calls, interworking with other push-to-talk systems and railway radio, ad hoc group calls and off-network operation. TS 22.280 gathers requirements common to more than one service, including group communications, broadcast groups, late entry, priority, user identities and aliases, multiple devices, location, security, administration, open interfaces, recording and audit, interworking between services and operation in an isolated mode, as well as air-ground-air communication.

## Stage 2: the common architecture

TS 23.280 defines the common functional architecture: assumptions about service continuity and trust, architectural needs such as user profiles, group affiliation, bearer handling, migration between systems, interconnection, use of priorities, recording and a gateway device, business relationships, the functional model with its entities and reference points, identities and ways to deploy on the network, away from it and while roaming. Its procedures include configuration, group management and regrouping, pre-established sessions, relay use, authentication, multicast transmission, location, emergency alerts, priorities, interconnection, migration, sharing configuration, recording and replay.

![A diagram of an on-network group call showing a group of users, the service server and the floor arbitration. This is an original telcodex.io diagram.](images/mc-group-call-concept.svg "The idea of a mission-critical group call")

The service documents add the details: TS 23.379 for MCPTT (group and private calls, floor control, ambient listening, first-to-answer and ad hoc calls), TS 23.281 for MCVideo (group and private calls, video pull and push, transmission control and ambient viewing) and TS 23.282 for MCData (short data, file distribution, conversation management and a message store; the data streaming procedures are noted as not covered).

## Interworking and management

TS 23.283 specifies interworking with [land mobile radio](glossary.html#g-lmr) systems through an interworking function, covering group and private calls, floor control, emergencies, codec reconciliation, short data and key management for the radio-system end-to-end encryption. TS 24.483 defines the management objects that hold the configuration of devices, users, groups and services for the three services.

## On the 5G system

TS 23.289 covers only what differs from 4G when the services run on 5G: multiple access and session connectivity, quality of service, slicing, public and non-public networks, migration, [multicast and broadcast](glossary.html#g-mbs), proximity relays, interworking with 4G, congestion information exposure and use over satellite. See [network slicing](network-slicing.html) and [multicast and broadcast services](multicast-broadcast-services.html) for those building blocks and [proximity services and relays](prose-and-relays.html) for the relays.

![A diagram of deployment modes: on-network through the core, off-network directly between devices and through a relay. This is an original telcodex.io diagram.](images/mc-deployments.svg "Three ways to deploy mission-critical communication")

## Logging, recording and security

TR 23.700-39 studies logging and recording with five scenarios and 19 key issues, covering recording targets, session traffic, signalling, groups, off-network upload, encrypted communication and interconnection. TS 33.180 specifies the security: user authentication with an OpenID Connect profile, authorisation tokens, key distribution based on identity-based cryptography, key management servers, media and signalling protection and security for interconnection and an isolated mode. The location management protocol in TS 24.283 is covered on [positioning and location](positioning-and-location.html).

## In short

- Three services (push-to-talk, video, data) share a common architecture, with stage 1 requirements and a document per service.
- Separate specifications cover radio interworking, management objects, the 5G specifics and security.
- A study on logging and recording lists 19 key issues.

## Where to look in the specifications

- TS 22.179, TS 22.280: requirements.
- TS 23.280, TS 23.379, TS 23.281, TS 23.282: architecture and services.
- TS 23.283, TS 23.289, TS 24.483, TS 33.180: interworking, 5G, management objects and security.
- TR 23.700-39: logging and recording study.
