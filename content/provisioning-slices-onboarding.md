# Provisioning, slices and onboarding

Provisioning is how a management system (offering a [management service](glossary.html#g-mns)) creates, changes and removes things in the network. This page covers three related topics: the lifecycle of slices, the plug and connect process that brings a new network element into service, and the role-based access control that protects management services.

> **Status:** Normative baseline, Release 20: TS 28.531 (version 20.1.0), TS 28.532 (20.2.0), TS 28.314 (20.1.0), TS 28.315 (20.0.0) and TS 28.319 (20.0.0). Summaries note that large tables were sampled, so this page describes concepts and flows only. TS 28.316, referenced for data formats, is not summarised in the supplied set.

## Generic provisioning

TS 28.532 defines the generic provisioning service: create, read, update and delete operations on managed objects, with notifications for changes and actions on objects. It also defines performance assurance items such as threshold crossing notification and file content naming, a heartbeat notification, and three data reporting styles: streaming, file and message bus. A stage 3 RESTful solution set is included, with integration to an external event format. Every other provisioning specification builds on it. See [SBMA management architecture](sbma-management-architecture.html).

## Slice lifecycle

TS 28.531 covers provisioning of network slice instances (NSI) and slice subnet instances (NSSI), written together as [NSI and NSSI](glossary.html#g-nsi-nssi). The lifecycle contains allocation, modification, deallocation, activation and deactivation, feasibility checks and reservation, retrieval of information and capability, configuration and priority management. It also covers provisioning of network functions, sub-network provisioning through an external virtualisation management system, coordination of the transport network and location-based configuration of integrated access and wireless access nodes.

![States of a slice instance from allocated through activated, modified and deactivated to deallocated. This is an original telcodex.io diagram.](images/nsi-lifecycle.svg "The slice instance lifecycle")

The user side of slicing is explained in [network slicing](network-slicing.html), and the models used here are in [network resource models](network-resource-models.html).

## Plug and connect

Plug and connect describes how a network element that has just been switched on obtains basic connectivity details and reaches its management system. Three specifications form the family. TS 28.314 sets concepts, scenarios and requirements: connection through a non-secure operator network or external network, security aspects such as root certificate acquisition and a security gateway, and use cases for automated connection to a software and configuration server and for connecting integrated access and backhaul and wireless access backhaul nodes. TS 28.315 gives procedure flows: obtaining IP configuration, certificate enrolment, establishing the secure connection and fetching software and configuration, with no manual set-up. TS 28.316 covers data formats (its summary was not read for this page). See [IAB and repeaters](iab-and-repeaters.html) for the node type.

![A new element obtaining an address, a certificate, a secure connection and then its software. This is an original telcodex.io diagram.](images/plug-and-connect-flow.svg "Plug and connect in outline")

## Access control for management services

TS 28.319 defines role-based access control ([RBAC](glossary.html#g-rbac)) for management services. Motivation: growing numbers of people, machines and resources need access on a need-to-know basis. It defines the entities and the authentication and authorisation flow, plus information models for identity, role and access rule, and notification access control. It has a RESTful and a NETCONF and YANG solution set. TR 28.888 extends this for external consumers; see [CAPIF and exposure](capif-and-exposure.html).

![Identities mapped to roles, and roles mapped to access rules for management services. This is an original telcodex.io diagram.](images/rbac-concept.svg "Role-based access control")

## In short

- Generic provisioning offers create, read, update, delete and notifications.
- Slices have a full instance lifecycle.
- Plug and connect brings new elements into service securely; RBAC protects management services.

## Where to look in the specifications

- TS 28.531 and TS 28.532 - slice and generic provisioning.
- TS 28.314 and TS 28.315 - plug and connect concepts and procedure flows.
- TS 28.319 - access control for management services.
