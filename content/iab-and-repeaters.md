# IAB and repeaters

Not every cell can have a fibre connection, and not every area has good coverage. Two NR techniques fill the gap: integrated access and backhaul, where a node uses the same radio technology to relay traffic, and repeaters, which extend coverage by retransmitting. This page explains the node model and the requirement and test specifications for both.

> **Status:** Normative baseline, Release 20 (TS 38.174, TS 38.176-2 and TS 38.115-2 at versions 20.0.0 or later). The summary of TS 38.115-2 is thin, and the summaries condense large tables, so no values are quoted.

## The IAB node model

An IAB node plays two roles at once. Toward its parent node, it behaves like a device through a part called the IAB-MT, the mobile termination. Toward its own children and device users, it behaves like a base station through a part called the IAB-DU, the distributed unit. TS 38.174 sets the minimum RF characteristics, radio resource management requirements, test cases and performance requirements for this arrangement. Most IAB-DU requirements are given by reference to the base station specification, and most IAB-MT requirements by reference to the UE and RRM specifications.

![Three boxes: parent node, an IAB node with two roles, and its served UEs. This is an original telcodex.io diagram titled IAB node model.](images/iab-node-model.svg "IAB node model")

## Requirement sets and classes

IAB follows the same requirement-set thinking as base stations: conducted, radiated or both, with FR1 and FR2 variants and several classes. A mobile IAB-MT variant has its own beam management delays, measurement procedures and accuracy. The details of [base station sets](nr-base-station-rf.html) apply by analogy. The related RRM tests for the IAB-MT are in an annex of TS 38.174, and the structure follows [radio resource management](nr-rrm.html).

## Conformance of IAB

Conformance is shown through test specifications: conducted tests in one, radiated in the other. TS 38.176-2 defines radiated tests for IAB type 1-H, 1-O and 2-O, with test configurations, manufacturer declarations, transmit power and emission tests and receiver tests. Performance tests cover the uplink channels for the IAB-DU and the downlink channels and CSI for the IAB-MT.

## Repeaters

A repeater receives, amplifies and retransmits. TS 38.115-2 defines radiated conformance for an RF repeater of type 2-O and for a network controlled repeater, or NCR, of type 1-H and 2-O. An NCR differs by receiving control information from the network, through a part called the NCR-MT. Requirements cover transmitter characteristics, receiver characteristics and the NCR-MT performance, with test signals, tolerances and measurement set-ups in annexes.

![Three boxes for RF repeater 2-O, NCR 1-H and NCR 2-O. This is an original telcodex.io diagram titled Repeater types in the test specification.](images/repeater-types.svg "Repeater types in the radiated test specification")

## Mobile relays and the 5G core

In the 5G architecture the IAB node and a mobile base station relay are covered in dedicated clauses, and a network controlled repeater has its own clause; see [5G system architecture](5g-system-architecture.html). On the management side, TS 28.314 describes plug and connect, the concept of a new network element obtaining basic connectivity and reaching its management system after power-up. Its use cases include connecting an IAB node and a wireless access backhaul node to the management system.

## Why it matters for 6G

The radio study lists coverage, cost reduction and resilience beyond NR as goals, and asks for terrestrial and non-terrestrial integration. Relaying and repeaters are existing 5G tools in that space; they are not named as 6G features in the supplied sources. See [KPIs and targets](6g-kpis-and-targets.html) for the coverage targets and the [glossary](glossary.html#g-iab) for [IAB](glossary.html#g-iab) and [NCR](glossary.html#g-ncr).

## In short

- An IAB node has an IAB-MT facing its parent and an IAB-DU serving its children and users.
- Repeaters and network controlled repeaters have radiated conformance requirements.
- Most requirements reference the base station and UE specifications.

## Where to look in the specifications

- TS 38.174 clauses 4 to 12 - IAB requirements and RRM.
- TS 38.176-2 - radiated conformance testing of IAB.
- TS 38.115-2 - radiated conformance testing of repeaters.
