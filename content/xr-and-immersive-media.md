# XR and immersive media

Extended reality, [XR](glossary.html#g-xr), covers virtual, augmented and mixed reality. XR traffic is demanding: several flows of video, audio and haptic data must arrive in step and with low delay. This page covers three things in the supplied set: the Release 20 application enabler study for XR, the study of new video coding tools and the immersive communication use cases and requirement in the 6G studies.

> **Status:** TR 23.700-51 and TR 26.966 are informative studies. The immersive communication material in TR 22.870 is a set of use cases and potential requirements, and TR 38.914 reuses a composite requirement for evaluation. The summary of TR 23.700-51 says that information element tables were not populated, so details at that level are not covered.

## The XR traffic problem

Different media types have different shapes. TR 23.700-51 gives examples: at 60 frames per second a frame arrives roughly every 16.7 ms, intra-coded frames are two to three times larger than predicted frames, and high-fidelity audio produces packets about every 21 ms. This periodicity can help the radio network configure power saving, and it also means the application and network should know the traffic characteristics.

![A picture of three XR traffic types, video, audio and haptics, with different packet sizes and intervals sharing one connection. This is an original telcodex.io diagram.](images/xr-traffic-concept.svg "XR flows with different shapes")

## The enabler study

TR 23.700-51 is the phase 3 study of the application enabler for XR. It builds on earlier phases, where the application layer defined XR services and the system added power saving, multiplexed flows and monitoring. This phase concentrates on tethered devices, analytics and provisioning of traffic characteristics, multiplexed flows from end to end, application layer transmission enhancement and information exposure. Its key issues are:

- transmission enhancement in the application layer, including carrying the traffic of several clients on one connection and telling the application server whether policies are enforced;
- analytics and provisioning of XR traffic characteristics;
- using network exposure information such as congestion, data rate and round trip delay to adapt traffic;
- quality guarantees for complex tethered device scenarios and differentiation for devices that are not 3GPP devices;
- traffic identification and differentiated quality for multiplexed media flows.

It offers ten solutions, among them policy enforcement notification, transmission enhancement based on traffic characteristics, quality setting based on available bit rate, tethered device quality through the personal IoT enabler, quality requirements provided by the data delivery enabler per traffic type, flow alignment notification, traffic identification for multiplexed flows, differentiation for tethered devices, data burst support and expedited transfer. The enablers involved are described on [SEAL and application enablement](seal-and-application-enablement.html) and [small data and personal IoT](small-data-and-personal-iot.html).

## Video coding tools

TR 26.966 evaluates new coding tools for [HEVC](glossary.html#g-hevc) video. It collects scenarios and checks which coding tools fit.

![A map of seven video scenarios grouped as stereoscopic 3D, still image quality, delivery efficiency and extra layers such as alpha, depth and segmentation. This is an original telcodex.io diagram.](images/video-scenarios-map.svg "Scenarios in the video coding study")

The scenarios are streaming and low-delay use of stereoscopic 3D content, high quality photography, optimising multi-bit-rate delivery, pose correction, video with a changeable background (alpha), refocusable video (depth) and video with semantic segmentation maps. Candidate solutions include simulcast, frame packing, multiview HEVC, different chroma formats, scalable coding and various ways to carry alpha and depth. The study sets a conformance-oriented method that uses reference software and validation tools and ends with conclusions and proposed next steps.

## Immersive communication in the 6G studies

The use case study for 6G lists 19 immersive communication use cases and asks for dynamic adaptation of XR quality from stream to burst granularity, content placement relative to the real environment and consistent quality for interactive holographic media. It includes [sensing result](glossary.html#g-sensing-result)s combined with audio, video and haptics. The radio study evaluates immersive communication with a composite requirement. See [6G usage scenarios](6g-usage-scenarios.html) and [6G KPIs and targets](6g-kpis-and-targets.html).

![A diagram of a composite immersive requirement made up of rate, delay and reliability parts evaluated together. This is an original telcodex.io diagram.](images/immersive-kpi-concept.svg "A composite requirement for immersive communication")

## In short

- XR flows have different packet sizes and periods and must stay aligned.
- The XR enabler study has five key issues and ten solutions.
- The video study covers seven scenarios; the 6G studies add immersive communication requirements.

## Where to look in the specifications

- TR 23.700-51: XR application enabler phase 3.
- TR 26.966: evaluation of new HEVC coding tools.
- TR 22.870 and TR 38.914: immersive communication requirements.
