# Real-time communication

Real-time communication is the delivery of delay-sensitive media between peers, such as a conversational augmented reality service. 3GPP specifies an architecture for it in TS 26.506. It is built on the streaming architecture and adds functions, reference points and call flows for cooperation between an operator and a third-party media provider. This page explains the architecture and what it offers.

> **Status:** TS 26.506 is a Release 20 stage 2 specification. The supplied summary notes that figures and some tables were missing from the extracted text, so only the text that was present is summarised. No 6G-specific design is described.

## What it is

An [RTC](glossary.html#g-rtc) application is either a native application using the [WebRTC](glossary.html#g-webrtc) framework or a web application in a browser. An endpoint is a device with an RTC client or an RTC application server, possibly at the edge. Two functions sit in the trusted data network: an application function dedicated to RTC and an application server dedicated to RTC. A signalling function for WebRTC may be co-located with the application function. The client has an access function and a media session handler.

![A diagram of two RTC endpoints connected through signalling and media paths with an application function and server in the trusted data network. This is an original telcodex.io diagram.](images/rtc-architecture-concept.svg "Endpoints and functions in real-time communication")

## Generalised media delivery

The architecture includes a generalised media delivery model that integrates streaming and real-time communication. It defines generic entities (a media application function, a media application server, a media client with a session handler and access function, and a media-aware application), maps them to the real-time and streaming entities and defines reference points that are mapped to those of the real-time architecture. Some reference points are left undefined or private. If the two architectures differ, the real-time architecture takes precedence. Full integration of streaming and real-time communication is not addressed. The streaming side is on [5G media streaming](5g-media-streaming.html).

## Functions and reference points

The provisioning function lets an application provider set up quality of service support, charging, collection of quality-of-experience and consumption data and connectivity parameters. Other functions handle session handling, media delivery and policy. The reference points cover interactions between the client and the functions, between the functions, and with the network. A client-facing media transport interface also carries in-band energy information. The specification also defines application programming interfaces for provisioning, session handling and configuration.

## Reporting, policy and energy

![A diagram of a client reporting quality of experience metrics and consumption data to the application function, which uses them to adjust policy. This is an original telcodex.io diagram.](images/qoe-reporting-concept.svg "Reporting and policy in real-time communication")

- **Quality-of-experience reporting.** Clients report metrics so that the provider and the network can see how the service is experienced.
- **Consumption reporting.** Clients report which media were consumed.
- **Dynamic policies and application-specific handling of data units.** The provider can request policies, and the application can pass information on application data units such as a video frame or slice so the network handles them accordingly. This links to the policy framework on [policy control and URSP](policy-control-and-ursp.html).
- **Energy information.** Collection, reporting and exposure of energy-related information for sessions.

## Edge extension

The architecture extends to edge computing, so that real-time media functions and a media server can run close to the user. The enabling architecture is explained on [edge computing](edge-computing.html).

## Collaboration scenarios and call flows

Between an operator and a third-party media provider, three collaboration scenarios are described, each with call flows for provisioning, configuration and session setup. The annexes give architecture variants for the collaboration scenarios and for the RTC application, and these annexes are normative. The scenario descriptions include AR-related features, for example rendering shared between device and server, and spatial computing, which link to the [XR](glossary.html#g-xr) enabler study on [XR and immersive media](xr-and-immersive-media.html).

## How this differs from IMS telephony

[IMS](glossary.html#g-ims) multimedia telephony (see [MMTel and media handling](mmtel-and-media-handling.html)) is a call service with supplementary services. The real-time architecture here is a framework for third-party media applications that use WebRTC. The IMS [data channel](glossary.html#g-ims-data-channel) studies bring the two closer, as the next-generation real-time communication study explains.

## In short

- TS 26.506 specifies real-time media architecture built on the streaming architecture.
- A generalised media delivery model unifies the two.
- Reporting, policies, edge extension and energy information are the main capabilities.

## Where to look in the specifications

- TS 26.506: real-time media communication architecture.
- TS 26.501: the streaming architecture it extends.
- TR 23.700-56: next-generation real-time communication study (see the [MMTel](glossary.html#g-mmtel) page).
