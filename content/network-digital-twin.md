# Network digital twin

A [network digital twin](glossary.html#g-network-digital-twin-ndt) (NDT) is a software copy of one section of a mobile network. Operators can ask it what would happen if they changed something, without risking the live network. 3GPP has a management specification for twins and a phase 2 study, and the 6G use case study lists twin requirements. This page explains each.

> **Status:** TS 28.561 (version 20.2.0) is normative. TR 28.883 (version 20.0.0) is informative only. The 6G requirements come from TR 22.870 and are potential requirements. The summary of TS 28.561 notes that large attribute tables were summarised from the rows read.

## The concept

A twin has to reproduce behaviour closely enough that its answers stay near what the real network would do. TS 28.561 treats the twin as something the management system can create, configure, run and stop. A twin is managed through a management service ([MnS](glossary.html#g-mns)), in the same model described on [SBMA management architecture](sbma-management-architecture.html). It describes an NDT function and NDT jobs, with reports as results.

![A live network on one side, a virtual replica on the other and a synchronisation arrow between them. This is an original telcodex.io diagram.](images/ndt-concept.svg "A network and its digital twin")

## Jobs and states

Work is organised in NDT jobs. TS 28.561 describes control and lifecycle management of a job with a state model, and synchronisation with the real network. Jobs are created, run, reported and ended. Management operations map to the generic provisioning service (see [provisioning, slices and onboarding](provisioning-slices-onboarding.html)), and a RESTful solution set is provided. Annexes describe where twin functions can sit in the radio, core or across domains.

![States of a twin job from created through active to reporting and ended. This is an original telcodex.io diagram.](images/ndt-job-states.svg "States of a twin job")

## What twins are for

The specification names three kinds of support, plus advanced capabilities:

- support for network automation, for example testing a decision of a [closed loop](closed-loops-sons-and-analytics.html) first;
- support for verification, for example checking a planned change;
- support for data generation, to produce data when real data is scarce;
- advanced capabilities such as collaboration between twins, use of external data, reporting methods and discovery.

![Three uses: automation, verification and data generation, around the twin. This is an original telcodex.io diagram.](images/ndt-use-cases.svg "Uses of a network digital twin")

## Phase 2 study

TR 28.883 studies interaction with network and automation functions, collaboration between several twins, data collection to support twins and other use cases. One use case has the twin helping an [intent](glossary.html#g-intent) handling function with feasibility checks and exploration, which links to [intent-driven management](intent-management.html). The study ends with conclusions and recommendations for normative work.

## What the 6G study adds

TR 22.870 lists the twin among operational requirements: supporting autonomous networks and operation, receiving twin information such as suitable quality settings and function configuration, validating AI/ML models using the twin and collecting information about service outages. Its terminology clause describes the twin as a stand-in for part of a mobile network, used to emulate or simulate it. This links to [AI/ML management](ai-ml-management.html) and [autonomous networks](autonomous-networks.html). These are requirements only, with no architecture.

## Why the twin matters for operations

Changing a live network always carries risk. A twin lets an operator compare the effect of a planned change with the current state, repeat a scenario as often as needed, and produce data for training models when real data is limited. The specification does not say how accurate a twin must be; it only expects the twin to follow real behaviour closely enough for its results to be useful. Readers who want the security side of exposing twin data should check [security for new services](security-for-new-services.html) and the access control described on [provisioning, slices and onboarding](provisioning-slices-onboarding.html).

## In short

- A twin is a managed software copy that supports automation, verification and data generation.
- Management is through jobs, with a state model and synchronisation.
- Phase 2 and 6G requirements extend the idea but are not yet normative.

## Where to look in the specifications

- TS 28.561 - management aspects of network digital twins.
- TR 28.883 - study on twin management, phase 2.
- TR 22.870 - twin requirements for a future system.
