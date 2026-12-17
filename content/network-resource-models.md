# Network resource models

A network resource model, NRM, describes the things an operator manages: radio cells, core functions, slices and their attributes and relationships. Without agreed models, a management system and a network from different sources could not exchange configuration or reports. This page is a reference map: what each model family covers and which specification to open for which question.

> **Status:** Normative baseline, Release 20. TS 28.541 is version 20.4.1 and TS 28.622 is version 20.4.0. The summary of TS 28.541 in the supplied set holds mostly the table of contents (the clause bodies are in other parts), so this page relies on the headings. Attribute tables are not reproduced.

## What a model contains

A model is made of information object classes with attributes, relationships and notifications. It comes at different levels. Stage 1 gives requirements. Stage 2 gives the information service, the abstract model. Stage 3 gives solution sets, which are concrete encodings such as OpenAPI for REST and YANG for NETCONF. This split lets one information model have several encodings. See the [NRM](glossary.html#g-nrm) and [solution set](glossary.html#g-solution-set) entries.

![Information model on top, with OpenAPI, YANG and legacy solution sets as encodings below. This is an original telcodex.io diagram.](images/is-vs-solution-set.svg "Information service and solution sets")

## The generic model

TS 28.622 defines the generic NRM information service. It covers containment and naming, so that every object has a place in a tree and a unique name. It also includes the management service agent for the service-based architecture, a container for vendor-specific data, links and end points, notification subscription control, heartbeat control, lists of lost notifications and supported notifications. It defines jobs for performance metrics, threshold monitoring, trace, minimisation of drive tests, UE measurements and quality of experience collection.

![A tree of managed objects with containment and a naming path. This is an original telcodex.io diagram.](images/nrm-containment-concept.svg "Containment in a resource model")

## The 5G models

- TS 28.540 states stage 1 requirements for the NR, radio access network, 5G core and slice models.
- TS 28.541 holds the 5G NRM: radio (clause 4), core (clause 5), IMS support in the service-based architecture (clause 5A) and slices (clause 6), plus OpenAPI and YANG solution sets (clause 7). Annexes cover cell state handling, slice state handling, managed service state handling, the quality of service model for the radio network and a summary of management support for core and radio features.

## The 4G model family

For the 4G radio network, TS 28.657 gives requirements only, TS 28.658 gives the information service and a solution set specification completes the family (TS 28.659). The information service covers eNB and ng-eNB functions, cells for frequency and time division, neighbour relations, multicast areas, relay nodes, cell outage compensation, quality of service mapping and satellite IoT support, among others.

## Model design rules

TS 32.156 defines the repertoire for modelling: naming rules, attribute properties, relationship types, stereotypes, life-cycle status and the deprecation procedure, support qualifiers and diagram requirements. It exists so that models stay consistent, and its title mentions a fixed mobile convergence model. It is a good reference when you wonder why models look the way they do.

![A table-like map of which specification family answers which model question. This is an original telcodex.io diagram.](images/spec-family-map-management.svg "Which specification for which question")

## Which spec for which question

| Question | Open |
|---|---|
| How are objects named and contained? | TS 28.622 |
| What does a 5G radio cell look like in the model? | TS 28.541, clause 4 |
| How is a slice represented? | TS 28.541, clause 6 |
| What is the REST or YANG encoding? | solution set clauses and annexes |
| How are model rules written? | TS 32.156 |
| What are the 4G radio objects? | TS 28.658 |

Slice objects are the [NSI and NSSI](glossary.html#g-nsi-nssi). Provisioning of these objects is in [provisioning, slices and onboarding](provisioning-slices-onboarding.html), measurement jobs are in [performance, fault and trace](performance-fault-and-trace.html), and the architecture that carries them in [SBMA management architecture](sbma-management-architecture.html). See [management](management.html) for the hub.

## In short

- Models describe managed things at requirements, information service and solution set levels.
- The generic model gives naming and common jobs; the 5G model adds radio, core and slices.
- Use the table to choose the right specification.

## Where to look in the specifications

- TS 28.622 and TS 28.623 - generic model and its solution set.
- TS 28.540 and TS 28.541 - 5G model requirements and the model.
- TS 28.657, 28.658, 28.659 - 4G radio model family.
- TS 32.156 - modelling rules.
