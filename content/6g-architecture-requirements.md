# 6G architecture requirements

No 6G architecture is specified in the supplied 3GPP material, but two studies list what such an architecture should achieve. The service study lists network-level requirements, and the radio study lists requirements for the radio access architecture. This page gathers both and keeps them labelled as requirements.

> **Status:** Study level. TR 22.870 (Release 20) and TR 38.914 (Release 20) list requirements, some of them still bracketed. They do not define functions, interfaces or protocols.

## Network-side requirement clusters

The service study's network aspects group into six clusters. Simplification asks for fewer signalling steps and faster service set-up. Flexible routing asks for efficient routing across multiple core networks of one operator. Service awareness asks the network to adapt to application demand while saving resources. Data and digital twin requirements cover collection, exposure and use of data, including a twin of the network. Autonomous management expects AI-enabled operation. Partner access lets subscribers use services in a partner network without a traditional roaming agreement.

![Six boxes for the architecture requirement clusters. This is an original telcodex.io diagram titled Requirement clusters.](images/architecture-requirement-clusters.svg "Requirement clusters across the two studies")

Other items in the same study include femtocells and local area networks with their own local authentication, event-triggered network sharing, support for different device types and a data collection framework that keeps personal identifiers out of exposed information. Each ties back to a numbered requirement in the consolidated clause, which is the right place to check wording; see [usage scenarios](6g-usage-scenarios.html) for how the consolidated list is built.

## Radio-side requirement clusters

The radio study asks for a standalone RAN, efficient sharing of spectrum with NR, and efficient mobility management with fast return to connected mode. It also asks for multi-point connectivity with spectrum aggregation in both directions, and for open multi-vendor interfaces between the RAN and the core, between RAN nodes, between central and distributed units, and between the control and user planes of the central unit. The 5G functional split is to be kept. The sharing options named are multi-operator core and radio configurations and indirect sharing, and slicing, service awareness, resilience beyond NR and lower cost and energy are all listed.

![A central RAN box with four interface spokes. This is an original telcodex.io diagram titled Open interfaces named in the radio study.](images/open-interfaces-concept.svg "Open interfaces named in the radio study")

## Data collection and privacy

The radio study asks for standardised measurement data collection to support AI/ML and sensing, under operator control and with user privacy, anonymity and consent preserved. The service study says exposure of [6G System Data](glossary.html#g-6g-system-data) must not carry personal identifiers, and its wording uses subscriber permission instead of the general term user consent. See [AI-native 6G](ai-native-6g.html) and [AI/ML enablement](aiml-enablement-layer.html) for how data and models are treated.

## Operations and management

Both studies ask for automatic configuration and optimisation, including neighbour relation and mobility optimisation and minimisation of drive tests, and for network performance monitoring. These foreshadow the work on [autonomous networks](autonomous-networks.html) and [management](management.html).

## Resilience and sustainability

Continued service during failure is a recurring theme in both studies; see [restoration and resilience](restoration-and-resilience.html). Lower energy consumption is a requirement on both the radio and the network side, linking to [energy and sustainability](energy-and-sustainability.html).

## What to compare with

To judge how new a requirement is, compare it with the baseline in the [5G system architecture](5g-system-architecture.html) and with the side-by-side view on [5G core vs 6G core](5g-core-vs-6g-core.html). The glossary entries for [CU / DU](glossary.html#g-cu-du) and [SBA](glossary.html#g-sba) help with terms.

## In short

- Six network-side clusters and a set of radio-side requirements shape the 6G architecture discussion.
- Open multi-vendor interfaces and a standalone RAN are radio-study requirements.
- None of the requirements define functions or protocols.

## Where to look in the specifications

- TR 22.870 clauses 5.9 and 14.1.1 - network aspects and consolidated requirements.
- TR 38.914 clauses 5.2 and 5.3 - architecture, migration and operational requirements.
