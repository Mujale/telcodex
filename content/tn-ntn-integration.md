# TN-NTN integration

Terrestrial networks (TN) and non-terrestrial networks ([NTN](glossary.html#g-ntn)) are specified side by side, but a person carrying a phone does not care which one is serving them. This page explains how the supplied documents treat movement and continuity between the two, and what the 6G studies ask for. It builds on [NTN in 3GPP](ntn-3gpp.html) and on the RAN pages about [radio resource management](nr-rrm.html) and [mobility](ltm-and-mobility.html).

> **Status:** The mobility behaviour comes from Release 20 test requirements (TS 38.133) and is baseline content. Multi-orbit continuity is a set of study use cases (TR 22.887). The 6G requirement for a harmonised design is a requirement area in the 6G radio study (TR 38.914), not a specified feature.

## What integration means

Integration here means that a device can keep its service when it moves between ground cells and satellite cells, or between satellites of different orbits. Three kinds of movement appear in the sources:

1. Cell reselection while the device is idle.
2. Handover while the device is connected.
3. Choosing between several access types for the same service, for example when a rural user has a weak ground signal and a satellite is available.

![A device moving between a ground cell and a satellite cell with a handover arrow between them. This is an original telcodex.io diagram.](images/tn-ntn-handover-concept.svg "Movement between ground and satellite cells")

## Mobility in the radio resource tests

The RRM requirements in TS 38.133 describe how quickly and accurately a device must react when it moves. Their satellite-related parts cover cell reselection and handover for satellite access, conditional handover with satellite cells, and devices with reduced capability that use satellite access. These are conformance targets, so they tell you what behaviour is checked, not how an operator should plan a network. The general principles of handover and measurement are explained on the [RRM page](nr-rrm.html), and the [reduced-capability](glossary.html#g-redcap) device class is described in [NR radio feature families](nr-radio-feature-families.html).

The handover part of the requirements also names satellite switching with re-synchronisation, and many other families, such as transmit timing, [timing advance](glossary.html#g-timing-advance), radio link monitoring, beam failure recovery and positioning measurements, have their own satellite variants. Even the relaxed-measurement rules mention inter-frequency measurement with an NTN carrier.

Some satellite-specific facts make these tests different from ground tests. Satellite cells can be fixed to the Earth for a while or move with the satellite, so the network must tell the device when a cell will stop being available. Delay and Doppler also change what a device should expect when it measures a neighbour. The sources for this page do not give the detailed timing values, so none are quoted here.

## Multi-orbit continuity as a service need

The satellite phase 4 study (TR 22.887) has several use cases about using more than one orbit. They include service continuity through multi-orbit access, moving between orbit networks for people in remote areas, spreading traffic over satellites of different orbits and combining ground and multi-orbit access. Each use case lists potential requirements that the study later consolidates. The detail is on [satellite service scenarios](satellite-service-scenarios.html).

![A device connected through two orbit layers with a switch between them. This is an original telcodex.io diagram.](images/multi-orbit-continuity.svg "Continuity across orbit layers")

## What the 6G study asks for

The 6G radio study lists NTN as one of its requirement areas. It asks for interworking and mobility within NTN, and between ground and satellite access, across [geostationary](glossary.html#g-geo), medium and low orbits, several orbits at once and [high-altitude platforms](glossary.html#g-haps). It also asks for ground and satellite access to be designed in a harmonised way. Another requirement concerns operation without satellite positioning, covered on [GNSS-resilient NTN](gnss-resilient-ntn.html). These are goals; the supplied documents do not say how they will be met.

## Claims this page avoids

Some popular statements about satellite integration, such as which release first supported multi-connectivity, are not stated in the supplied sources, so they are not repeated. If you need that, check the release descriptions on [3GPP releases and specifications](3gpp-releases-and-specs.html).

## How it relates to the rest

Radio parameters for satellite devices are on [NTN radio requirements](ntn-radio-requirements.html). Architecture questions, such as how the core sees a satellite, appear in [5G system architecture](5g-system-architecture.html) and in the [IMS](glossary.html#g-ims) voice study on [voice, security and charging over satellite](satellite-voice-security-charging.html).

## In short

- Integration means keeping service while moving between ground and satellite access or between orbits.
- Today's mobility behaviour is tested through TS 38.133 requirements; multi-orbit continuity is a study need.
- The 6G radio study asks for harmonised ground and satellite design and mobility across orbit types.

## Where to look in the specifications

- TS 38.133: RRM requirements, including satellite-related reselection and handover tests.
- TR 22.887: multi-orbit use cases and consolidated requirements.
- TR 38.914: NTN scenario and requirement area for the 6G radio study.
- TR 23.700-19: satellite integration study.
