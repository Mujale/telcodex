# NR base station radio requirements

The base station side of the NR radio has its own specification, TS 38.104, and companion test specifications. This page explains the vocabulary that trips most readers: the four base station types, the difference between conducted and radiated requirements, the BS classes, and where test tolerances fit in.

> **Status:** Normative baseline, Release 20 (TS 38.104 version 20.1.0, TS 38.141-1 and TS 38.141-2). The summary of TS 38.141-1 is thin and the summaries of the others condense large tables, so no limit values are quoted here.

## Four requirement sets

TS 38.104 sets the minimum RF characteristics of an NR base station. Requirements depend on how the equipment is built and where it can be measured:

- **Type 1-C:** frequency range 1, conducted requirements at individual antenna connectors.
- **Type 1-H:** frequency range 1, conducted requirements at the transceiver array boundary plus radiated requirements at a defined radiated interface.
- **Type 1-O:** frequency range 1, radiated requirements only.
- **Type 2-O:** frequency range 2, radiated requirements only.

![Four boxes for the four base station requirement sets. This is an original telcodex.io diagram titled Four base station requirement sets.](images/bs-types-concept.svg "Four base station requirement sets")

## Conducted versus radiated

A conducted requirement is measured at a connector, which removes antenna effects and keeps the test simple. A radiated requirement, also called over the air, is measured at a reference boundary and is needed when antennas are integrated with the radio. Over-the-air testing adds system uncertainty, so TS 38.141-2 defines test configurations, test tolerances and measurement set-ups. The minimum requirements ignore measurement uncertainty; test tolerances relax them into test requirements following a shared-risk principle.

![Two boxes comparing conducted and radiated requirements. This is an original telcodex.io diagram titled Conducted versus radiated.](images/conducted-vs-radiated.svg "Conducted versus radiated requirements")

## Classes and regions

TS 38.104 defines BS classes by coverage: wide area, medium range and local area, plus classes for high-altitude platform stations and air-to-ground. Regional requirements adapt limits to local regulation. The same text covers contiguous and non-contiguous spectrum, multi-band operation and co-location with other base stations.

![Five stacked rows for the base station classes. This is an original telcodex.io diagram titled Base station classes.](images/bs-classes-ladder.svg "Base station classes named in TS 38.104")

## Operating bands and channels

The specification lists operating bands for frequency range 1 and for two sub-ranges of frequency range 2, defines BS channel bandwidth and guard bands, covers channel bandwidth for carrier aggregation, and defines channel spacing and the raster. Chapters then set transmitter characteristics, receiver characteristics and performance requirements for the data and control channels, each for conducted and radiated cases.

## Subband full duplex

A recent addition is requirements for subband full duplex capable base stations, with dedicated test configurations in the radiated test specification. It is one of the duplex-related features gathered on the [feature families page](nr-radio-feature-families.html).

## How this connects to 6G

The radio study asks for conformance on all deployment bands and for tests to be feasible, and for more efficient energy use in the network, see [KPIs and targets](6g-kpis-and-targets.html). The same base station concepts carry into [IAB and repeaters](iab-and-repeaters.html), which reuse them by reference. For test principles on the device side, read [UE conformance testing](ue-conformance-testing.html). A [gNB](glossary.html#g-gnb) in the glossary and the [OTA](glossary.html#g-ota) and [ACLR](glossary.html#g-aclr) entries help with terminology.

## In short

- Four requirement sets: 1-C, 1-H, 1-O and 2-O.
- Conducted requirements are simple to test; radiated requirements need over-the-air methods and tolerances.
- Classes include wide area, medium range, local area, HAPS and air-to-ground.

## Where to look in the specifications

- TS 38.104 clauses 4.3 to 4.9 - requirement sets, classes and regional requirements.
- TS 38.104 clauses 6 to 11 - conducted and radiated characteristics and performance.
- TS 38.141-2 - radiated conformance testing; TS 38.141-1 - conducted conformance testing.
