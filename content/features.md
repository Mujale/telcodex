# 6G features under study

This page is the map of feature areas that appear in the 6G studies. Use it to find the right detailed page, and to see at a glance how firm each area is in the supplied 3GPP material. Features here are study topics and requirements, not finished specifications.

> **Status:** Study level overall. Each feature below notes whether the supplied set includes a study report, a stage 1 requirement text, or baseline material from 5G and 5G-Advanced. A dash in the matrix means not found in the summaries, not that it does not exist.

## Eight feature areas

![A hub with eight feature areas around a central box. This is an original telcodex.io diagram titled Feature areas in the supplied sources.](images/features-map.svg "Feature areas found in the supplied sources")

- **AI and communication.** The service study lists 62 AI use cases and requirements for network AI agents, AI traffic and AI services. The radio study asks for support for AI for the network and the network for AI. See [AI and analytics](ai-and-analytics.html) and [AI-native 6G](ai-native-6g.html).
- **Integrated sensing and communication.** Radio signals used to detect and track objects, with a stage 1 specification (TS 22.137) and sensing KPIs in the radio study. See [sensing](isac.html).
- **Ubiquitous connectivity.** Satellite, high-altitude platforms and positioning, building on non-terrestrial work. See [satellite and NTN](ntn-3gpp.html).
- **Immersive communication.** Extended reality and holographic style services with composite requirements. See [media and XR](media-and-xr.html).
- **Energy and sustainability.** Energy as a service criterion and energy-saving tools. See [energy](energy-and-sustainability.html).
- **Resilience.** Operation through power outages and disasters. See [restoration and resilience](restoration-and-resilience.html).
- **Network digital twin and autonomy.** A virtual replica of a network and AI-enabled operations. See [management](management.html).
- **Massive IoT and ambient IoT.** Low-cost, low-power devices. The radio study keeps massive IoT separate from ambient IoT and narrowband IoT. See [ambient IoT](ambient-iot.html).

## How firm is each area?

![A matrix of seven feature areas against study report, stage 1 text and stage 2 or later baseline material.](images/features-status-matrix.svg "Where each feature area appears in the supplied set")

AI, non-terrestrial access, energy and resilience have the widest coverage: a study, a stage 1 text and baseline procedures or management material. Sensing and ambient IoT have study and stage 1 material in the set but no stage 2 in the summaries. The digital twin appears in the service study and in management work. In all cases the status labels on the individual pages remain the best guide.

## What is not here

Older descriptions of 6G often mention spectrum above 100 GHz, reconfigurable surfaces or a specific freeze date. None of those appear in the supplied 3GPP material, so telcodex.io does not present them as 3GPP positions. The radio study confines itself to frequencies up to the 52.6 GHz range for terrestrial use and the satellite bands in its NTN scenario; see [spectrum bands and coexistence](spectrum-bands-and-coexistence.html).

## Where each feature sits in the system

Features touch several layers. AI shows up in the [core](core.html), in [management](management.html) and in [radio mobility](ltm-and-mobility.html). Energy shows up in the radio KPI, the core policy work and the management KPI framework. Resilience shows up in restoration procedures and in the requirement lists. Reading by layer is covered in the [architecture](architecture.html) and [radio access](ran.html) sections, and the [glossary](glossary.html#g-isac) defines the main terms such as [ISAC](glossary.html#g-isac) and [NTN](glossary.html#g-ntn).

## In short

- Eight feature areas run through the studies, from AI and sensing to energy and resilience.
- Coverage differs by area: some have stage 1 text and baseline material, others only a study.
- Claims about frequencies above the ranges in the radio study are not confirmed by the set.

## Where to look in the specifications

- TR 22.870 clause 14 - consolidated requirements by feature area.
- TR 38.914 clause 5 - KPIs and requirements.
- TS 22.261 clauses 6.40 to 6.49 - stage 1 items for AI model transfer, sensing, ambient IoT and others.
