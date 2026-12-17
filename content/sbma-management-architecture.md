# SBMA management architecture

The service-based management architecture, SBMA, treats management capabilities as services that producers offer and consumers call, much like the service-based core. This page explains the building blocks defined in TS 28.533 and TS 28.537 and the studies that extend them.

> **Status:** TS 28.533 (version 20.1.0) and TS 28.537 (version 20.2.0) are normative Release 20 specifications. TR 28.884, TR 28.887 and TR 28.869 are studies. The page stays at concept level.

## Management services as building blocks

A management service ([MnS](glossary.html#g-mns)) offers a management capability to authorised consumers. TS 28.533 defines MnS component types, producer profiles and versioning, governance of exposed capabilities, the management function concept, analytics capability, discovery, multi-tenancy and access control with authentication and authorisation. It describes the producer and consumer model and interaction paradigms, interaction with external orchestration systems, deployment based on an external framework referred to as ZSM, interaction with the analytics function ([NWDAF](glossary.html#g-nwdaf)) and scenarios where several parties cooperate. An illustrative reference model and many deployment examples are in annexes.

![Producers and consumers of management services connected through a registry. This is an original telcodex.io diagram.](images/mns-producer-consumer.svg "Producers and consumers of management services")

## Management capabilities

TS 28.537 defines five capabilities:

- Heartbeat monitors communication between producer and consumer so that failure is noticed.
- Discovery through a registry lets a consumer find services.
- Management data handling covers producing and reporting, coordinating and storing, external data and discovery of data.
- File management covers transfer, retrieval, push and download.
- Notification support includes reliable transfer of notifications.

Stage 2 solutions build on generic provisioning (TS 28.532) and the generic network resource model ([NRM](glossary.html#g-nrm)), and stage 3 uses RESTful HTTP with OpenAPI plus YANG and NETCONF definitions. See [network resource models](network-resource-models.html).

![Building blocks: management service, registry, heartbeat, data handling, files and notifications. This is an original telcodex.io diagram.](images/sbma-building-blocks.svg "SBMA building blocks")

## Studies

- TR 28.884 studies enhancements for the fifth generation advanced system. It introduces message bus principles and thirteen use cases, including integration of SBMA with the core and radio architecture, management data streaming over a message bus, historical alarms, software management for physical network functions, inventory management, a merge operation, selection of management services in distributed deployments, clarification of the agent, multiple release support, equipment modelling and actions in the resource model.
- TR 28.887 (data management phase 3) studies management of management data: time information for external data, access control for performance metrics and clarification of attributes in data collection objects.
- TR 28.869 covers cloud aspects: cloud-native concepts, generic operation functions for virtualised functions (configuration, policy, traffic and upgrade management), lifecycle of deployments, data streaming, observability and placement of cloud-native functions.

![A message bus carrying streaming data, alarms and inventory between producers and consumers. This is an original telcodex.io diagram.](images/message-bus-concept.svg "A message bus for management data")

## Exposure of management services

TS 28.533 includes exposure scenarios, and TR 28.888 studies enhanced exposure using CAPIF. See [CAPIF and exposure](capif-and-exposure.html). Access control for management services is in [provisioning, slices and onboarding](provisioning-slices-onboarding.html).

## Why a service model for management

The service-based approach makes a management capability something that any authorised consumer can discover and use, with the same concepts everywhere: a producer, a consumer, a registry, a heartbeat and a notification mechanism. That also lets management functions be combined, for example an analytics service feeding a control loop service, without bespoke interfaces between each pair. Heartbeat and reliable notifications matter because automation depends on knowing that the other side is alive and that no event was lost.

## How this fits the larger picture

SBMA is the foundation for [intent](intent-management.html), [loops](closed-loops-sons-and-analytics.html), the [digital twin](network-digital-twin.html) and [performance reporting](performance-fault-and-trace.html). The overview is on the [management](management.html) hub.

## In short

- Management capabilities are services with producers, consumers, discovery and heartbeat.
- Message bus, data management and cloud studies extend the base.
- Everything else in management builds on this layer.

## Where to look in the specifications

- TS 28.533 - architecture framework.
- TS 28.537 - management capabilities.
- TR 28.884, TR 28.887 and TR 28.869 - SBMA, data management and cloud studies.
