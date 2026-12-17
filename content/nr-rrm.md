# NR radio resource management

Radio resource management, or RRM, covers the things a device and network must do within a set time: pick a cell, measure neighbours, switch carriers, recover a lost link. TS 38.133 collects those requirements and is the largest radio specification in the supplied set. This page explains how it is organised by connection state, and what each part is about.

> **Status:** Normative baseline, Release 20 (TS 38.133 version 20.1.0). The supplied extracts hold the table of contents and body chapters across many part files; this page covers structure and purpose and does not list delay values or test tables.

## Organised by state

![Three boxes: idle, inactive and connected state requirements. This is an original telcodex.io diagram titled RRM by connection state.](images/rrm-state-map.svg "RRM requirements by connection state")

**Idle state (clause 4).** Requirements for cell selection and reselection, and for measurements the device does while idle. These govern how soon the device must notice a better cell and how it behaves with different bandwidth, band and satellite options.

**Inactive state (clause 5).** The device stays known to the network but is not actively connected. The chapter covers mobility in that state and small data transmission without a full return to connected state.

**Connected state (clause 6).** Handover, re-establishment of the connection, random access and mobility triggered by lower layers, including the mobility tools described on the [LTM and mobility](ltm-and-mobility.html) page.

## Timing, signalling and measurement

Three further groups cut across states. Timing requirements (clause 7) cover transmit timing, timer accuracy, timing advance and synchronisation. Signalling characteristics (clause 8) cover radio link monitoring, interruption times, activation of secondary cells, link recovery after beam failure, and switching of bandwidth parts and transmission configuration. Measurement procedures (clause 9) cover measurement gaps, intra-frequency, inter-frequency and inter-system measurements, L1 measurements and positioning measurements.

![Four steps of a measurement gap. This is an original telcodex.io diagram titled Measurement gaps.](images/measurement-gap-concept.svg "Measurement gaps")

A measurement gap is a short period in which the device pauses data exchange to measure another frequency or technology. Because it costs throughput, its length and pattern are specified, and the specification lists applicability conditions for multi-gap operation, gaps per frequency range and gaps for devices with multiple subscriptions.

## Variants

Many chapters carry variants for particular device or deployment types. These include reduced-capability devices, satellite access, air-to-ground, low-power wake-up receivers, subband full duplex, vehicle sidelink, dual connectivity of NR with NR, and multiple-subscription devices.

![Eight boxes naming the variants that have their own RRM text. This is an original telcodex.io diagram titled Variants with their own RRM text.](images/rrm-variants-map.svg "Variants with their own RRM text")

## Annexes and tests

The annexes hold test cases and parameters that conformance testing refers to. They are huge and mostly tables, so this site does not reproduce them. The [conformance page](ue-conformance-testing.html) explains where applicability for RRM tests is defined.

## Why it matters for 6G

The radio study asks for efficient mobility with fast return to connected mode, seamless connected-state mobility, zero mobility interruption between transmission points of one base station and automatic optimisation of neighbour relations and mobility. These targets are measured against an RRM baseline like this one; see [KPIs and targets](6g-kpis-and-targets.html). The glossary has entries for [RRM](glossary.html#g-rrm), [RLM](glossary.html#g-rlm) and [BWP](glossary.html#g-bwp). The [UE RF page](nr-ue-rf.html) covers the other half of device requirements.

## In short

- TS 38.133 is organised by idle, inactive and connected state, plus timing, signalling and measurements.
- Measurement gaps and many device variants have specific requirements.
- This page covers structure, not delay values.

## Where to look in the specifications

- TS 38.133 clauses 4 to 6 - mobility by state.
- TS 38.133 clause 8 - radio link monitoring, interruption and recovery.
- TS 38.133 clause 9 - measurement procedures.
- TS 38.133 clause 3.6 - applicability rules and variants.
