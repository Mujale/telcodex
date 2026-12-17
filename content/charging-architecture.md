# Charging architecture

Charging is how a network records what a subscriber used so that it can be billed or limited. 3GPP defines a common charging architecture and a data record framework that every service domain reuses. This page explains the three charging modes, the functions involved and how charging works in the service-based core.

> **Status:** Normative baseline, Release 20: TS 32.240 (version 20.1.0), TS 32.298 (20.1.0) and TS 32.290 (20.0.0). TS 32.290 is a short summary in the supplied set, and the large parameter catalogues of TS 32.298 were sampled, so this page describes structure rather than parameters. The supplied sources contain no 6G-specific charging design; 6G charging ideas appear only as requirements in TR 22.870.

## Three charging modes

TS 32.240 is the umbrella charging specification. It sets common principles and a logical architecture used by all service domains.

- Offline charging collects usage records after the event. Functions: a charging trigger function in the network element, a charging data function, a charging gateway function and an offline charging system.
- Online charging checks and reserves credit in real time before service is given. Functions include an online charging function, an account balance management function and a rating function.
- Converged charging combines both in one charging system, where the charging function ([CHF](glossary.html#g-chf)) works with account balance management, rating and a gateway function.

See also [offline and online charging](glossary.html#g-offline-charging) and [converged charging](glossary.html#g-converged-charging) in the glossary.

![Three charging modes: offline, online and converged, with their main functions. This is an original telcodex.io diagram.](images/charging-modes.svg "The three charging modes")

## Charging in the service-based core

In the 5G core, a network function with a [charging trigger function](glossary.html#g-ctf) acts as a consumer of the CHF service. TS 32.290 maps the common architecture to the 5G system: it defines the charging sessions between the CHF and its consumers and the services over the Nchf interface, following the same style as the core specifications. The protocol detail is in TS 32.291; see [5G converged charging](5g-converged-charging.html). The roles are close to those in the [NF service APIs](nf-service-apis.html) catalogue, where a spending-limit service is also offered by the CHF.

![The CHF in the service-based architecture with consumers sending charging requests. This is an original telcodex.io diagram.](images/chf-in-sba.svg "The CHF in the service-based core")

## Data records

TS 32.298 defines the parameters, abstract syntax and encoding of [charging data records (CDRs)](glossary.html#g-cdr) for all domains. Parameter groups include generic parameters, circuit and packet domains, control plane data transfer, exposure function API records, IMS records, service-level records for services such as messaging, location, multimedia telephony and proximity services, and common parameters for converged charging. The transfer of records to a billing system is covered elsewhere and is not part of this specification.

## Other topics in the umbrella specification

TS 32.240 also covers charging levels and correlation of charging data, completeness of IMS charging information, configuration, credit pooling, inter-operator settlement and service-specific charging. Annexes address a single subscriber identity architecture for roaming in one region, fixed broadband convergence, a distributed charging trigger function, distributed CHF deployment models and business-to-business charging.

## Where the other charging pages fit

- [5G converged charging](5g-converged-charging.html) covers data connectivity and mobility domains.
- [IMS and API charging](ims-and-api-charging.html) covers multimedia sessions and northbound interfaces.
- [Charging for new services](charging-for-new-services.html) covers three studies, including sensing and satellite access.

![A strip showing the learning path stage that contains the charging section. This is an original telcodex.io diagram.](images/path-charging.svg "Where charging sits in the learning path")

## In short

- Charging comes in offline, online and converged modes with defined functions.
- The CHF is the service-based charging function and the CDR is the common record.
- Domain pages follow from this umbrella.

## Where to look in the specifications

- TS 32.240 - charging architecture and principles.
- TS 32.298 - charging data record parameters.
- TS 32.290 - service-based charging architecture and procedures.
