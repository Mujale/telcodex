# NR UE radio requirements

Every phone, modem or module has to meet minimum radio requirements before it can be allowed to connect. For 5G NR these live in a family of specifications that split by frequency range. This page explains how the family is organised and what the main requirement groups are, so that you know which document answers a given question.

> **Status:** Normative baseline, Release 20 (TS 38.101-1, 38.101-2 and 38.101-3 at version 20.1.0; TS 38.307; TS 38.106). The summaries condense large tables, and the summary of TS 38.106 is thin, so details there are limited. None of this is a 6G UE specification.

![Five boxes: FR1 standalone, FR2 standalone, interworking, release-independent bands and capabilities.](images/ue-rf-spec-parts.svg "UE RF specification parts")

## Which document for which case

TS 38.101-1 covers frequency range 1 in standalone operation, and in the supplied set it comes in five parts. TS 38.101-2 covers frequency range 2, the millimetre-wave range. TS 38.101-3 covers interworking operation with other radios, including dual connectivity of LTE and NR, NR with NR, carrier aggregation across the two ranges and vehicle communication. TS 38.307 holds extra requirements for bands introduced in a release-independent way. TS 38.106 describes how radio capabilities are declared, but its supplied summary is brief.

## Operating bands and channels

Each specification lists operating bands, including bands for carrier aggregation, dual connectivity, supplementary uplink, uplink MIMO, vehicle communication, air-to-ground and low-power wake-up. Channel bandwidth rules define the maximum transmission bandwidth and the guard bands, and channel arrangement defines the spacing and the raster that maps channel numbers to frequencies.

## Transmitter requirements

The transmitter chapters set the maximum output power for each power class and rules for reducing it. A maximum power reduction accounts for waveform shape and allocation, and an additional reduction applies in regions with extra emission rules signalled by the network. Further requirements cover minimum power, switching on and off, power control, and signal quality metrics such as frequency error, EVM, leakage of the carrier and emissions inside the allocated band. Spectrum emission requirements cover occupied bandwidth, emission mask, adjacent channel leakage and spurious emissions.

![Four steps showing how transmit power is bounded. This is an original telcodex.io diagram titled How UE transmit power is bounded.](images/ue-power-concept.svg "How UE transmit power is bounded")

## Receiver requirements

Receiver chapters (see [OTA](glossary.html#g-ota) for over-the-air measurement) set the weakest signal the receiver must decode, how it copes with neighbouring channels and strong blockers, and its spurious emissions. In the millimetre-wave specification, sensitivity is expressed over the air, with a spherical coverage measure and a metric for receiving from multiple directions at once. It also covers beam correspondence, which relates the receive and transmit beams.

![Four steps of receiver characteristic checks. This is an original telcodex.io diagram titled Receiver characteristics.](images/receiver-tests-concept.svg "Receiver characteristics")

## Release-independent bands

Some bands are added in a release-independent way. A feature is introduced in a given release and made applicable to earlier releases starting from an earlier one. TS 38.307 lists those bands and features and says which requirements apply, including satellite access, reduced capability bands and shared spectrum configurations.

## Where the 6G studies connect

The radio study asks for a smallest device bandwidth and for devices with different capabilities, and for conformance feasibility. These tie to the [conformance testing page](ue-conformance-testing.html). The [spectrum page](spectrum-bands-and-coexistence.html) discusses band-level studies, and [feature families](nr-radio-feature-families.html) cross-references the features named here. [RedCap](glossary.html#g-redcap) and [MaxCL](glossary.html#g-maxcl) are defined in the glossary, and the [RRM page](nr-rrm.html) covers what comes after RF.

## In short

- The 38.101 series splits by frequency range and interworking; 38.307 covers release-independent bands.
- Requirement groups: bands and channels, transmit power and quality, emissions, receiver.
- The capability specification summary is thin, so detail there is limited.

## Where to look in the specifications

- TS 38.101-1 clause 5 and 6 - bands, channels and transmitter requirements for FR1.
- TS 38.101-2 clauses 5 to 7 - FR2 bands, transmitter and receiver.
- TS 38.101-3 - dual connectivity and interworking.
- TS 38.307 clause 4 - the release-independent mechanism.
