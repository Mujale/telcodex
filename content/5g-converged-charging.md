# 5G converged charging

In the 5G system, usage charging is converged: one charging function ([CHF](glossary.html#g-chf)) handles both real-time credit control and records for later billing, which is called [converged charging](glossary.html#g-converged-charging). This page explains how charging is organised for data connectivity and for connection and mobility, and what the Nchf service provides.

> **Status:** Normative baseline, Release 20: TS 32.255 (version 20.3.0), TS 32.256 (20.1.0) and TS 32.291 (20.1.0). The summaries note that large message and parameter tables were sampled, so this page stays at the level of features and structure.

## Two charging domains

TS 32.255 covers data connectivity, where the session function includes a charging trigger ([CTF](glossary.html#g-ctf)) and the charging function (CHF) acts as the data function and gateway. TS 32.256 covers connection and mobility, where the access and mobility function takes the trigger role. Both build on the framework in [charging architecture](charging-architecture.html).

## Data connectivity domain

TS 32.255 describes the converged architecture and reference points, the charging requirements and the information collected, handling of charging identifiers, and links with policy: how PCC rules relate to charging and how [rating groups](glossary.html#g-rating-group) apply to multi-access sessions. The main features include:

- session and service continuity modes of a session,
- reporting of the presence area of the device,
- choice of the charging function and of the charging method,
- roaming charging for home routed and local breakout cases, including inter-CHF interaction and satellite roaming,
- secondary radio usage reporting and emergency sessions,
- deployments with an intermediate session function,
- special services such as ultra-reliable low latency, local area, cellular IoT, application-based and IMS data channel charging,
- non-public networks, satellite backhaul, time-sensitive communication and network sharing.

The charging methods are flow-based charging with triggers and chargeable events, and quality-of-service-flow-based charging including its roaming form. Policy aspects are in [policy control and URSP](policy-control-and-ursp.html).

![Triggers in the session function lead to charging requests, rating groups and records. This is an original telcodex.io diagram.](images/charging-triggers.svg "Charging triggers in a data session")

## Connection and mobility domain

TS 32.256 covers charging at the access and mobility function: registration management, connection management on the radio-side interface, location reporting and roaming registration. It defines trigger conditions and an AMF charging profile, lets the CHF activate or deactivate triggers independently, and covers special cases including reduced capability devices, non-public networks, satellite access and unmanned aerial systems. It includes network slice charging in a consumer and business CHF arrangement.

![Slice charging with a consumer CHF requesting charging from a business CHF. This is an original telcodex.io diagram.](images/slice-charging-concept.svg "Slice charging concept")

## The charging service

TS 32.291 defines the Nchf interface protocol. Two services exist: a converged charging service, where the consumer sends requests and receives responses with quota and usage units and with notifications for re-authorisation and abort, and an offline-only charging service. The data model has a common request and response structure plus domain-specific charging information, triggers and quota-management enumerations, error handling, feature negotiation and security through OAuth 2.0. It binds the information to record fields and has a machine-readable API description. Spending limit control, offered by the same function, is in [NF service APIs](nf-service-apis.html).

## How it relates to other pages

Charging for IMS and northbound APIs is on [IMS and API charging](ims-and-api-charging.html), and studies for new services are on [charging for new services](charging-for-new-services.html). Slicing is in [network slicing](network-slicing.html).

## In short

- Charging is converged: one function handles online and offline charging.
- Data connectivity and connection and mobility are separate domains with different triggers.
- The Nchf service has two services and a defined data model.

## Where to look in the specifications

- TS 32.255 - data connectivity domain charging.
- TS 32.256 - connection and mobility domain charging.
- TS 32.291 - charging service stage 3.
- TS 29.594 - spending limit control (see the catalogue page).
