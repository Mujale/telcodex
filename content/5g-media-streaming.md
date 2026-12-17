# 5G media streaming

Streaming video and audio is the biggest data use on most mobile networks, so 3GPP defines an architecture that lets content providers and operators cooperate to deliver it well. This page explains that architecture (TS 26.501), the large Release 20 study that proposes extensions (TR 26.804) and a separate study on multicast adaptive streaming (TR 26.802).

> **Status:** TS 26.501 is a Release 20 normative specification. TR 26.804 is a study that states in its foreword that it is not to be implemented, and TR 26.802 is an informative study. The summary of TR 26.804 is long and its title was not captured in the file header, so it is described at the level of its key topics.

## What the architecture offers

The 5G media streaming architecture ([5GMS](glossary.html#g-5gms)) supports downlink and uplink streaming, offered by operators or third parties. It consists of network functions and device functions with application programming interfaces, and it is built as a set of extensions to the 5G system architecture so that content providers and operators can integrate to different degrees. Here streaming means continuous media that mostly travels one way and is played as it arrives, live or recorded; wherever MPEG-[DASH](glossary.html#g-dash) is mentioned, HLS is meant as well unless stated otherwise.

![A diagram of a content provider, the application function and server of the streaming system, the 5G network and a client on the device. This is an original telcodex.io diagram.](images/5gms-architecture-concept.svg "Main parts of the streaming architecture")

The specification's feature overview lists these capabilities:

- **Provisioning and hosting.** A provider sets up a provisioning session and configures content hosting; for uplink it configures content publishing.
- **Session establishment.** Downlink sessions use progressive download or DASH, with multiple manifests and service locations; the client obtains service access information.
- **Authorisation.** Per-application authorisation of media session handling using OAuth 2.0 and the common API framework.
- **Reporting.** Quality-of-experience metrics, consumption reporting and data collection and exposure.
- **Network cooperation.** Dynamic policies with service operation points, background data transfer, congestion marking (L4S), quality monitoring, network assistance based on the application function or on the access network bit rate recommendation, [network slicing](glossary.html#g-network-slice) and multi-access delivery with traffic steering.
- **Delivery options.** Edge processing, delivery through eMBMS and through 5G [multicast and broadcast](glossary.html#g-mbs), uplink streaming with remote control and protected content with DRM.
- **Other.** Service URL handling, energy information collection and exposure, and a mode independent of the 5G system.

![A flow of a streaming session: provisioning, service access information, session start, reporting and policy updates. This is an original telcodex.io diagram.](images/streaming-session-flow.svg "Steps of a streaming session")

## The Release 20 key topic study

TR 26.804 studies improvements called key topics, each with description, collaboration scenarios, deployment architectures, call flows, gaps and candidate solutions. The initial set covers content preparation, traffic identification, HTTP/3, other transport protocols, uplink streaming, background traffic, content-aware streaming, use of network events, per-application authorisation, protected and valuable content, large-scale delivery of live services over unicast, extensions for slicing, the service handler and URLs and server configuration. The extension set covers a media delivery specification, common client metadata, server and network assisted streaming, multi-access delivery, delivery from several endpoints, modem usage optimisation, DASH and HLS interoperability, harmonisation of real-time and streaming, improved quality support (L4S, PDU sets and monitoring), QUIC-based delivery, in-band rate limit signalling, dynamic content generation and latency measurement and control. The report ends with recommendations for stage 2 and possibly stage 3 work.

## Multicast adaptive streaming

TR 26.802 studies how to deliver adaptive bit rate streams over multicast and broadcast. It reviews the older multimedia broadcast system and the DVB multicast ABR reference architecture, then raises eleven key issues, such as multicast ABR in 5GMS, the interface between the multicast session function and transport function, collaboration scenarios, reuse of the older service layer, client options, hybrid services, delivery through the older multicast system, repair of lost objects by unicast and combining multicast and unicast. It lists potential solutions and recommends normative work. Multicast on the network side is explained on [multicast and broadcast services](multicast-broadcast-services.html).

![A diagram of a stream delivered to many clients over a multicast path, with a unicast path for repair. This is an original telcodex.io diagram.](images/multicast-abr-concept.svg "Multicast with unicast repair")

## Where it connects

The real-time architecture builds on this one; read [real-time communication](real-time-communication.html) next. Slicing for media is covered on [network slicing](network-slicing.html), and policy on [policy control and URSP](policy-control-and-ursp.html). The hub [media, XR and codecs](media-and-xr.html) places this page in context.

## In short

- 5GMS defines functions, APIs, provisioning, reporting and network cooperation for streaming.
- TR 26.804 lists more than two dozen key topics for extension and is not to be implemented.
- TR 26.802 studies multicast ABR with eleven key issues.

## Where to look in the specifications

- TS 26.501: the 5GMS general description and architecture.
- TR 26.804: key topics for extensions.
- TR 26.802: multicast architecture enhancement.
- TR 26.941: slice replacement study for streaming (see [network slicing](network-slicing.html)).
