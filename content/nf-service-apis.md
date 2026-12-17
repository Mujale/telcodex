# NF service APIs

Behind the main 5G procedures sits a long list of small stage 3 specifications. Each one defines a service that a single network function offers to the others, with its operations, data model and error handling. This page is a guided catalogue: it groups them by purpose so you can see what each is for and which specification to open.

> **Status:** Normative baseline. All specifications named here are Release 20 stage 3 texts (versions 20.0.0 or 20.1.0 in the supplied set). Several summaries are short, so the page stays at purpose level and does not describe individual data fields.

## The common service model

Every service in this catalogue follows the same pattern from the service-based architecture. A consumer function sends an HTTP request, carried over HTTP/2 with JSON bodies, to a resource that the producer function exposes. The producer answers with a status and, where relevant, a body. Some services also use subscribe and notify, where the consumer registers interest and the producer later calls back. Each specification ends with a machine-readable API description in OpenAPI form and uses OAuth 2.0 style authorisation between functions.

Service names follow a pattern: a prefix naming the producer function, an underscore, then the service, for example Nudsf_Timer or Nchf_SpendingLimitControl. Reading the prefix tells you who offers it. The general mechanics (HTTP usage, discovery through the [NRF](glossary.html#g-nrf)) are in [5G system architecture](5g-system-architecture.html).

![A consumer function sends a request to a producer function and gets a response, with an optional notification path back. This is an original telcodex.io diagram.](images/sba-request-response.svg "The request, response and notify pattern")

## Identity and equipment

- The [5G-EIR](glossary.html#g-5g-eir) offers an optional equipment identity check over its N5g-eir interface (TS 29.511). The AMF asks whether a device identifier is, for example, on a prohibited list.
- The [UCMF](glossary.html#g-ucmf) keeps a dictionary of radio capability identifiers (TS 29.673). Consumers can resolve an unknown identifier, ask for a network-assigned identifier, and subscribe to dictionary events.
- The [AAnF](glossary.html#g-aanf) stores key material for authentication and key management for applications and hands out application keys (TS 29.535).
- The GBA bootstrapping server function offers bootstrap information and push information (TS 29.309).

## Roaming and numbers

- The steering of roaming application function (TS 29.550) lets the home network update the preferred network list held by a roaming device, with the option of a secured packet.
- A secured packet application function (TS 29.544) offers the secured packet service used for such delivery.
- Mobile number portability (TS 29.578) exposes one operation: fetch the portability status for a subscriber so that SMS routing can find the right network.

## Data and storage

- Non-IP data delivery and SMS through the [NEF](glossary.html#g-nef) have southbound services (TS 29.541), and the SMF offers a delivery service for mobile terminated non-IP data (TS 29.542). See [NIDD](glossary.html#g-nidd).
- Packet flow description management (TS 29.551) lets an external party provision packet flow descriptions that the session side uses to recognise application traffic.
- The [UDSF](glossary.html#g-udsf) stores unstructured data and runs timers for any function (TS 29.598). Data is organised as realm, storage and record.

## Charging, policy and energy

- Spending limit control (TS 29.594) lets the policy function ask the charging function for the status of a policy counter and be notified when it changes. See [5G converged charging](5g-converged-charging.html).
- The energy information function (TS 29.566) accepts subscriptions to energy consumption events and reports them. See [energy saving architecture](energy-saving-architecture.html).
- Cause code mapping (TS 29.524) describes how an HTTP response from a core interface becomes a 5G mobility management cause code.

![Services grouped by purpose into identity, roaming, data and policy columns. This is an original telcodex.io diagram.](images/nf-services-by-purpose.svg "Catalogue entries grouped by purpose")

## How to use the catalogue

Start from the purpose, open the named specification, and read its feature index first: the scope clause tells you which stage 2 specification defines the behaviour and which function consumes the service. The same service often appears in a procedure in [5G procedures](5g-procedures.html). For related roles in the 4G core see [EPC and 4G baseline](epc-4g-baseline.html).

![A catalogue map showing services as tiles around the service-based architecture. This is an original telcodex.io diagram.](images/nf-service-catalogue.svg "A catalogue of stage 3 services")

## In short

- Each stage 3 specification defines one function's services in a common HTTP and JSON style.
- The catalogue spans identity, roaming, data storage, exposure, charging and energy.
- Stage 2 specifications define the behaviour; stage 3 defines the exact interface.

## Where to look in the specifications

- TS 29.511, 29.673, 29.535, 29.309 - equipment identity, radio capability dictionary, application key anchor and bootstrapping.
- TS 29.550, 29.544, 29.578 - roaming steering, secured packets and number portability.
- TS 29.541, 29.542, 29.551, 29.598 - non-IP and SMS delivery, packet flow descriptions, unstructured data storage.
- TS 29.594, 29.566, 29.524 - spending limits, energy information and cause code mapping.
