# Closed loops, SON and analytics

Three management ideas work together to make a network adjust itself: closed control loops that act on measurements, self-organising network functions that tune the radio network, and management data analytics that supply insight. This page explains each and how they relate.

> **Status:** Normative baseline (TS 28.567 version 20.1.0, TS 28.313 version 20.1.0, TS 28.104 version 20.1.0) and studies (TR 28.886 on analytics phase 4, TR 28.896 on NR MIMO management). The summaries note that large tables were sampled, so measurement and parameter detail is not covered.

## Closed control loops

TS 28.567 defines a closed control loop (CCL) as a management function that monitors and controls managed entities without outside intervention other than initial configuration. Its functional steps are monitoring and data collection, analysis, decision and execution, which may be combined in one function. The specification adds five topics:

- dynamic control and composition of loops,
- performance monitoring of loops and feedback from consumers,
- usage scenarios,
- conflict management and coordination between loops,
- escalation of decisions.

It also gives an information model, procedures, loop performance metrics and a stage 3 solution set. See the [closed control loop glossary entry](glossary.html#g-ccl).

![Four steps in a loop: monitor, analyse, decide and execute, with a feedback arrow. This is an original telcodex.io diagram.](images/ccl-steps.svg "The steps of a closed control loop")

## Self-organising networks

[SON](glossary.html#g-son) functions in TS 28.313 automate radio network tasks. The specification supports centralised, distributed and hybrid deployment models. Functions include self-establishment of a new radio node, distributed random access optimisation, mobility robustness optimisation ([MRO](glossary.html#g-mro)), automatic neighbour relation management ([ANR](glossary.html#g-anr)), physical cell identity configuration, load balancing, capacity and coverage optimisation, and slice-related radio resource optimisation. It also covers mobility robustness for conditional handover and dual active protocol stack handover, and management of lower-layer triggered mobility ([LTM and mobility](ltm-and-mobility.html)).

![Examples of automated radio tasks arranged around a SON function. This is an original telcodex.io diagram.](images/son-use-cases.svg "SON use cases")

## Management data analytics

TS 28.104 defines management data analytics ([MDA](glossary.html#g-mda)): a capability that processes and analyses management data and can recommend actions. The analytics types include coverage analysis, service level specification analysis, assistance for fault management, energy saving, mobility management and critical maintenance, resource analytics, prediction and statistics, correlation, traffic steering analytics and interference analytics. A consumer asks for analytics through a management service and gets output. MDA is also placed inside the management loop so that the output feeds decisions. The core network has a similar capability: see [NWDAF and analytics](nwdaf-network-analytics.html).

![Analytics output feeding the decision step of a management loop. This is an original telcodex.io diagram.](images/mda-in-loop.svg "Analytics inside a management loop")

## Studies

- TR 28.886 (analytics phase 4) clarifies how analytics fit closed-loop management, adds supported domain information, and covers mobility performance for non-standalone deployments, failure resolution, radio resource optimisation by synchronisation signal block usage, electrical tilt and power analytics, interference cell grouping and consumer indication of preference.
- TR 28.896 (NR MIMO management) studies beam-related management: modification of synchronisation signal block beams for three-dimensional coverage or user distribution, power management, the number and activation of beams, enabling of non-cell-defining beams and reference signal configuration, with conclusions and recommendations.

## Putting it together

A loop needs data (from analytics and measurements, see [performance, fault and trace](performance-fault-and-trace.html)), a goal (often an intent, see [intent-driven management](intent-management.html)) and an actuator (often a provisioning operation). [Autonomous networks](autonomous-networks.html) shows these blocks together.

## In short

- A loop has four steps and can be composed, monitored and escalated.
- SON and MDA are specific sets of automated functions and analytics.
- Two studies extend analytics and radio beam management.

## Where to look in the specifications

- TS 28.567 - closed control loops.
- TS 28.313 - self-organising networks.
- TS 28.104 - management data analytics.
- TR 28.886 and TR 28.896 - analytics phase 4 and NR MIMO management studies.
