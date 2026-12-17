# Satellite service scenarios

The satellite phase 4 study asks what people and organisations want to do over satellite access, then turns those wishes into potential requirements. It is a service view rather than a radio view, so it is the easiest way to see why so many [NTN](glossary.html#g-ntn) specifications exist. This page groups the use cases and explains the ideas that repeat across them.

> **Status:** Study report (TR 22.887, Release 20, stage 1). The requirements are called potential and are consolidated in the report for later normative work. Values in brackets in the source are working assumptions. Geostationary and geosynchronous orbits are treated as the same unless stated.

## How to read the study

Each use case has a description, a service flow, existing features that already cover part of it, potential requirements and sometimes key performance indicators. The report then merges the requirements into a consolidated list and maps use cases to them. There are around two dozen use cases, in clauses 5.1 to 5.24.

![A map of satellite use cases grouped into voice and messaging, public safety, multi-orbit services and broadcast. This is an original telcodex.io diagram.](images/satellite-use-case-map.svg "Satellite use cases by theme")

## Voice and notification

The first use case is an [IMS](glossary.html#g-ims) voice call over [geostationary](glossary.html#g-geo) access. Three problems are named: the one-way delay, codec bit rates that are higher than the data rates the satellite link can offer, and a longer call setup. The potential requirements ask for IMS voice support, mechanisms to optimise call setup and overhead, and a voice codec suited to the link. The [KPIs](glossary.html#g-kpi), in brackets, are about one to three kilobits per second for each direction and a setup time of a few seconds up to thirty. The [satellite voice, security and charging](satellite-voice-security-charging.html) page shows how the architecture and codec studies respond.

The resilient notification service addresses calls and messages that a satellite device misses because it has little power margin and often needs a clear line to the sky. The idea is to tell the user about missed incoming calls or messages in a reliable way, so they can move to a better spot.

## Public safety and emergencies

Several use cases concern emergencies: a resilient satellite service for public safety, emergency communication, mission-critical services over a relayed satellite link, wide-area disaster control and a public warning service delivered through satellite access. They connect to [mission-critical services](mission-critical-services.html) and to the warning service named in the [service requirements baseline](service-requirements-baseline.html).

## Multi-orbit access

The core of the study is the use of several orbits together. Use cases include service continuity across orbit layers, moving between orbit networks for people in remote areas, distributing traffic across satellites of different orbits, a hosting environment on multi-orbit satellites, broadband over multi-orbit access, cross-hybrid service, using the geostationary layer for initial network entry, energy efficiency, sleep and power management, and connectivity served by more than one satellite operator.

![A device that can switch between a low-orbit link and a geostationary link depending on conditions. This is an original telcodex.io diagram.](images/multi-orbit-switch.svg "Switching between orbit layers")

## Mobile base station relay

A mobile base station relay ([MBSR](glossary.html#g-mbsr)) is a radio node that moves, for example on a vehicle or vessel, and gets its backhaul from satellites of several orbits. The report has separate use cases for relay over multi-orbit networks, for mission-critical use with a relay, for multi-orbit connectivity to the relay and for combining ground and multi-orbit access.

![A moving relay node whose backhaul can run over two satellite orbit layers or a ground link. This is an original telcodex.io diagram.](images/mbsr-concept.svg "A relay node with several backhaul options")

## Other themes

Vehicle assistance via multi-orbit access, aircraft communication in joint ground and satellite deployments, and broadcast services for devices that are not registered round out the list. The broadcast case relates to [multicast and broadcast services](multicast-broadcast-services.html).

## What to take away

Almost every use case asks the system to hide the access type from the user and to keep working when a satellite link is weak. That is why the integration themes in [TN-NTN integration](tn-ntn-integration.html) matter, and why the 6G radio study asks for a harmonised design.

## In short

- TR 22.887 is a service-level study with around two dozen use cases and a consolidated requirement list.
- Voice over geostationary access, resilient notification and multi-orbit service continuity are the main threads.
- All requirements are potential; commercial availability is not addressed.

## Where to look in the specifications

- TR 22.887: use cases (clause 5), consolidated requirements (clause 6) and conclusions (clause 7).
- TR 23.700-19: the architecture study that responds to the voice use case.
- TS 22.228 and TS 22.261: the IMS and 5G requirements it references.
