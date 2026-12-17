# Charging for new services

New services raise new charging questions. How should a sensing request be charged when no data connection exists? Who pays when a call goes through a satellite? What happens to charging data when a roaming connection fails? This page summarises three Release 20 studies that address these questions.

> **Status:** Studies only. TR 28.893 (version 20.0.0), TR 28.894 (20.0.0) and TR 32.872 (20.0.0) are informative reports with conclusions and recommendations for normative work. None of them defines a charging rule that operators must apply.

## Charging for integrated sensing and communication

TR 28.893 studies charging for sensing ([ISAC](glossary.html#g-isac)). It builds on the stage 1 text TS 22.137 and the stage 2 work in TS 23.137. The architecture adds a sensing function and a base station acting as sensing entity, with interfaces between the exposure function, the sensing function and the base station. Two business roles appear: a provider of sensing services and a consumer of them. The stage 1 requirement says charging for wireless sensing could be based on sensing key performance indicators and duration. Topics are:

- charging for a sensing request and its result,
- charging for performance and quality targets,
- charging for sensing data,
- charging when a request is cancelled,
- converged charging for applications using sensing.

![Sensing request, result and cancellation leading to charging events in the charging function. This is an original telcodex.io diagram.](images/sensing-charging-concept.svg "Charging for sensing in outline")

The sensing system itself is covered in [ISAC](isac.html) and [ISAC architecture](isac-architecture.html); security and privacy aspects, including charging use cases, are in [ISAC security, privacy and charging](isac-security-privacy-charging.html).

## Charging for satellite access phase 4

TR 28.894 builds on TS 22.261 and the architecture study TR 23.700-19. It covers two topics. The first is charging for IMS voice over a geostationary satellite using narrowband IoT access connected to the 4G core, with three solutions: a trigger for dynamic access handover, charging by IP packets and charging using a record in the user plane. The second is communication from device to satellite to device for non-IMS services via non-geostationary satellites, where traffic does not pass through the ground segment, with three solutions based on satellite identity and satellite change triggers. See [satellite voice, security and charging](satellite-voice-security-charging.html) and [NTN](ntn-3gpp.html) (see also the [NTN](glossary.html#g-ntn) entry).

## Roaming charging reliability

TR 32.872 studies how roaming charging copes with failures, for local breakout and home-routed roaming. Three topics cover failures in the interaction between the visited and home charging functions and the session function. The report considers storage of charging requests with later delivery, handling abnormal messages including an indication that a session is unknown, and reuse of failure handling in the service-based architecture. It ends with conclusions and recommendations. The charging functions involved are described under [CHF](glossary.html#g-chf). Background on roaming charging is in [5G converged charging](5g-converged-charging.html).

![A visited and a home charging function with a failure path and a store and forward step. This is an original telcodex.io diagram.](images/roaming-charging-failure.svg "Roaming charging failure handling")

## AI and API charging

AI traffic charging appears as a requirement in the use case study (see [6G AI agents and services](6g-ai-agents-and-services.html)), and API charging is described in [IMS and API charging](ims-and-api-charging.html). The supplied set does not define a mechanism for AI traffic charging.

## In short

- Sensing charging covers request, quality, data and cancellation.
- Satellite charging studies voice over a geostationary satellite and device to device paths.
- Roaming reliability studies failure handling and later delivery of charging requests.

## Where to look in the specifications

- TR 28.893 - charging aspects of integrated sensing and communication.
- TR 28.894 - charging aspects of satellite access phase 4.
- TR 32.872 - roaming charging reliability enhancement.
