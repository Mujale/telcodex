# Edge computing

Edge computing puts application servers close to the user so that responses are quicker and long data paths are avoided. 3GPP handles it on two levels: the 5G system finds and reaches a nearby server, and an application-layer architecture lets devices and servers discover and use edge services. This page describes both.

> **Status:** Normative baseline. TS 23.548 (version 20.0.0) and TS 23.558 (version 20.3.0) are Release 20 specifications. The application-layer summary notes that large tables were only read from captions, so some detail is limited here.

## Why the network has to help

An application is normally reached through a name lookup, and the answer may point to a distant server. To use a local one, the system must give the device a nearby answer and keep the data path short. TS 23.548 builds on enabling mechanisms from TS 23.501: routing locally, steering traffic, keeping sessions and services continuous, and letting an application influence the route. It covers networks of any kind of operator in non-roaming and roaming cases, including local breakout and home-routed sessions with breakout in the visited network.

![A device resolving a name and being sent to a nearby edge server instead of a central one. This is an original telcodex.io diagram.](images/edge-discovery-concept.svg "Edge discovery in outline")

## Finding the edge server

Key ideas in TS 23.548:

- The edge application server discovery function ([EASDF](glossary.html#g-easdf)) takes part in name resolution for a session and can add information, so the answer fits where the device is attached.
- An edge DNS client in the device can help with discovery and re-discovery.
- Discovery and re-discovery work with a distributed anchor model, with dynamic placement of the session anchor, with session breakout, and with a local name server.
- Common choices can be made for a set of devices.
- When the edge relocates, steps include replacing server addresses, simultaneous connectivity, packet buffering and application triggers.
- The specification also covers exposure to the edge application server, including quality of service monitoring and a local exposure function ([NEF](glossary.html#g-nef)), address provisioning for the application layer, N6 delay measurement and local offloading with an intermediate session function.

![Options for placing anchors and edge hosting in non-roaming and roaming cases. This is an original telcodex.io diagram.](images/edge-deployment-options.svg "Edge deployment options")

## The edge enabler layer

TS 23.558 defines a layer that supports applications. An edge enabler client in the device and an edge enabler server cooperate with a configuration server, together written [EEC, EES and ECS](glossary.html#g-ees-ecs-eec). The layer covers service provisioning, registration, discovery of application servers, capability exposure, service continuity, security, dynamic instantiation, charging, bundles of application servers, federation and roaming between providers, and content synchronisation. It also defines service areas, identities, and the interfaces between the entities. Later clauses add edge node sharing, notification management, service reliability and satellite access.

![The edge enabler client, edge enabler server and configuration server with the edge application server. This is an original telcodex.io diagram.](images/edge-enabler-layer.svg "The edge enabler layer entities")

## Service continuity

When a device moves, the application context may need to follow it. TS 23.558 describes scenarios, procedures and information flows for application context relocation, and context relocation for the enabler client. This pairs with the network-side relocation steps described above.

## Where this meets other topics

Edge computing uses [policy control](policy-control-and-ursp.html) for steering, [network slicing](network-slicing.html) for differentiated treatment and [CAPIF](capif-and-exposure.html) for secure exposure. The [5G procedures](5g-procedures.html) page lists the session flows involved, and [satellite access](ntn-3gpp.html) support in the enabler layer ties it to non-terrestrial networks.

## In short

- The network helps the device find a nearby server through name resolution support and session anchoring.
- An application-layer enabler provides registration, discovery, exposure and continuity.
- Roaming, federation and satellite access are part of the enabler specification.

## Where to look in the specifications

- TS 23.548 - 5G system enhancements for edge computing (stage 2).
- TS 23.558 - architecture for enabling edge applications.
- TS 23.501 clause 5.13 - the enabling mechanisms that TS 23.548 builds on.
