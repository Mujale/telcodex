# Service requirements baseline

[Stage 1](glossary.html#g-stage-1-2-3) specifications describe services from the user's side, before any architecture is chosen. Four of them give the baseline that 6G requirements refer back to: the 5G service requirements, the general service principles, the accessibility rules for roaming and network selection, and the public warning system. This page summarises each, with the release stamp it carries.

> **Status:** Stage 1, normative service requirements. TS 22.261 is stamped Release 20; TS 22.101, TS 22.011 and TS 22.268 carry Release 21 stamps in the supplied set, and the latter three already mention a 6G RAN among the access types they apply to. The summary of TS 22.268 is thin, and its title is not captured in the source, so details here are limited.

![Four boxes for TS 22.261, TS 22.101, TS 22.011 and TS 22.268 with their themes. This is an original telcodex.io diagram titled Four stage 1 baseline texts.](images/stage1-requirement-families.svg "Four stage 1 baseline texts")

## 5G service requirements (TS 22.261)

This is the broadest of the four. It begins with migration to 5G, where in principle all 4G capabilities are supported with some explicit exclusions, then moves through network slicing, mobility, multiple access technologies, efficient use of resources, priority and quality of service, exposure of capabilities, broadcast and multicast, energy efficiency, roaming and many vertical topics. Network slicing requirements cover creating and selecting slices, isolating them, setting capacity limits and rejecting users when a slice is full, with exemptions for priority services. Recent additions in the supplied version include AI/ML model transfer, ambient IoT, wireless sensing and timing resiliency. Later [core](core.html) and [AI](ai-and-analytics.html) pages show how these requirements are met in the system.

## Service principles (TS 22.101)

This text sets high-level principles for mobile networks: a single integrated system, services across environments, shared networks and network sharing, efficient use of resources and the handling of traffic patterns, and selected IP traffic offload. It also covers emergency calls, numbering and identification, subscriber identity modules, charging principles, roaming, voice call continuity, user data convergence and flexible steering of services. Its network sharing principles connect to the [architecture](architecture.html) section, where sharing is part of the system design.

## Accessibility and roaming (TS 22.011)

TS 22.011 describes how a phone finds and keeps service. It defines international and national roaming, roaming in shared networks (now including 6G RAN sharing), location registration, and the rules for choosing a network. A device supports automatic and manual selection and defaults to the last-used mode. It keeps stored lists of preferred networks, supports user reselection, retries periodically and can be steered by the home operator. The text also covers access control classes and barring, emergency access, restriction of subscribers' access, and a user-activated mode that blocks data except for exempt services.

![Five steps of PLMN selection from switch-on to periodic retries. This is an original telcodex.io diagram titled PLMN selection in outline.](images/plmn-selection-flow.svg "PLMN selection in outline")

## Public warning system (TS 22.268)

The warning service broadcasts emergency messages to every compatible phone in an area, with no acknowledgement and without interrupting an active call or data session. Messages are processed in order, the provider's content is not altered, and notifications should avoid links or dialable numbers to prevent congestion. The requirements apply to GSM, UMTS, LTE, 5G, satellite variants and 6G RAN, with regional systems covered by additions. The core and restoration side is covered on [restoration and resilience](restoration-and-resilience.html).

![Four steps of public warning broadcast from provider to phone. This is an original telcodex.io diagram titled Public warning broadcast.](images/pws-broadcast-concept.svg "Public warning broadcast concept")

## How 6G builds on the baseline

The 6G service study states that 5G requirements carry over unless noted. Where a baseline text now names a 6G RAN, it signals that the stage 1 groundwork is being laid ahead of the later stages. For vocabulary, see [PLMN](glossary.html#g-plmn) and [PWS](glossary.html#g-pws) in the glossary, and for the study side read [usage scenarios](6g-usage-scenarios.html).

## In short

- TS 22.261, 22.101, 22.011 and 22.268 form the stage 1 baseline.
- Three of them carry Release 21 stamps and mention 6G RAN.
- The summary of TS 22.268 is thin, so this page keeps to its main behaviours.

## Where to look in the specifications

- TS 22.261 clauses 5 and 6 - migration, slicing, mobility and more.
- TS 22.101 clauses 4 and 7 to 20 - service principles and multimedia principles.
- TS 22.011 clauses 2 to 4 - roaming, network selection and access control.
- TS 22.268 clause 4 - warning notification requirements.
