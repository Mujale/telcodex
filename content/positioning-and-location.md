# Positioning and location

Finding where a device is serves emergency calls, fleet management, safety and many other services. This page collects what the supplied documents say about location in three places: the user plane location protocol between a device and a location server, the key management service for [sidelink](glossary.html#g-sidelink) positioning and the mission-critical location management protocol. It also notes what the 6G radio study says about [positioning accuracy](glossary.html#g-positioning-accuracy), which is a target and not a specification.

> **Status:** TS 24.572, TS 29.586 and TS 24.283 are Release 20 stage 3 texts. The summary of TS 24.283 carries a cover note saying the document has not been approved and shall not be implemented, so treat it as a provisional text. The positioning KPIs and measurement tests mentioned from TR 38.914 and TS 38.133 are study targets and conformance tests respectively.

## Where positioning sits

A device can be located in several ways. The control plane uses signalling through the core, the user plane uses a data connection between the device and a location server, and the radio side defines the measurements. Radio positioning measurements are covered at the test level in [radio resource management](nr-rrm.html), where positioning measurements in the idle and inactive states are listed among the RRC requirements. The sensing topic in [ISAC](isac.html) is related but different, since it finds objects that need not take part.

![A set of positioning approaches shown side by side: radio-based measurements, satellite navigation and sidelink ranging. This is an original telcodex.io diagram.](images/positioning-methods-concept.svg "Families of positioning methods")

## User plane location: TS 24.572

TS 24.572 defines the stage 3 protocols for location services in the user plane of the 5G system. Two protocols appear:

- **[LCS-UPP](glossary.html#g-lcs-upp)**, which carries positioning messages between the device and the [location management function](glossary.html#g-lmf), and supports location event reporting to a client or application function.
- **UPP-CM**, which manages the secured connection those messages travel in.

The secured connection is a TLS connection established over a data session, followed by a binding step. The document covers the architecture and overview, coexistence with other user plane location solutions and how one is chosen, positioning management and the elementary procedures for connection establishment, release and modification, initiated by either the network or the device. It then specifies message transport, error handling, message contents and information element coding, and system parameters and timers.

![A protocol stack showing a device and a location function connected by a secured connection that carries positioning messages. This is an original telcodex.io diagram.](images/lcs-up-stack-concept.svg "The user plane location stack")

The specification builds on the stage 2 location services description, the control plane procedures and the LTE positioning protocol, and uses the device policy specification to help with selection. See [policy control and URSP](policy-control-and-ursp.html) for that policy channel.

## Sidelink positioning keys: TS 29.586

TS 29.586 is the stage 3 definition of a service-based interface of the sidelink positioning key management function, which supports ranging-based services and sidelink positioning. It offers two services. The discovery service authorises announcing, monitoring and discovery for sidelink positioning. The key request service provides a unicast key operation that lets a device request keys for protecting sidelink positioning. Like other stage 3 documents, it defines resources, request and response data and error handling using HTTP and JSON. More about this style is on [NF service APIs](nf-service-apis.html).

## Mission-critical location management: TS 24.283

The summary of TS 24.283 shows that it specifies the protocol for mission-critical location management. It defines a client, a server and a configuration management server, identities for clients, and reference points between them and toward interworking and other servers. The server offers a reporting service (registration, update, deregistration, configuration and location reports) and an information service. The larger mission-critical context is on [mission-critical services](mission-critical-services.html).

## Accuracy targets in the 6G study

The 6G radio study has a positioning accuracy requirement table and says positioning should work with both radio-dependent and radio-independent techniques, naming enhanced cell identity and assisted satellite positioning as examples. These are study targets for evaluating a new radio, not features of any specification yet. The numbers are in the study, and this page does not quote them. See also [6G KPIs and targets](6g-kpis-and-targets.html).

## In short

- User plane positioning uses TLS-protected connections and two protocols, LCS-UPP and UPP-CM.
- Sidelink positioning has its own key management service with discovery authorisation and unicast key request.
- A mission-critical location protocol exists as a provisional text; the 6G study only sets accuracy targets.

## Where to look in the specifications

- TS 24.572: user plane location protocols.
- TS 29.586: sidelink positioning key management services.
- TS 24.283: mission-critical location management protocol.
- TS 38.133 and TR 38.914: positioning measurement tests and accuracy requirements.
