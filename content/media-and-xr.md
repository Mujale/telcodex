# Media, XR and codecs

Video, audio and immersive content make up much of what people do on a mobile network, and 3GPP specifies how they are streamed, how real-time calls are carried and how extended reality ([XR](glossary.html#g-xr)) traffic is treated. This hub explains the landscape in the supplied documents: the streaming architecture, the real-time communication architecture, XR enablers, video coding studies and [avatar](glossary.html#g-avatar) and codec work. It also notes the immersive communication use case of the 6G study.

> **Status:** TS 26.501 and TS 26.506 are Release 20 normative architecture specifications. The other pages cover studies (TR 26.804, TR 26.802, TR 23.700-51, TR 26.966, TR 26.813, TR 26.858) and are informative. The immersive communication requirement of the 6G study (TR 22.870, with a matching requirement area in TR 38.914) is a study target, not a feature.

![A strip showing the learning path stage that contains the media section. This is an original telcodex.io diagram.](images/path-media.svg "Where the media section sits in the learning path")

## The landscape

Media on a mobile network follows two broad patterns. In streaming, content flows mostly one way and is consumed as it arrives, for live or stored media. The 5G media streaming architecture describes it with network and device functions, application programming interfaces, provisioning and reporting. In real-time communication, delay-sensitive media passes between peers, for example in a conversational AR service, and an architecture based on the streaming one adds reference points and call flows. Both can ask the network for quality of service, report how users experience the service and use edge computing. Between them sits the [IMS](glossary.html#g-ims) telephony service described on [MMTel and media handling](mmtel-and-media-handling.html).

![A map of media topics: streaming, real-time communication, XR enablers, video coding and avatars, with arrows to the 5G system. This is an original telcodex.io diagram.](images/media-landscape.svg "Media topics in the supplied specifications")

## The pages in this section

- [5G media streaming](5g-media-streaming.html): architecture, provisioning, reporting, policies, uplink streaming and the studies about extending them, including multicast adaptive streaming.
- [Real-time communication](real-time-communication.html): the architecture for real-time media with the operator and a third-party provider, edge extension, reporting and policies.
- [XR and immersive media](xr-and-immersive-media.html): the application enabler study for XR, the study of new video coding tools and the immersive communication requirement of the 6G study.
- [Avatars and codecs](avatars-and-codecs.html): the avatar representation study and the codec programming interface study.

## Immersive communication in the 6G study

The 6G use case study has a section on immersive communication with 19 use cases, such as immersive games, rendering moved off the device, immersive teaching, collaboration across sites, synchronised media, holographic telepresence and mixed-reality games. Its requirements ask for dynamic adaptation of XR quality of service from the level of a media stream to a burst, placement of content relative to the real environment and consistent quality for interactive holographic media. The 6G radio study reuses a composite requirement for immersive communication in its evaluation. These items are requirements for study; the supplied set does not describe a 6G media architecture. For the wider scenario set see [6G usage scenarios](6g-usage-scenarios.html).

## How media connects to the rest of the site

Quality and policy for media rely on the policy function in [policy control and URSP](policy-control-and-ursp.html) and on slicing as in [network slicing](network-slicing.html). Delivery to many receivers relates to [multicast and broadcast services](multicast-broadcast-services.html). Data delivery for XR in the enabler layer is covered on [SEAL and application enablement](seal-and-application-enablement.html). The [ultra-low bit rate speech codec](glossary.html#g-ulbc) study is on [voice, security and charging over satellite](satellite-voice-security-charging.html).

## Reading order

Read [5G media streaming](5g-media-streaming.html) first, since the real-time architecture is built on it, then real-time communication, then XR, and finally avatars and codecs.

## In short

- Streaming and real-time communication are separate architectures that share a media delivery model.
- XR traffic has special properties that enablers and quality handling must address.
- The 6G study lists immersive communication as a requirement; the media specifications are baseline.

## Where to look in the specifications

- TS 26.501 and TS 26.506: streaming and real-time architectures.
- TR 26.804 and TR 26.802: streaming extension and multicast studies.
- TR 22.870: immersive communication use cases.
