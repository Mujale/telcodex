# LTE radio baseline

LTE is a decade-old technology, yet its radio specifications are still being maintained in Release 20. The 6G radio study itself asks for interworking with the 4G radio, and the LTE specifications also gain features for satellite and IoT use. This page explains the two LTE texts in the supplied set and why they remain relevant.

> **Status:** Legacy baseline, normative. TS 36.101 is supplied in four part files and its heading carries no version, so the release of that summary cannot be confirmed. TS 36.307 describes release-independent features. Neither text describes 6G.

## The UE RF specification

TS 36.101 sets the minimum RF characteristics and performance requirements for LTE (E-UTRA) devices in standalone operation. Its supplied parts cover general requirements, transmitter and receiver characteristics, performance requirements and annexes. Typical content includes operating bands and channel arrangement, transmit power, receiver sensitivity and performance, and channel bandwidth requirements. It is the LTE counterpart of the NR specifications on the [UE radio requirements](nr-ue-rf.html) page, and the structure will feel familiar if you have read that page.

![Five boxes for the parts of the LTE UE RF text and the release-independent companion.](images/lte-ue-rf-parts.svg "LTE UE RF text and its companion")

## Release-independent bands in LTE

TS 36.307 captures requirements for devices supporting features introduced in a release-independent way. In this approach, a feature introduced in release N applies to earlier frozen releases starting from an earlier release M. It does not mean the feature applies to all releases. Requirements for the earlier releases are written as pointers to the specifications of the release that introduced the feature, so that frozen specifications stay untouched, and only the latest release of the companion text is updated when a new feature is added.

![Three steps of the release-independent mechanism. This is an original telcodex.io diagram titled Release-independent features.](images/release-independent-bands.svg "How release-independent features work")

The contents list includes additional LTE operating bands, additional carrier aggregation configurations, band and aggregation support for specific device categories, other features such as four and eight receive antennas and high speed scenarios, and narrowband IoT and eMTC over non-terrestrial networks. The NR counterpart, TS 38.307, is explained on the [UE page](nr-ue-rf.html).

## Why LTE still matters for 6G

Three reasons stand out in the supplied sources. First, the radio study requires idle-mode mobility with E-UTRAN as a minimum, plus moving connected devices from 6G to 4G so that voice calls continue; see [migration and interworking](6g-migration-and-interworking.html). Second, the radio study requires that 6G coexist with [narrowband IoT](glossary.html#g-nb-iot), eMTC and LTE carriers up to 20 MHz through semi-static configuration. Third, LTE is being extended for satellite use, with IoT over non-terrestrial networks listed in the release-independent text; see [satellite and NTN](ntn-3gpp.html).

## Where LTE sits in the architecture

LTE connects to the 4G core, explained on the [EPC and 4G baseline](epc-4g-baseline.html) page, and to the 5G core in some deployment options through interworking and dual connectivity. The [radio feature families](nr-radio-feature-families.html) page shows where dual connectivity appears in the NR specifications.

## Terms

Because LTE is the 4G radio, readers coming from the 5G side can map each section here to its NR counterpart on the linked pages. 
The glossary defines [EPS / EPC](glossary.html#g-eps-epc) and [RAN](glossary.html#g-ran). Terms such as E-UTRA and eMTC appear in the source text as given.

## In short

- TS 36.101 defines LTE UE RF requirements in four supplied parts.
- TS 36.307 provides the release-independent mechanism and lists extra bands and features, including IoT over satellite.
- 6G studies keep idle-mode and voice-focused connected mobility with LTE and coexistence with LTE carriers.

## Where to look in the specifications

- TS 36.101 clauses 4 to 8 - general RF requirements, bands, channel and performance.
- TS 36.307 clause 3 and Annexes B to F - release-independent mechanism and common requirements.
