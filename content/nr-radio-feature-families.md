# NR radio feature families

Many NR features show up in several specifications at once: a carrier aggregation band combination in the UE RF text, its delays in the RRM text, its testing in a conformance text. This page is a cross-reference. It names the main feature families and says where each appears, so you can jump to the right page.

> **Status:** Reference page. It reflects what the supplied summaries mention for each specification family. A dash in the matrix means not confirmed in those summaries, not that the feature is absent from the real specifications. All features are Release 20 baseline unless stated.

![A hub with eight spokes naming the radio feature families. This is an original telcodex.io diagram titled Radio feature families.](images/feature-family-map.svg "Radio feature families")

## The families

- **Carrier aggregation.** Using several carriers together, within a band or across bands. It appears in UE RF band lists, in RRM requirements for the number of serving carriers, and in base station requirements for channel bandwidth. See [UE radio requirements](nr-ue-rf.html).
- **Dual connectivity.** A device connected to two nodes (see [EN-DC](glossary.html#g-en-dc)): LTE with NR (EN-DC), NR with LTE control (NE-DC) and NR with NR (NR-DC). The interworking UE specification, TS 38.101-3, is the main home, and RRM has dedicated delay requirements. The base station conducted test specification excludes dual connectivity.
- **Supplementary uplink and uplink MIMO.** Extra uplink carriers and multi-antenna transmission, covered in UE band sets and in base station band lists.
- **Vehicle sidelink.** Direct device communication for vehicles, with bands, RRM and test coverage; see [V2X services](v2x-services.html).
- **Reduced capability devices.** Simpler devices with lower bandwidth and fewer antennas, including an enhanced version, treated in band lists and in RRM variants. The glossary has [RedCap](glossary.html#g-redcap).
- **Low-power wake-up.** A low-power wake-up signal and receiver, appearing in band lists and in RRM.
- **Non-terrestrial and air-to-ground.** Satellite access and aircraft coverage, with bands, RRM variants and base station classes. See [satellite and NTN](ntn-3gpp.html).
- **Subband full duplex.** A duplex enhancement with base station requirements and dedicated test configurations, and RRM applicability.
- **Repeaters and relays.** Covered on [IAB and repeaters](iab-and-repeaters.html).

![A matrix of ten radio feature families against UE RF, RRM and base station specifications.](images/feature-families-matrix.svg "Where each family appears in the specification families")

## How to use the matrix

Read the matrix by column to see which families a given specification touches, and by row to see which specifications a family appears in. If a cell is a tick, the supplied summary lists the topic in that specification. Then open the corresponding page: [UE radio requirements](nr-ue-rf.html), [radio resource management](nr-rrm.html) or [base station requirements](nr-base-station-rf.html).

## Release independence

Several families, including carrier aggregation band combinations and non-terrestrial bands, are added through release-independent features. That means they apply to releases earlier than the one in which they are introduced. The mechanism is explained on the [UE page](nr-ue-rf.html) and, for LTE, on the [LTE page](lte-radio-baseline.html).

## Why this matters for 6G

The radio study asks for a design that scales to several device types and for harmonised terrestrial and non-terrestrial operation, and keeps vehicle sidelink and mission-critical broadcast services as existing 5G capabilities. The families here are the 5G capabilities that a 6G radio would be compared with. The [features map](features.html) places them among the other feature areas, and the glossary defines [NTN](glossary.html#g-ntn).

## In short

- Ten families appear across the UE, RRM and base station texts.
- A tick means the supplied summary mentions it; a dash means not confirmed.
- Release-independent bands let some families apply to earlier releases.

## Where to look in the specifications

- TS 38.101-1, 38.101-2, 38.101-3 - UE band sets by family.
- TS 38.133 clause 3.6 - applicability and variants.
- TS 38.104 and 38.141-2 - base station bands, classes and SBFD requirements.
