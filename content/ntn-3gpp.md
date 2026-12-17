# Non-terrestrial networks (NTN)

A non-terrestrial network gives devices coverage from something that is not a tower on the ground, mainly a satellite and, in some studies, a high-altitude platform. This section explains how the supplied 3GPP documents describe that idea: the radio rules for satellite access nodes and devices, the scenarios the service studies care about, the work on operating without satellite positioning, and the [IMS](glossary.html#g-ims) voice and security studies for very narrow satellite links. It is a good place to start if you wonder how satellite and ground access are meant to fit one system.

> **Status:** Mostly Release 20 normative RF specifications (TS 38.101-5, TS 38.108, TS 36.102, TS 36.108) plus study reports (TR 22.887, TR 23.700-19, TR 38.742, TR 38.863, TR 36.764, TR 33.700-30, TR 26.940). The 6G radio study (TR 38.914) lists NTN as a deployment scenario and a requirement area, but no 6G NTN design exists in the supplied set.

![A strip showing the learning path stage that contains the satellite and NTN section. This is an original telcodex.io diagram.](images/path-ntn.svg "Where the NTN section sits in the learning path")

## The idea in one picture

In a terrestrial network the radio node sits on the ground and a device talks to it directly. In an [NTN](glossary.html#g-ntn) the radio signal passes through, or is generated on, an object in the sky. Two payload styles appear in the sources. With a transparent payload the satellite mainly relays the signal and the radio access node stays on the ground. With a regenerative payload the radio access node functions run on board. Between the satellite and the ground there is a feeder link, and between the satellite and the device there is a service link.

![A simple picture of a device, a satellite and a gateway on the ground connected to the core, showing the service link and the feeder link. This is an original telcodex.io diagram.](images/ntn-architecture-concept.svg "Service link, feeder link and the two payload styles")

The 6G radio study (TR 38.914) describes its NTN scenario with a wide range of orbits, from very [low Earth orbit](glossary.html#g-leo) up to the [geostationary](glossary.html#g-geo) orbit, and with both payload styles. It also treats large cells and continuous coverage as the aim, and it names positioning and energy saving as points of emphasis. The study's NTN requirement area asks for interworking and mobility inside NTN and between ground and satellite access, covering geostationary, medium and low orbits, several orbits at once and [high-altitude platforms](glossary.html#g-haps), with one harmonised design for ground and satellite access.

![A ladder of orbit families from very low Earth orbit through low and medium orbits to the geostationary orbit. This is an original telcodex.io diagram.](images/ntn-orbits-ladder.svg "Orbit families named in the 6G radio study")

## What this section covers

- [TN-NTN integration](tn-ntn-integration.html): how a device could move between ground and satellite access, as seen from the mobility test requirements and the 6G requirement for one harmonised design.
- [NTN radio requirements](ntn-radio-requirements.html): bands, device and satellite access node requirements, LTE satellite access and coexistence studies.
- [GNSS-resilient NTN](gnss-resilient-ntn.html): what changes when the device cannot rely on satellite positioning for its uplink timing.
- [Satellite service scenarios](satellite-service-scenarios.html): the phase 4 use cases, from voice over geostationary access to switching between orbits.
- [Voice, security and charging over satellite](satellite-voice-security-charging.html): IMS voice for narrowband satellite devices, a low bit rate codec study and NAS security with store-and-forward satellites.

## How NTN differs from ground access

Three physical facts shape almost every NTN document. The distance is large, so delay is large; the geostationary round trip is far longer than anything on the ground. The satellite may move quickly, so frequency shifts change quickly as well, which is the Doppler effect. And cells may be fixed to a point on the Earth or move with the satellite, which changes how handover and cell reselection behave. The [radio resource management](nr-rrm.html) page of the RAN section shows where the mobility tests deal with these facts, and [mobility and LTM](ltm-and-mobility.html) explains the handover tools in general.

## Where NTN meets the rest of the site

NTN reuses the 5G radio and core rather than defining a separate system. The bands and coexistence rules connect to [spectrum, bands and coexistence](spectrum-bands-and-coexistence.html), and the device-side limits sit beside the ordinary [UE radio requirements](nr-ue-rf.html). For narrowband satellite devices the IoT side matters too, as [NB-IoT](glossary.html#g-nb-iot) is the access used in the IMS voice studies. Deployment scenarios of the 6G study are summarised in [6G deployment scenarios](6g-deployment-scenarios.html).

## What the sources do not say

The supplied set does not give a commercial timeline for satellite access, does not describe a 6G satellite architecture and does not contain orbit physics beyond the parameters used in the studies. This page therefore avoids those subjects.

## In short

- NTN means access through a satellite or a similar platform, with a service link to the device and a feeder link to the ground.
- The normative material is RF requirements for devices and satellite access nodes; the rest is study reports.
- The 6G radio study keeps NTN as a scenario and asks for a harmonised ground and satellite design.

## Where to look in the specifications

- TS 38.101-5 and TS 38.108: radio requirements for NR satellite devices and satellite access nodes.
- TS 36.102, TS 36.108 and TR 36.764: the LTE counterparts and the narrowband IoT satellite bands.
- TR 22.887: service use cases for phase 4 of satellite access.
- TR 23.700-19: satellite integration study, including IMS voice over narrowband geostationary access.
- TR 38.914: 6G radio study scenario and requirement area for NTN.
