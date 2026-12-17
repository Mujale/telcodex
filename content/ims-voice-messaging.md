# IMS, voice and messaging

Voice calls, video calls and text messages in a mobile network are carried by a layer called the IP Multimedia Subsystem, or [IMS](glossary.html#g-ims). It sits on top of 4G and 5G access, so the same calling service works over different radio technologies. This hub explains what IMS is in plain words, what the Release 21 service requirements add for the 6G era and where to find the detail on architecture, restoration after failures, media handling and short messages.

> **Status:** The IMS service requirements (TS 22.228) and the telephony service description (TS 22.173) are stage 1 documents stamped Release 21 in the supplied set, with explicit 6G references. The stage 2 and stage 3 documents covered on the linked pages are Release 20 baseline content. Nothing here describes a finished 6G IMS design.

![A strip showing the learning path stage that contains the IMS, voice and messaging section. This is an original telcodex.io diagram.](images/path-voice.svg "Where the voice and messaging section sits in the learning path")

## IMS in plain words

IMS is a set of core network functions that set up and control multimedia sessions with a signalling protocol called [SIP](glossary.html#g-sip). A phone registers with IMS, and when it places a call IMS finds the called party, applies services such as call forwarding and connects the media. The access network, for example NR or LTE, only provides the IP connectivity and the quality of service. Because IMS is separate from access, a call can also move to another access type or reach a user on a fixed line.

![A layered picture with access networks at the bottom, IP connectivity above them and IMS control with application servers on top. This is an original telcodex.io diagram.](images/ims-layers-concept.svg "IMS sits above any access that provides IP connectivity")

The requirements document describes IMS as access independent. It lists 3GPP accesses (including a 6G radio access in the Release 21 version), non-3GPP accesses with specified interworking and other accesses that are outside 3GPP, such as satellite or fixed lines.

## What Release 21 adds to the requirements

The supplied stage 1 text for IMS adds references to a 6G radio access and a 6G system, definitions related to AI agents, a clause on advanced media user experience and a clause on an intelligent communication assistant. The assistant is defined as a virtual assistant with AI capabilities, located in the operator network, that talks to users over IMS through voice, video, text or gestures. The telephony service text adds a clause on AI-enhanced IMS services. These are requirements; the supplied sources do not define an architecture for them. The AI side is discussed on [6G AI agents and services](6g-ai-agents-and-services.html).

## What is in this section

- [IMS architecture and security](ims-architecture-and-security.html): the roles of the session control functions, naming, service control, emergency sessions, the interfaces to the subscriber database, interconnection and the security of signalling and media.
- [IMS restoration](ims-restoration.html): what happens when session control functions fail, and a study on how to stop a flood of registrations.
- [MMTel and media handling](mmtel-and-media-handling.html): the telephony service and its supplementary services, media negotiation and the [data channel](glossary.html#g-ims-data-channel).
- [SMS and messaging](sms-and-messaging.html): short messages over the service-based core, character sets, IMS messaging and [USSD](glossary.html#g-ussd).

![A map of the section with the hub in the centre and four pages around it. This is an original telcodex.io diagram.](images/ims-page-map.svg "The pages of this section")

## Where voice meets the rest of the site

Voice over satellite is covered on [voice, security and charging over satellite](satellite-voice-security-charging.html). The baseline 4G core is on [EPC and 4G baseline](epc-4g-baseline.html), and the 5G pieces are on [5G system architecture](5g-system-architecture.html). Charging for IMS is described on [IMS and API charging](ims-and-api-charging.html). Mission-critical voice has its own architecture on [mission-critical services](mission-critical-services.html).

## Reading order

Start with this hub, then read the architecture page for the vocabulary, then pick restoration, media or messaging according to your interest. The architecture page is the foundation for the others.

## In short

- IMS is the access-independent layer that carries voice, video and messaging.
- Release 21 requirements add 6G access references and AI-related assistant requirements.
- The other pages cover architecture, restoration, media and messages.

## Where to look in the specifications

- TS 22.228: IMS service requirements, including the Release 21 additions.
- TS 22.173: multimedia telephony service and supplementary services.
- TS 23.228: stage 2 architecture (detail on the architecture page).
