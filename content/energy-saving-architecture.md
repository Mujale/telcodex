# Energy saving architecture

Several 3GPP documents give energy its own architecture, management methods and application-level reporting. This page separates them into the normative specifications and the study reports, and shows how they connect: a service layer for energy saving, a way to collect application energy data, energy-aware policy in the core, management KPIs and saving states, and a study of media energy.

> **Status:** Mixed. TS 23.366, TS 23.367 and TS 28.310 are normative Release 20 texts at version 20.0.0 or 20.1.0, although the supplied summary of TS 23.366 notes it is a technical report cover. TR 23.700-67, TR 28.885 and TR 26.942 are studies; their solutions are candidates, not endorsed.

## A service for energy saving enablement

TS 23.366 defines an enabler in the service enabler architecture layer that serves vertical applications. A server and a client handle collection, processing and monitoring of energy data, with event-triggered or periodic reporting, authentication and authorisation of the application consumer. It reuses what the core's energy information function ([EIF](glossary.html#g-eif)) already collects and on management-system measurements and offers them as a value-added service.

![Three boxes: vertical application, energy server and client, and energy sources.](images/energy-ese-architecture.svg "Energy saving enablement service")

## Application energy information

TS 23.367 covers collecting and reporting the energy that applications consume when their traffic flows through the 5G system. A function in the data network validates what the application provider wants to be collected, asks the EIF for network energy figures at different levels of detail, subscribes to application server energy information, then collates both. Services allow provisioning, session handling and event exposure, and exposure goes through the network exposure function, the API framework or the service enabler layer.

![Four steps of application energy information collection. This is an original telcodex.io diagram titled Application energy information.](images/energy-data-flow.svg "Application energy information, concept only")

A companion study, TR 23.700-44, looks at what the application enablement layer needs for energy saving. It lists key issues and candidate solutions, such as energy-aware selection of edge application servers, renewable-energy-based quality updates, energy-aware selection of devices that take part in federated learning, analytics on the energy use of AI/ML, energy-aware slice adaptation and energy-aware location services. It is informative and feeds later normative work.

## Energy-aware policy in the core

TR 23.700-67 studies how the core can use energy information: exposing it with finer granularity, such as energy per bit or top contributors, calculating consumption and renewable energy shares, driving policy decisions for access, session and background data transfer from energy notifications, adjusting quality profiles, generating routing policies that consider energy, selecting network functions with energy attributes and adjusting user plane paths. The baseline it builds on is the energy efficiency and saving feature in [the 5G architecture](5g-system-architecture.html).

## Management view

TS 28.310 defines an [energy efficiency](glossary.html#g-energy-efficiency) KPI framework for the run phase, collection of data volume and of power, energy and environmental measurements, and energy-saving states. Concrete savings tools include switching off capacity booster cells, switching off edge user plane functions in off-peak hours, grouping carriers with a deactivation order, compensation by neighbouring cells and intent-driven radio energy saving. It also covers rationing information and centralised or distributed saving solutions.

![Six boxes naming energy saving tools from the management specification. This is an original telcodex.io diagram titled Energy saving tools.](images/energy-saving-states.svg "Energy saving tools")

TR 28.885 studies further needs: service adjustment under energy rationing, slice-level energy estimates reported to the core, renewable energy reporting, measurement per energy supply and energy per operator in network sharing. It recommends items for the normative phase.

## Media energy

TR 26.942 studies how energy consumed by media services can be exposed and evaluated, including key issues, many candidate solutions such as exposure through data collection, application server reports, energy-driven content steering and degradation based on cumulative energy, and recommended normative work. Solutions are candidates only.

## How to read the set

Keep the status labels straight: a service architecture and a management specification are normative, while the three studies list options. For the requirements these answer to, read [energy and sustainability](energy-and-sustainability.html). Pages on [management](management.html), [PM, FM and trace](performance-fault-and-trace.html) and [edge computing](edge-computing.html) pick up related topics. The glossary defines [ESE](glossary.html#g-ese).

## In short

- A service enabler, an application energy reporting architecture and management KPIs make up the normative side.
- Three studies explore core policy, management enhancements and media energy.
- Study solutions are candidates, not decisions.

## Where to look in the specifications

- TS 23.366 - energy saving enablement architecture; TS 23.367 - application energy information.
- TS 28.310 - energy efficiency KPIs and saving use cases.
- TR 23.700-44, TR 23.700-67, TR 28.885, TR 26.942 - studies on application enablement, core, management and media energy.
