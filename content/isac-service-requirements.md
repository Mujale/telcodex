# ISAC service requirements

The stage 1 document for sensing, TS 22.137, says what a sensing service has to do before anyone designs the system. This page walks through its structure: the concepts and terms, the general capabilities, how sensing is configured and exposed, the security and privacy requirements, charging, the [KPIs](glossary.html#g-kpi) and service categories, and the 6G additions. Read it after [ISAC explained](isac-explained.html) and before [ISAC architecture](isac-architecture.html).

> **Status:** Normative stage 1 requirements. The supplied document is stamped Release 21 and says that 5G sensing requirements apply to 6G with the 6G radio signals in place of NR. The supplied KPI table is summarised from its headers and sample rows, so the full table is not reproduced here. Radio-study KPIs from TR 38.914 are study targets only.

## Terms to know first

The document defines a handful of terms that the rest of the site reuses. Sensing data from 3GPP radio signals is distinct from non-3GPP sensing data from cameras, LiDAR or sonar. A [sensing result](glossary.html#g-sensing-result) is processed data requested by a consumer. Sensing assistance information comes from a trusted third party, such as a map or the position of a device, and contains no radio sensing data. Contextual information is delivered with results to give them meaning. A sensing group is a set of transmitters and receivers with known positions whose data can be collected together, and a target sensing service area is the region to be sensed. Terms such as [ISAC](glossary.html#g-isac) and [SenF](glossary.html#g-senf) are in the glossary.

## Operation modes and general capabilities

Sensing is described as device-free localisation based on estimated signal strength, delay, Doppler and angle information. It can use a transmitter and receiver that are one node, two nodes or several (see [ISAC explained](isac-explained.html)). The general capabilities add the ability to coordinate sensing and communication so they share radio resources sensibly, and allow sensing in unlicensed spectrum for devices without network coverage, including vehicle devices outside radio coverage, subject to local regulation.

## Configuration and authorisation

The network must be able to configure, authorise or revoke the authorisation of sensing transmitters and receivers, possibly on the basis of location, time, duration, accuracy or area. It must be able to select among several transmitters and receivers. Licensed spectrum may be used for sensing only in coverage and under operator control, with exceptions noted for public safety and vehicle networks that have dedicated spectrum.

![A map of the stage 1 requirement areas around the sensing service, each as a labelled tile. This is an original telcodex.io diagram.](images/service-categories-map.svg "Requirement areas of the sensing service")

## Exposure

The exposure requirements describe how results reach outsiders. A trusted third party can request sensing with a refresh rate, period, KPIs and location, and receive results with contextual information. The network can report results when a condition is met, for example when an object nears or enters a restricted area. Optional capabilities include exposing combined results from 3GPP and other sensors with consent, telling a third party where and when sensing is available and at what quality, and accepting assistance information. The pattern is shown below.

![A flow in which a third party requests sensing, the network authorises, senses and returns results with context. This is an original telcodex.io diagram.](images/sensing-exposure-flow.svg "The exposure pattern")

## Security, privacy and charging

Sensing data and results must be protected with encryption and integrity protection. Identifiable information that could be derived from sensing must be protected against eavesdropping, results may be exposed only to authorised parties, and linking a result to a subscriber identity is optional and requires the user's consent and compliance with regulation. Charging must be possible, with sensing KPIs and the length of the service as example bases. The studies in [security, privacy and charging for sensing](isac-security-privacy-charging.html) follow these requirements.

## KPIs and service categories

The KPIs are the accuracy of the position estimate (horizontal and vertical), the accuracy of the velocity estimate, a confidence level, sensing resolution, missed detection and false alarm probability (for binary results only), maximum service latency and refresh rate. The requirement is to meet a table of seven service categories in three groups.

![A bar-style view of the three groups of sensing categories with the number of categories in each. This is an original telcodex.io diagram.](images/sensing-kpis-concept.svg "Three groups of service categories")

- Object detection and tracking occupies categories 1 to 4. The confidence level is 95 percent, rising to 99 percent for public safety in category 4. Horizontal accuracy tightens from 10 m in the first category to 0.5 m in the fourth, while the latency allowance runs between 100 ms and 5000 ms.
- Environment monitoring is category 5 and covers events such as rainfall and flooding. It lists 10 m horizontally, 0.2 m vertically and a relaxed latency of 60000 ms.
- Motion monitoring occupies categories 6 and 7, for human motion and hand gestures. Category 7 lists 0.2 m accuracy with latency between 5 ms and 50 ms, and the source remarks that it needs more radio resources than the others.

The 6G radio study has its own sensing-related requirement table with detection and false alarm probability, localisation and velocity accuracy at a 90 percent confidence level for passive targets. Those are study targets for evaluation, not service requirements.

## What the 6G additions say

For 6G, every 5G sensing requirement applies by analogy, and four items are added, subject to operator policy and regulation: support for a given sensing target density, energy-efficient sensing, sensing over shared radio networks among operators and prediction of target characteristics such as the shape and size of a detected vehicle. See [6G KPIs and targets](6g-kpis-and-targets.html) for the wider KPI picture.

## In short

- TS 22.137 defines the sensing service concept, the capabilities, the exposure and the KPIs.
- Seven service categories group detection and tracking, environment monitoring and motion monitoring.
- The Release 21 text carries the requirements over to 6G and adds four items.

## Where to look in the specifications

- TS 22.137 clauses 3 and 4: terms and operation modes; clause 5: capabilities; clause 6: KPIs and categories; clause 7: 6G requirements.
- TR 38.914 clause 5.1.17: the radio-study sensing requirement table.
