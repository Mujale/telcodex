# GNSS-resilient NTN operation

A satellite-connected device normally needs to know where it is. It uses its own position and the satellite's position to pre-compensate the delay and frequency shift of its uplink. That position comes from a global navigation satellite system ([GNSS](glossary.html#g-gnss)), which can be jammed, spoofed or simply unavailable indoors. This page explains the Release 20 study on what to do when the position is missing, and why the study matters for the 6G requirement of GNSS-free operation.

> **Status:** Study report (TR 38.742, Release 20). It lists candidate solutions and an impact assessment; it does not define normative behaviour. The 6G radio study (TR 38.914) places operation without navigation positioning, in both idle and connected states, among its resilience requirements.

## Why position matters

In earlier [NTN](glossary.html#g-ntn) releases the device must hold a valid GNSS position before it transmits on the uplink, including random access. With that position it can predict the round-trip delay to the satellite and the Doppler shift, then send early or late so the signal arrives in the right time window. Without a position the device cannot do this, and the satellite cannot tell uplink signals apart because they arrive at wrong times and frequencies.

![A picture showing a device, a satellite and a navigation satellite, with the navigation link crossed out to show loss of position. This is an original telcodex.io diagram.](images/gnss-loss-concept.svg "What breaks when satellite positioning is lost")

The study gives several reasons for the gap: jamming and spoofing, poor satellite geometry, blockage, ionospheric disturbance and insufficient link margin. A side benefit is named too: if the device can rely less on frequent position fixes, it can save power.

## Scope of the study

The study focuses on the case where GNSS is temporarily unavailable. Two scenarios are used. In the first, the device cannot use GNSS to compensate its uplink timing and frequency. In the second, it has an older position but no update for some period. The work covers [geostationary](glossary.html#g-geo) and non-geostationary satellites, carrier frequencies on both sides of 10 GHz, transparent and [regenerative payload](glossary.html#g-regenerative-payload)s, handheld and [VSAT](glossary.html#g-vsat) devices, and device speeds up to the range of an aircraft. It limits physical layer change, adds no new physical channels or signals and wants backward compatibility with existing NTN devices.

## Initial access: does random access still work?

For initial access, the study asks whether a random access preamble tolerates the difference in delay and Doppler across a cell. It computes the differential delay and differential frequency offset and compares them with the tolerance of each preamble format. The finding in outline: without any position, no preamble format copes with both the delay spread and the Doppler spread at every elevation angle, in the low-orbit and geostationary S-band cases that were checked. With an older position and a small location uncertainty, a subset of formats works, and the subset shrinks as the uncertainty grows to tens of kilometres.

## Candidate solutions

The solutions are grouped by approach and are not mutually exclusive.

![A diagram of three families of initial access solutions: preamble changes, uncertainty reduction with pre-compensation and implementation-based approaches. This is an original telcodex.io diagram.](images/initial-access-solution-families.svg "Three solution families for initial access")

- Group 1 changes the random access procedure, for example by sending several preamble transmissions in one attempt (solutions numbered 1A to 1G).
- Group 2 reduces the uncertainty, for example through network assistance or a stored location, so that the device can pre-compensate (solutions 2A to 2F).
- Group 3 relies on implementation choices of the device (solution 3).

Each solution is judged by what it does, where it applies, how it performs, how much specification change it needs, how much extra signalling it adds and how complex it is. The study also assesses backward compatibility and the effect on RRM, RF and demodulation.

## Connected mode

Once connected, the device and network exchange timing and frequency adjustments. The study measures how many adjustment commands per second a solution needs and how often tolerances are exceeded. Solution families include open-loop pre-compensation, [timing advance](glossary.html#g-timing-advance) control, explicit frequency assistance, overhead optimisation and updating a reference location. The numbers depend strongly on how much pre-compensation the device does. The study assumes ideal estimation and does not model clock drift or beamforming errors.

## Where this sits in the bigger picture

For the overall NTN story see [NTN in 3GPP](ntn-3gpp.html) and [TN-NTN integration](tn-ntn-integration.html). The random access and timing concepts are explained on [NR radio feature families](nr-radio-feature-families.html), and the requirement area in the 6G study is in [6G architecture requirements](6g-architecture-requirements.html) and [restoration and resilience](restoration-and-resilience.html).

## In short

- Earlier NTN needs a valid GNSS position before uplink; the study asks what to do without it.
- Random access alone cannot cope with a missing position across a whole cell; added knowledge of location helps.
- The study lists solution families and impacts; no solution is normative yet.

## Where to look in the specifications

- TR 38.742: scope, impact evaluation, solutions 1A-1G, 2A-2F and 3, connected-mode solutions and conclusions.
- TS 38.300 and TS 38.133: where the GNSS requirement and the timing requirements live today (referenced by the study).
- TR 38.914: GNSS-free NTN operation as a 6G requirement.
