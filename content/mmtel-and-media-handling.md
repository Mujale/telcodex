# MMTel and media handling

Multimedia telephony, usually shortened to [MMTel](glossary.html#g-mmtel), is the standard calling service on [IMS](glossary.html#g-ims): speech, video and text between users, with the familiar extras such as call waiting, diversion and barring. This page connects the service description (stage 1) with the rules for how a phone and the network handle the media, the application enabler for [data channel](glossary.html#g-ims-data-channel)s and two studies about the next generation of real-time communication.

> **Status:** TS 22.173 (stamped Release 21), TS 26.114, TS 23.392 and TS 26.132 are normative texts; TR 23.700-57 and TR 23.700-56 are studies. The summary of TS 26.132 is thin and its large tables were summarised from captions, so detail here is limited. The AI-enhanced IMS services clause in TS 22.173 is a requirement area, not a design.

## The service

TS 22.173 describes MMTel as real-time two-way conversation that carries speech, video and, where wanted, further data among two or more participants. A call may begin with a single medium and gain more as it goes. Supplementary services apply to all media of a communication. Default media handling covers speech, video, real-time text, file transfer, clip sharing and other media, where each is optional in a device but at least one common format per media type is required.

The supplementary services follow the behaviour users know from older telephony:

- identification services: showing or hiding the caller and called numbers, and enhanced calling name;
- diversion, waiting, hold and barring (including dynamic blocking);
- completion of calls to busy or unresponsive users, and message waiting indication;
- conference and three-party calling, transfer, advice of charge, reverse charging and closed user groups;
- flexible alerting, malicious communication identification and anonymous communication rejection.

![A stack of the MMTel service layers: the user-visible service, supplementary services, media handling and the IMS signalling beneath them. This is an original telcodex.io diagram.](images/mmtel-service-stack.svg "Layers of the telephony service")

Multi-device and multi-identity use is described too: a user may use several public identities, including identities lent by others, with permission that the owner can revoke. A Release 21 clause adds AI-enhanced IMS services, which stage 3 and stage 2 documents in the supplied set do not detail. See [IMS, voice and messaging](ims-voice-messaging.html).

## Media handling: TS 26.114

TS 26.114 defines how a multimedia telephony client behaves with respect to media. The aim is that users get at least the quality of circuit-switched calls from comparable network resources. It covers:

- codecs for speech, video, real-time text and still images;
- negotiating media with session descriptions, including the RTP profile and bandwidth;
- negotiation of the quality of service and a hint for it, plus delay budget information and the access network bit rate recommendation;
- video extensions such as orientation, region of interest, retransmission and forward error correction;
- jitter buffer management, packet loss handling and media adaptation, including congestion marking;
- interworking with circuit-switched and other networks, DTMF, fax and conferencing;
- quality of experience metrics and management objects;
- annexes for error robustness, immersive teleconferencing and AI/ML assisted media processing.

![A diagram of an offer and answer exchange in which two clients agree on codec, bandwidth and quality. This is an original telcodex.io diagram.](images/sdp-negotiation-concept.svg "Negotiating media between two clients")

The data channel part (DCMTSI) allows applications to run next to a call, which links to the next topic. For the codec side of satellite voice see [voice, security and charging over satellite](satellite-voice-security-charging.html), and for general media topics see [media and XR](media-and-xr.html).

## The data channel and the MMTel enabler

TS 23.392 specifies an application enablement layer for MMTel. It manages data channel applications and their profiles in a repository, controls which applications a device downloads, and supports calls where an application or a third party takes part, either with a data channel from the application to the person or from the person to the application. It also covers a standalone data channel, [avatar](glossary.html#g-avatar) communication from an application to a person and coordination among several application servers.

![A diagram of a call with a data channel connecting the device to an application server in parallel with the audio and video. This is an original telcodex.io diagram.](images/data-channel-concept.svg "A data channel next to a call")

## Studies on the next step

TR 23.700-57 (phase 2 of the enabler study) lists six key issues: alignment with the IMS capability exposure framework, searching a long list of data channel applications, standalone channels, the northbound interface of the repository, virtual numbers that hide the real number, and further items. Solutions exist for most, though virtual numbers have none. TR 23.700-56 (next-generation real-time communication, phase 3) covers establishing an application data channel during alerting, better exposure of IMS events and dynamic configuration of media endpoints. Both are informative and say they do not extend the older APIs. The aim is a bridge to the generalized real-time media delivery described on [real-time communication](real-time-communication.html).

## Terminal acoustics

TS 26.132 gives the test methods for terminal acoustic performance of narrowband, wideband, super-wideband and fullband telephony on several radio technologies, while the requirements are in another specification.

## In short

- MMTel is the IMS telephony service with a long list of supplementary services.
- TS 26.114 defines client media handling; TS 23.392 adds the data channel enabler.
- Two studies explore data channel setup, exposure and virtual numbers.

## Where to look in the specifications

- TS 22.173 and TS 26.114: service and media handling.
- TS 23.392, TR 23.700-57 and TR 23.700-56: enabler and next-generation studies.
- TS 26.132: terminal acoustic test methods.
