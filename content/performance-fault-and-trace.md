# Performance, fault and trace

Operators need to know how a network is performing, be told when something is wrong and be able to record what a single subscriber's session experienced. 3GPP management specifications cover these needs as performance management, fault management and trace. This page explains each and how they connect.

> **Status:** Normative baseline, Release 20: TS 28.550 (20.0.0), TS 28.552 (20.4.0), TS 28.554 (20.3.0), TS 28.558 (20.0.0), TS 28.111 (20.0.0), TS 32.422 (20.3.0) and TS 32.423 (20.1.0). TS 28.552 is very large and the summaries sampled tables, so this page names families and does not list individual measurements or formulas.

## Performance assurance

TS 28.550 describes the performance management service. A consumer creates, stops and lists measurement jobs. Job control exists for a network function, a slice subnet, a slice, and a network or sub-network. Results come as files or as streams. Threshold monitoring tells the consumer when a value crosses a limit. There is also KPI job control and support for several tenants. Analytics ([MDA](glossary.html#g-mda)) is part of the picture (see [closed loops, SON and analytics](closed-loops-sons-and-analytics.html)).

![Measurement job created, data collected, reported by file or stream and thresholds checked. This is an original telcodex.io diagram.](images/pm-measurement-flow.svg "Performance measurement flow")

## Measurements and KPIs

TS 28.552 defines the 5G measurements by family: radio node measurements for different deployment scenarios, measurements for the access and mobility function, session function and user plane function, and for policy, subscriber data and other network functions, plus slice-related measurements. It defines naming for measurements, subcounters and filters. TS 28.554 builds end-to-end key performance indicators ([KPI](glossary.html#g-kpi)) for the network and for slices from these measurements and gives a common definition template and categories.

![A hierarchy: counters at the bottom, measurements above, key performance indicators on top. This is an original telcodex.io diagram.](images/kpi-hierarchy.svg "From counters to KPIs")

TS 28.558 adds per-device measurements to supplement counters aggregated by cell. These are described as needed for AI/ML in the radio network and for analytics in the core. The set includes packet delay and available bitrate in the user plane, packet delay and loss in the radio node, throughput, data volume and packet drop rate. Collection uses trace jobs and minimisation of drive tests. See [AI/ML management](ai-ml-management.html).

## Fault management

TS 28.111 defines the service-based fault management service. Its topics include alarm records and types, identification, lists, retrieval and filtering, acknowledgement, clearing, commenting, correlation, reliability of alarm lists, notifications, list states, alarm record lifecycle, threshold crossing information, history and export. Annex material covers solution sets and probable causes.

## Trace

Trace follows one subscriber or one piece of equipment. TS 32.422 describes control and configuration: management-based and signalling-based activation across the 3G, 4G and 5G systems, minimisation of drive tests ([MDT](glossary.html#g-mdt)), continuous drive tests, 5G core device-level measurements, service-level tracing for IMS and deactivation. It also covers radio link failure and related reporting. TS 32.423 defines the data: levels of detail (minimum, medium and maximum), trace record content for core functions (older and 5G), radio nodes and drive test records, the record format for streaming and administrative messages.

![How a trace is activated from management or signalling and recorded at network elements. This is an original telcodex.io diagram.](images/trace-activation-concept.svg "Trace activation in outline")

## How they relate

Measurements feed KPIs and loops, alarms trigger actions, and trace explains individual cases. The architecture that carries them is in [SBMA management architecture](sbma-management-architecture.html), and the models in [network resource models](network-resource-models.html). Radio-side measurement behaviours are in [RRM](nr-rrm.html).

## In short

- Performance management defines jobs, measurements and KPIs.
- Fault management defines alarms, their lifecycle and retrieval.
- Trace records a subscriber or equipment with defined detail levels.

## Where to look in the specifications

- TS 28.550, 28.552, 28.554, 28.558 - jobs, measurements, KPIs and device-level measurements.
- TS 28.111 - fault management.
- TS 32.422 and TS 32.423 - trace control and data definition.
