# NTN radio requirements

Before a satellite device or a satellite access node can be sold, its radio behaviour has to meet minimum requirements. This page maps the supplied Release 20 specifications that set those requirements for NR and LTE satellite access, plus the studies that fed them. It is a reference-style guide: it tells you which document answers which question rather than listing every number.

> **Status:** Normative Release 20 specifications (TS 38.101-5, TS 38.108, TS 36.102, TS 36.108) and technical reports (TR 36.764, TR 38.863). TS 38.108 is very large; the supplied summary is a structured outline, so this page describes its structure and not its values.

## The family at a glance

![A map of five satellite radio specifications split into NR and LTE and into device and satellite access node. This is an original telcodex.io diagram.](images/ntn-spec-family.svg "Which specification covers which radio")

There are four normative documents arranged in a grid. For NR, TS 38.101-5 covers the user device and TS 38.108 covers the satellite access node ([SAN](glossary.html#g-san)). For LTE, TS 36.102 covers the device and TS 36.108 covers the SAN. The reports TR 38.863 and TR 36.764 are the studies behind them. Conformance testing of the NR device is in TS 38.521-5, which TS 38.101-5 points to; see [UE conformance testing](ue-conformance-testing.html) for the general test picture.

## NR devices: TS 38.101-5

TS 38.101-5 sets minimum RF and performance requirements for NR devices with satellite access. Two ranges are defined: FR1-[NTN](glossary.html#g-ntn), which spans 410 MHz up to 14500 MHz, and FR2-NTN, which spans 10700 MHz up to 30000 MHz. Satellite bands count downward from n256, so you meet names such as n256, n255 and n254 for the lower bands and n512 for a high one. The summary lists, for each band, the uplink and downlink ranges, and the specification then covers channel bandwidth, channel raster, transmit and receive characteristics and demodulation performance.

An important split is between conducted and radiated requirements. Lower bands where the device has an antenna connector are checked with conducted measurements. The FR2-NTN bands, plus the FR1-NTN bands that lie above 10 GHz, are checked over the air, and those radiated requirements also cover very small aperture terminal ([VSAT](glossary.html#g-vsat)) types, transmit on-off masks, antenna pointing and power flux density. Radiated limits follow the polarisation the manufacturer declares: right-hand circular, left-hand circular or linear. A mobile VSAT working with non-[geostationary](glossary.html#g-geo) satellites is not considered in this release, and variants for [reduced-capability](glossary.html#g-redcap) devices are marked in the clause names.

## Satellite access nodes: TS 38.108 and TS 36.108

A SAN is the radio node on the satellite side. Both documents define SAN types by where their requirements are measured. Type 1-H has conducted requirements at connectors plus over-the-air requirements; type 1-O has only over-the-air requirements; the NR document also has a type 2-O. They also define two SAN classes by constellation: a geostationary class and a low-orbit class, with the LTE document naming two altitudes (600 km and 1200 km) for the latter.

![A diagram of satellite access node types showing conducted points on one side and radiated points on the other. This is an original telcodex.io diagram.](images/san-types-concept.svg "SAN types by where requirements apply")

The remaining structure resembles a base station specification: operating bands and channel arrangement, transmitter characteristics (output power, power dynamics, on-off power, signal quality, unwanted emissions), receiver characteristics (sensitivity, dynamic range, blocking) and performance requirements, each in conducted and radiated form. Compare with [NR base station RF](nr-base-station-rf.html) to see how the satellite version adapts it.

## LTE satellite access: TS 36.102 and TS 36.764

TS 36.102 covers only a few LTE device categories: Cat-M1, the two narrowband categories NB1 and NB2, and a receive-only broadcast category. Satellite bands are numbered downward from 256 in LTE as well, with a time-division band 249 reserved for narrowband IoT and a broadcast band 246 for a satellite broadcast mode. Channel bandwidths are small: 1.4 MHz for Cat-M1 and a 200 kHz carrier for the narrowband categories. Doppler pre-compensation appears in the transmit signal quality part, and the annexes model time-varying Doppler and delay for non-geostationary cases.

![A diagram of satellite bands for NR and LTE shown as separate groups with their numbering direction. This is an original telcodex.io diagram.](images/ntn-bands-concept.svg "Satellite band families")

TR 36.764 studies the bands used by LTE IoT satellite access. It evaluates bands B252, B253, B254 and B255, covering the allowed transmit power classes, receiver sensitivity values and additional emission rules, and it records a discussion about flexible channel raster that was stopped inside that work item.

## Coexistence: TR 38.863

TR 38.863 asks how satellite access, [high-altitude platforms](glossary.html#g-haps) and ground networks can share neighbouring bands. It simulates interference with a throughput-loss criterion, and it covers 2 GHz, 11 and 14 GHz, 17 and 27 GHz and high-power devices in FR1. The results feed the adjacent-channel limits that appear in the normative documents. The wider picture of band sharing is in [spectrum, bands and coexistence](spectrum-bands-and-coexistence.html).

## In short

- Four normative specifications form a grid of NR and LTE by device and satellite access node.
- Radiated requirements apply above 10 GHz and to VSAT types; conducted ones apply to lower bands with connectors.
- Two reports explain the band choices and the coexistence analysis behind the limits.

## Where to look in the specifications

- TS 38.101-5: NR satellite device RF and performance.
- TS 38.108: NR satellite access node radio transmission and reception.
- TS 36.102 and TS 36.108: LTE device and satellite access node requirements.
- TR 36.764: LTE IoT satellite operating bands.
- TR 38.863: coexistence and RF aspects of NR satellite access.
