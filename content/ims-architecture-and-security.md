# IMS architecture and security

This page gives you the map of [IMS](glossary.html#g-ims) as it is specified in Release 20: the functions and their roles, how users and services are named, how services are triggered, how emergency sessions are handled, how the subscriber database is reached, how operators interconnect and how signalling and media are protected. TS 23.228, the stage 2 description, is very large, so this page follows its structure rather than every flow.

> **Status:** Release 20 normative specifications (TS 23.228, TS 23.167, TS 29.228, TS 29.328, TS 29.165, TS 33.203, TS 33.328, plus TS 33.210 for network domain security). The summary of TS 29.165 has no captured title beyond its name, the inter-IMS network to network interface. No 6G-specific design is in these documents.

## The cast of functions

![A diagram of the main IMS functions: the proxy, interrogating and serving session control functions, the subscriber database, application servers and media resource functions. This is an original telcodex.io diagram.](images/ims-entities-concept.svg "Main IMS functions")

- **[P-CSCF](glossary.html#g-cscf)** is the first contact point for a device. It forwards signalling and takes part in security and quality of service handling.
- **I-CSCF** is an entry point of a home network that helps find the right serving function.
- **S-CSCF** is the serving function that registers the user, applies services and routes sessions.
- **BGCF** chooses where to break out to other networks.
- **[HSS](glossary.html#g-hss)** holds subscriber data. The Cx interface links it to the I-CSCF and S-CSCF, and the Sh interface links it to application servers.
- **Application servers** run the services. The ISC interface is how the S-CSCF triggers them.
- **MRF** (a controller and a processor) provides conference bridges, announcements and transcoding.
- **E-CSCF and LRF** serve emergency sessions.

TS 23.228 also covers naming and addressing: private and public user identities, globally routable user agent identifiers, wildcard identities, public service identities and number handling through DNS. Further parts cover roaming and transit architectures, border control, restoration, load balancing, overload control and business trunking, and a list of annexes for access types. The annexes include the 5G access to IMS, satellite narrowband access, [WebRTC](glossary.html#g-webrtc) access and the IMS [data channel](glossary.html#g-ims-data-channel).

## Registration and sessions

![A simple sequence showing registration from the device through the proxy and interrogating functions to the serving function and subscriber database. This is an original telcodex.io diagram.](images/ims-registration-concept.svg "The idea of IMS registration")

When a device registers, the proxy forwards the request, the interrogating function asks the subscriber database which serving function to use, the serving function is assigned and the database is updated. The Cx procedures in TS 29.228 name these steps: user registration status query, serving function assignment, network-initiated de-registration, location query, profile download and authentication. Sessions then follow origination and termination flows with preconditions, routing and release.

## Emergency sessions

TS 23.167 explains that emergency services must work regardless of the access type, including cellular terrestrial or satellite access, fixed broadband and wireless local access. A device with credentials makes an emergency registration or reuses its home registration; a device without credentials may start a session without a security association, unless regulation requires credentials. The document covers the emergency function, location retrieval, interworking with emergency call centres, eCall over IMS and emergency from a device behind a relay. The satellite studies on [voice, security and charging over satellite](satellite-voice-security-charging.html) build on this.

## Interfaces to data and to other networks

TS 29.328 describes the Sh interface between an application server and the subscriber database: read, update, subscribe and notify, permission lists and a related events mechanism. TS 29.165 describes interconnection between operators: the border functions at the network edge, how signalling and media cross the boundary, naming and addressing, security and charging, and a long list of services that must work across the interface, from supplementary services to messaging, telepresence and mission-critical services.

## Security

![A diagram of the five security associations that protect IMS access, shown between the device, the proxy and the network. This is an original telcodex.io diagram.](images/ims-security-associations.svg "Security associations in IMS access")

TS 33.203 secures access to IMS. IMS is treated as an overlay on the packet domain, with its own authentication. The document describes five security associations, IMS authentication and key agreement, integrity and confidentiality protection of signalling between the device and the proxy (using IPsec), topology hiding and privacy handling, and annexes for other access cases such as fixed broadband and WebRTC. TS 33.328 protects media: secure RTP, TLS for message sessions and DTLS for data channels, with key management through session descriptions or a key management server and end-to-end options for groups. Signalling between network elements is covered by [network domain security](glossary.html#g-nds-ip), described on [5G security architecture](5g-security-architecture.html).

## In short

- IMS has proxy, interrogating and serving session control functions, a subscriber database and application servers.
- Emergency sessions, interconnection and subscriber-database interfaces each have their own specification.
- Access security protects signalling with IPsec; media security covers SRTP, TLS and DTLS.

## Where to look in the specifications

- TS 23.228 and TS 23.167: stage 2 IMS and emergency sessions.
- TS 29.228, TS 29.328 and TS 29.165: Cx/Dx, Sh and the inter-IMS interface.
- TS 33.203, TS 33.328 and TS 33.210: IMS access security, media security and network domain security.
