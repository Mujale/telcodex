# 6G migration and interworking

Mobile systems rarely replace each other overnight. The 6G studies therefore spend real effort on how a 6G network would live alongside 5G, 4G and non-3GPP access, and which older services must carry over. This page collects those statements and separates what is required from what is explicitly dropped.

> **Status:** Study level. The statements come from the radio study (TR 38.914) and the service study (TR 22.870). They describe requirements and assumptions, not a finished migration design. The sources do not describe migration steps or timing.

## Radio-side starting points

The radio study asks for a standalone 6G RAN, meaning the 6G radio works without needing another radio technology as an anchor. To make the transition efficient it also asks for a way to share spectrum between 6G radio and NR on the same carriers, so that operators do not have to carve out separate bands at once, including carrier aggregation of such shared carriers. A coexistence requirement covers narrowband IoT, eMTC and LTE up to 20 MHz through semi-static configuration.

## Mobility between systems

For inter-system mobility the radio study states:

- Mobility between the 6G radio and NR is required.
- At least idle-mode mobility with E-UTRAN is required, and a device in connected mode must be able to move from 6G to 4G, mainly so that IMS voice calls survive.
- No interworking with 3G or 2G is required.
- Mobility management in the RAN and core should be efficient, with fast return to connected mode and seamless mobility in connected mode.

![Four boxes: standalone 6G radio, mobility with NR, mobility with LTE focused on voice and no 2G or 3G interworking.](images/migration-paths.svg "Interworking statements in the radio and service studies")

The service study adds core-side wording. Subject to operator policy, mobility procedures are expected between the 6G core and the 5G core and between the 6G core and the 4G core, with minimal impact on quality. Voice continuity to UTRAN circuit-switched service is stated as not supported, and the study asks that the complexity of such interworking be minimised. See [5G core vs 6G core](5g-core-vs-6g-core.html) and [EPC and 4G baseline](epc-4g-baseline.html) for the systems on the other side.

## Services that carry over

The studies assume that existing 5G services and requirements continue unless a requirement says otherwise. The legacy services listed include mission-critical communication, messaging and SMS, telephony over [IMS](glossary.html#g-ims), roaming, positioning and location, multicast and broadcast, emergency calling, [public warning](glossary.html#g-pws), priority services and lawful interception. Circuit-switched telephony and circuit-switched fallback do not need to be supported.

![Eight boxes for legacy services to be supported and three for those not required.](images/legacy-services-kept.svg "Legacy services kept and not required")

The kept services have their own pages: [IMS voice and messaging](ims-voice-messaging.html), [mission critical](mission-critical-services.html) and [positioning](positioning-and-location.html). The stage 1 texts they come from are summarised in the [service requirements baseline](service-requirements-baseline.html).

## Non-3GPP access

Access through WLAN or wireline networks is expected to remain possible, with mobility between 3GPP and non-3GPP access and a way for devices to choose the access when congestion is detected during initial access. In 5G this is already part of the architecture, as described on the [5G system architecture](5g-system-architecture.html) page.

## What remains open

The sources do not specify migration phases, spectrum refarming plans or how long legacy networks are kept. They also do not define which core interfaces would be used between a 6G and a 5G core. Anyone writing about migration should limit claims to the requirements above. The [glossary](glossary.html#g-ran) and [timeline](6g-timeline.html) can help with terms and dates.

## In short

- Standalone 6G radio, shared spectrum with NR, and mobility with NR and LTE are required in the radio study.
- No interworking with 2G or 3G; voice continuity to UTRAN circuit-switched is not supported.
- Many legacy services carry over; circuit-switched telephony and fallback do not.

## Where to look in the specifications

- TR 38.914 clause 5.2 - architecture and migration requirements.
- TR 22.870 clauses 5.1 to 5.4 - legacy support, interworking and non-3GPP access.
- TR 22.870 clause 14.1.1.1 - consolidated requirements on legacy services.
