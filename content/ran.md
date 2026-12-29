# Radio access network

**Short answer:** The 6G radio access network is under study in 3GPP. The Release 20 radio study TR 38.914 sets out scenarios, targets and requirements for the 6G radio (called 6GR), while waveform, numerology and channel coding are still open study items. The normative radio baseline today is the Release 20 NR and LTE specifications, which this section explains alongside the study.

The radio access network is where 6G meets the air. This section combines two kinds of material: what the 6G radio study says the radio should achieve, and the Release 20 NR and LTE radio specifications that exist today and form the base. Seeing both makes it easy to tell what is a target and what is already specified.

> **Status:** Mixed. TR 38.914 is a study and lists targets and requirements for the 6G radio (6GR). The NR and LTE specifications in this section are normative Release 20 baseline. The radio study lists decisions on waveform, numerology and channel coding as items to settle, so these are not stated here.

![Where the radio access section sits in the learning path. This is an original telcodex.io diagram titled Where this section fits in the learning path.](images/path-ran.svg "You are in stage B: the system")

## What does the 6G radio study set out?

The radio study asks for a standalone radio with channel bandwidth of at least 200 MHz above 2 GHz and around 7 GHz, and a maximum aggregated bandwidth of at least 400 MHz. It wants the existing mid-band site grid reused at around 7 GHz with comparable coverage. It expects one common design that treats mobile broadband as the top priority, a harmonised terrestrial and non-terrestrial design, energy efficiency for both the network and the device, and support for AI for the network and the network for AI. The details are on [KPIs and targets](6g-kpis-and-targets.html) and [deployment scenarios](6g-deployment-scenarios.html).

## Which radio specifications are normative today?

The supplied set also holds a large body of NR and LTE radio specifications: UE and base station radio requirements, radio resource management, mobility, integrated access and backhaul, repeaters and conformance testing. Those are 5G and 5G-Advanced texts, but they are the working baseline that any 6G radio refers to when it talks about migration, coexistence or testing.

![Seven boxes showing where the radio topics live in the specifications. This is an original telcodex.io diagram titled Where the radio topics live.](images/ran-spec-map.svg "Where the radio topics live")

## Pages in this section

- [Spectrum bands and coexistence](spectrum-bands-and-coexistence.html) covers the frequency ranges and coexistence studies in the set.
- [UE radio requirements](nr-ue-rf.html) and [base station radio requirements](nr-base-station-rf.html) explain the RF side.
- [Radio resource management](nr-rrm.html) covers measurements, mobility timing and link handling.
- [LTM and mobility](ltm-and-mobility.html) looks at lower-layer triggered mobility and an AI/ML mobility study.
- [Radio feature families](nr-radio-feature-families.html) is a cross-reference map.
- [IAB and repeaters](iab-and-repeaters.html) covers relaying nodes.
- [LTE radio baseline](lte-radio-baseline.html) explains why the 4G radio specifications still matter.
- [UE conformance testing](ue-conformance-testing.html) explains how devices are tested against the requirements.

## Terms to know

A [gNB](glossary.html#g-gnb) is the base station, a [CU / DU](glossary.html#g-cu-du) split divides its functions, and [NTN](glossary.html#g-ntn) means satellite and high-altitude access. [6GR](glossary.html#g-6gr) is the radio study's name for the 6G radio. The satellite and sensing sides continue in [satellite and NTN](ntn-3gpp.html) and [sensing](isac.html).

## How to read the radio pages

Keep a clear line between two questions. "What does the radio need to achieve?" is answered by the radio study. "What do today's specifications require?" is answered by the NR and LTE texts. Many 6G requirements start from a baseline that works at an existing frequency, so the baseline pages are not detours. When a page says a topic is not in the supplied sources, it means exactly that.

## Where to go next

Begin with [spectrum bands and coexistence](spectrum-bands-and-coexistence.html), then move to [radio resource management](nr-rrm.html) once you know the RF vocabulary.

## In short

- The radio study sets targets for 6GR; NR and LTE texts form the baseline.
- Waveform, numerology and channel coding are open items in the study.
- Nine detail pages cover spectrum, RF, RRM, mobility, features, relays, LTE and testing.

## Frequently asked questions {#faq}

### Is the 6G air interface specified yet?

No. The Release 20 radio study TR 38.914 lists targets and requirements for the 6G radio (6GR) and leaves waveform, numerology and channel coding open. The normative radio baseline is the Release 20 NR and LTE specification set.

### What is 6GR?

6GR is the name TR 38.914 uses for the 6G radio, the new air interface that 3GPP is studying for 6G.

## Where to look in the specifications

- TR 38.914 - 6G radio scenarios and requirements.
- TS 38.101 and 38.104 series - UE and base station RF.
- TS 38.133 - radio resource management requirements.
