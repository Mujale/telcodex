# Management and automation

Management is how an operator configures, watches and repairs a network, and increasingly how it lets the network run itself. In 3GPP this work belongs to the SA5 area and covers management services, intent, closed loops, digital twins, resource models, provisioning, performance, fault handling and tracing. This section explains those parts in the order a newcomer needs them.

> **Status:** Mostly normative baseline from Release 20 management specifications (TS 28.xxx), with several studies and the 6G use case study (TR 22.870) adding requirements. The supplied set shows no separate 6G management specification. An earlier version of this section made claims about autonomy levels and zero-touch wording; neither appears in the supplied sources and both were removed.

![A strip showing the learning path stage that contains the management section. This is an original telcodex.io diagram.](images/path-management.svg "Where management sits in the learning path")

## The management building block

The central idea is the management service ([MnS](glossary.html#g-mns)). A producer offers a management capability, such as provisioning or performance reporting, and a consumer uses it. Automation uses the [closed control loop](glossary.html#g-closed-control-loop), [intent](glossary.html#g-intent) and the [Network Digital Twin](glossary.html#g-network-digital-twin-ndt). Producers and consumers are described in TS 28.533 as the foundation of a service-based management architecture. Details are on [SBMA management architecture](sbma-management-architecture.html).

![A map of management topics around the management service building block. This is an original telcodex.io diagram.](images/management-map.svg "A map of the management topics")

## What the section covers

- [Intent-driven management](intent-management.html): stating a goal and letting the system work out the steps.
- [Autonomous networks](autonomous-networks.html): the building blocks that exist today and what the 6G study asks for.
- [Closed loops, SON and analytics](closed-loops-sons-and-analytics.html): monitoring, analysis, decision and execution without a person in the middle.
- [Network digital twin](network-digital-twin.html): a virtual copy used to test and predict.
- [SBMA management architecture](sbma-management-architecture.html): producers, consumers, discovery and data.
- [Network resource models](network-resource-models.html): the information models that describe what is managed.
- [Provisioning, slices and onboarding](provisioning-slices-onboarding.html): creating and changing slices, plug and connect, access control.
- [Performance, fault and trace](performance-fault-and-trace.html): measuring, alarming and recording.

## How it connects to the rest of the site

Management touches almost everything. [AI/ML management](ai-ml-management.html) belongs to the [AI and analytics](ai-and-analytics.html) section. [Energy saving architecture](energy-saving-architecture.html) uses management indicators. Exposure of management services uses the framework in [CAPIF and exposure](capif-and-exposure.html). Slice management relates to [network slicing](network-slicing.html). The 6G use case study adds requirements such as autonomous operations and a digital twin; see [6G architecture requirements](6g-architecture-requirements.html).

## A suggested reading order

Read the building block page first, then intent, then autonomous networks and closed loops, which together describe the automation story. After that, the digital twin shows how automation can be tested. The model, provisioning and measurement pages are reference material to return to when you need them.

## In short

- Management is organised around management services offered by producers to consumers.
- Intent, closed loops, analytics and digital twins are the automation building blocks.
- Models, provisioning and measurements are the reference layer underneath.

## Where to look in the specifications

- TS 28.533 - management architecture framework.
- TS 28.312 and TS 28.567 - intent and closed control loops.
- TS 28.561 - network digital twin management.
- TR 22.870 - 6G requirements for autonomous operation and a digital twin.
