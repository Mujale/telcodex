# Multicast and broadcast services

Sending the same content to many devices one by one wastes radio and core resources. Multicast and broadcast services let the network send once and have many devices receive. This page covers how 5G does it, the session model and what a study adds at the application layer.

> **Status:** Normative baseline plus a study. TS 23.247 is Release 20 (version 20.0.0). TR 23.700-52 is a study in the supplied set. The summary of TS 23.247 notes that its tables were only read from captions, so parameter lists are not reproduced.

## Two ways to deliver

TS 23.247 describes the multicast and broadcast service concept and its delivery methods. In broadcast, content goes to everyone in an area who can receive it, and no join is needed. In multicast, only devices that have joined a group receive, so the network knows who is listening. The specification covers both, and also how content can be moved between a shared delivery and individual delivery for a device.

![Broadcast reaches all in an area while multicast reaches only joined devices. This is an original telcodex.io diagram.](images/mbs-delivery-modes.svg "Broadcast and multicast delivery")

## Session model

A multicast session has states that describe whether it is active and who has joined. The specification defines the state model, the context kept for a session, the identities that name it and the signalling that moves it between states. Identifiers include a session identifier, a temporary mobile group identity ([TMGI](glossary.html#g-tmgi)) and source-specific multicast addressing, plus identifiers for flexible service areas and associated sessions.

![States of a multicast session from created through joined and active to released. This is an original telcodex.io diagram.](images/mbs-session-states.svg "A multicast session over time")

## Architecture and features

The architecture lists functional entities and reference points and interworking with the 4G multimedia broadcast system. Further topics in TS 23.247 include authorisation of devices and applications, subscription data, local and location-dependent services, quality of service and policy, user plane handling, service announcement, paging and security, group message delivery, power saving for devices, reception while in the inactive radio state, resource sharing between networks that share infrastructure, broadcast for reduced capability devices, quality of experience collection, broadcast over satellite access and roaming access to a visited network. Radio side support is explained under [RRM](nr-rrm.html), and [network slicing](network-slicing.html) and [policy control](policy-control-and-ursp.html) define how quality applies.

## The application-layer study

SEAL data delivery (SEALDD, in TS 23.433) offers data delivery services to application providers using network capabilities. TR 23.700-52 studies its next phase. It examines unified multicast and broadcast delivery over both 4G and 5G, the user plane aspects of the delivery server interfaces, and traffic patterns where the application interaction is not continuous. Five solutions are listed: protocol stack and entity updates, a multicast service, a broadcast service, delivery through an NRM server (the summary does not expand the abbreviation), and a converged service, followed by an evaluation and conclusions. As a study its outcomes are not yet requirements.

## Related topics

Multicast is useful for public warning and group services; see [mission critical services](mission-critical-services.html), [media and XR](media-and-xr.html) for streaming and the [5G system architecture](5g-system-architecture.html) for how the [UPF](glossary.html#g-upf) carries it under control of the [SMF](glossary.html#g-smf). Reliability of the multicast path is covered in [restoration and resilience](restoration-and-resilience.html).

## In short

- Broadcast needs no join; multicast reaches a joined group.
- A session has a state model and a set of identifiers.
- A study looks at unified delivery over 4G and 5G at the application layer.

## Where to look in the specifications

- TS 23.247 - architectural enhancements for 5G multicast-broadcast services.
- TR 23.700-52 - study on SEAL data delivery, phase 3.
- TS 23.433 - SEALDD, referenced by the study.
