# Spectrum bands and coexistence

Spectrum is where claims about 6G are most often stretched. This page sticks to what the supplied 3GPP radio documents actually contain: the bandwidth targets and frequency proxies in the radio study, two Release 20 coexistence studies and a brief unlicensed-spectrum report. It also says clearly what is missing.

> **Status:** Study level and unconfirmed in places. The supplied documents contain no terahertz or sub-terahertz material, no upper mid-band range designation and no final 6G band allocation. A frequency around 15 GHz is included in the radio study only pending ITU-R and WRC confirmation.

## Bandwidth and frequency in the radio study

The radio study wants a single channel to reach 200 MHz or more wherever 6G is deployed above 2 GHz (7 GHz included), and for a maximum aggregated bandwidth of at least 400 MHz. On the ground it should operate anywhere between 410 MHz and 52.6 GHz, which covers today's NR bands, for both paired and unpaired spectrum. The design should work in a minimum allocation of 3 MHz with 15 kHz subcarrier spacing and must handle fragmented spectrum and devices with different bandwidth capabilities. For evaluation it simulates carriers near 0.7, 2, 4 and 7 GHz and, pending outcome, 15 GHz; see [deployment scenarios](6g-deployment-scenarios.html).

![A logarithmic ruler with the terrestrial range, NTN carriers and the 36 to 37 GHz and 37 to 40.5 GHz bands.](images/spectrum-ranges-ruler.svg "Frequency ranges mentioned in the supplied radio reports")

## Protecting passive satellite sensing

TR 38.733 covers protection of Earth exploration satellite services at 36 to 37 GHz and a higher power class for the n259 band. For transmitters operating in 37 to 40.5 GHz, unwanted emission limits of minus 13 dBm per MHz and plus 7 dBm per GHz apply in the 36 to 37 GHz band. These follow an ITU decision and a Japanese implementation. The study evaluates how much the UE must back off its power, up to about 12 dB in one n260 example with narrow allocations at the band edge, and sets the work for UE, base station, IAB and repeater requirements.

![Three steps from operation at 37 to 40.5 GHz to emission limits and protection of passive sensing.](images/coexistence-eess-concept.svg "Protecting passive Earth sensing at 36 to 37 GHz")

## High-power UE coexistence

TR 38.766 studies a UE that may transmit at as much as 32 dBm, aimed at fixed wireless access with four transmit antennas. The simulations use hexagonal layouts of 19 macro sites with three sectors, urban macro at 2.6, 4 and 7 GHz as first priority, and rural and suburban cases second. The result is a set of adjacent channel leakage values agreed for fixed wireless access; the figures themselves are not reproduced here. The bands involved map to n41, n77, n78, n79 and n104.

![Four steps of the high-power UE coexistence study. This is an original telcodex.io diagram titled High-power UE coexistence study.](images/hpue-coexistence-concept.svg "High-power UE coexistence study")

## Satellite bands and unlicensed spectrum

TR 38.863 studies coexistence between satellite access, high-altitude platforms and terrestrial networks at 2 GHz, 17 and 27 GHz, 11 and 14 GHz and in the sub-6 GHz range, and recommends RF requirements for satellite access nodes and UEs. See [NTN radio requirements](ntn-radio-requirements.html) and [satellite and NTN](ntn-3gpp.html). TR 38.765 covers NR and LTE in unlicensed spectrum, but its supplied summary is brief and generic, so no detailed findings are quoted.

## What this page cannot confirm

The sources do not support statements about frequencies above 100 GHz, about a named upper mid-band range, or about a final list of 6G bands. Treat any such statement from other sites as outside this set. The [features map](features.html) and [timeline](6g-timeline.html) explain related limits.

## Using the numbers

When you quote a frequency, say whether it is a proxy, a regulatory example or an existing NR band. The [gNB](glossary.html#g-gnb) and UE specifications on [UE radio requirements](nr-ue-rf.html) and [base station radio requirements](nr-base-station-rf.html) define the band lists. The glossary entry for [EESS](glossary.html#g-eess) and [HPUE](glossary.html#g-hpue) help with acronyms.

## In short

- Radio study: at least 200 MHz channels above 2 GHz, at least 400 MHz aggregated, terrestrial range 410 MHz to 52.6 GHz.
- Coexistence work covers passive satellite sensing at 36-37 GHz and a 32 dBm fixed wireless UE.
- No terahertz content and no final band list exist in the supplied set.

## Where to look in the specifications

- TR 38.914 clauses 1 and 5.3.1 - bandwidth and spectrum requirements.
- TR 38.733 - EESS protection and n259 power class 1.
- TR 38.766 - high-power UE coexistence.
- TR 38.863 - NTN RF and coexistence; TR 38.765 - unlicensed spectrum study.
