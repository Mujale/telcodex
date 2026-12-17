# ISAC architecture

Once the requirements say what sensing must do, the architecture says which network functions do it. This page explains the stage 2 specification TS 23.137 and the study that led to it. It covers the new [sensing function](glossary.html#g-senf), the [gNB](glossary.html#g-gnb) that acts as [sensing entity](glossary.html#g-sene), the way requests are authorised and served, what gets reported, and a separate study on using sensing results in vertical applications.

> **Status:** TS 23.137 is a Release 20 stage 2 specification with several open points still marked for alignment with the radio working groups. TR 23.700-14 (the architecture study) and TR 23.700-15 (vertical applications, summarised thinly here) are informative. Read [ISAC service requirements](isac-service-requirements.html) first.

## Scope of the first release

The architecture supports only sensing by gNBs, only 3GPP access and only the detection and tracking of aerial objects such as drones. The sensing function and the gNBs involved are in the same operator network. The consumer of the service is an application function, either outside the operator network via the [NEF](glossary.html#g-nef) or inside the trusted domain.

## The cast of functions

![A diagram of the sensing function connected to the exposure function, an application function, the repository function and gNBs acting as sensing entities. This is an original telcodex.io diagram.](images/isac-architecture-concept.svg "Functions in the sensing architecture")

- **Sensing function (SenF).** A new core function that authorises requests, selects and configures sensing gNBs, collects and processes sensing data, creates results and exposes them. It may be split into a control part and a processing part, but no interface between them is standardised in this release.
- **gNB as sensing entity.** The radio node that performs the measurement. Several gNBs may take part in one operation.
- **NEF.** Exposure to untrusted application functions, selection of a sensing function and authorisation of the application.
- **[NRF](glossary.html#g-nrf).** Stores the new function type and its service area, so that functions can be found.
- **Application function.** Requests sensing and receives results.

Reference points named in the document connect the exposure function to the sensing function, the sensing function to the gNB, a trusted application function to the sensing function and an application function to the exposure function. The new service-based interface is offered by the sensing function and the exposure and repository functions are enhanced.

## Authorisation and selection

Each request is checked against authorisation information that is preconfigured or set by operations: which application, which sensing type, which area and which time period. A request that does not fit is rejected, optionally with a cause and suggested values, and a running request can be revoked when criteria stop being met. The application or the exposure function finds a sensing function through the repository, using the sensing type and area; re-selection of the sensing function is not supported in this release. The sensing function builds a list of candidate gNBs from operations data or its interface to the gNBs and may re-select gNBs as results arrive.

## The sensing session

![A sequence showing an application subscribing, the exposure function authorising, the sensing function selecting gNBs and results returned by notification. This is an original telcodex.io diagram.](images/sensing-session-flow.svg "Establishing a sensing session")

A request names the application, the sensing type (object detection or tracking), the area (possibly with an altitude range), a time window, the reporting mode and optional performance parameters. The reporting mode is one-time, periodic or event-triggered, with events such as an object entering or leaving an area, a number of aerial objects exceeding a threshold or an object's height crossing into or out of a band. Results contain an object identifier, optionally a location, detection time and movement. A result with no detected object is valid. The same service offers modification and un-subscription, and the sensing function may change gNBs or parameters when results do not meet the requested performance.

## What the study added

TR 23.700-14 listed six key issues: architecture, authorisation and revocation, discovery and selection, data collection and transport, result exposure and parameter configuration. It evaluated 39 solutions, ranging from a direct interface to the gNB to a framework involving the [AMF](glossary.html#g-amf) and ones that split management and processing. It also records conclusions that fed the specification.

## Using sensing results in verticals

![A diagram showing a sensing enabler between the core sensing results and application servers for drones, maps and vehicles. This is an original telcodex.io diagram.](images/sensing-for-verticals.svg "Sensing results for vertical applications")

TR 23.700-15 looks at how enablers such as those described on [SEAL and application enablement](seal-and-application-enablement.html) can use sensing results. It has four key issues: a common enabler architecture, drone services (tracking without a device, detect and avoid, no-drone zones), spatial maps and high-definition maps for vehicles. It lists 18 solutions. The drone side is explained on [UAS and drones](uas-and-drones.html) and vehicle aspects on [V2X services](v2x-services.html).

## What remains open

The document flags editor's notes on the gNB interface, the parameter list, the result attributes and the way performance parameters reach the gNB. Security and privacy are covered in [security, privacy and charging for sensing](isac-security-privacy-charging.html), and the exposure pattern is similar to the one in [CAPIF and exposure](capif-and-exposure.html).

## In short

- A new sensing function and gNBs acting as sensing entities form the core of the architecture.
- Requests are authorised against area, type and time, and results are reported once, periodically or on events.
- Studies cover 39 architecture solutions and 18 solutions for vertical use of sensing results.

## Where to look in the specifications

- TS 23.137: scope, entities, authorisation, discovery, exposure and procedures.
- TR 23.700-14: key issues and solutions for the architecture.
- TR 23.700-15: sensing results for vertical applications.
