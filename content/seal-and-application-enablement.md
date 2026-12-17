# SEAL and application enablement

Many vertical applications need the same helpers: where is a user, who belongs to a group, how is a device configured, how are keys shared and how is data delivered. Instead of rebuilding these each time, 3GPP specifies a common layer called [SEAL](glossary.html#g-seal), the service enabler architecture layer for verticals. This page explains SEAL, its data delivery enabler, the spatial services for mobile metaverse use and the studies that guide how enablers are adopted.

> **Status:** TS 23.434, TS 23.433 and TS 23.437 are Release 20 normative specifications. TR 23.700-35 (phase 4 study) and TR 23.949 (usage guidance) are informative. TR 23.947 (guidelines for application enablement usage) is included in the set; its cover text, as summarised, says it is not to be implemented. The summaries of TR 23.700-35 and TR 23.949 are brief, so the studies are described at overview level.

## What SEAL provides

TS 23.434 defines SEAL as a set of services that are shared by vertical applications, such as vehicle or drone applications. Its scope lists managing groups, configuration, location, identity, keys and network resources, handling notifications, exposing slice capabilities, delivering data and supporting application analytics, plus additions on AI/ML enablement, satellite access and spatial services. SEAL offers its services as APIs, expects the interactions between application servers and SEAL servers to follow the common API framework described on [CAPIF and exposure](capif-and-exposure.html), and asks SEAL to cope with discontinuous satellite coverage and [store-and-forward](glossary.html#g-store-and-forward) operation in the 4G system.

![A diagram of common SEAL services as a set of tiles with vertical applications above and the network below. This is an original telcodex.io diagram.](images/seal-service-set.svg "Common services in SEAL")

SEAL defines a generic functional model with clients and servers, business relationships between application providers, enabler providers and operators, identities and deployment options. The AI/ML enablement and analytics services connect to [AI/ML enablement](aiml-enablement-layer.html), and the slice capability service is the one described on [network slicing](network-slicing.html).

## Data delivery: SEALDD

TS 23.433 specifies the data delivery enabler. It provides storage and delivery of application data for verticals. Its main areas are:

- application signalling and data transmission between clients and servers, with downlink and uplink pull and push modes;
- connection management, including policy-based establishment and deletion, geofence control and connection status exposure;
- redundant end-to-end transmission with duplication and elimination for very reliable services;
- server discovery and selection, data storage and relocation of the server for service continuity;
- measurement of transmission quality, rate and congestion control and quality guarantees;
- policy configuration and enforcement notification, background data transfer, transmission for [XR](glossary.html#g-xr) and multi-modal services, adaptive transmission using the AI/ML enabler and broadcast or multicast delivery;
- delivery over satellite access.

![A diagram of the four data delivery modes: downlink pull, downlink push, uplink pull and uplink push. This is an original telcodex.io diagram.](images/sealdd-modes.svg "Pull and push delivery modes")

Roaming is not covered in this release, and two business relationship options are described. XR and multi-modal topics connect to [XR and immersive media](xr-and-immersive-media.html) and multicast delivery to [multicast and broadcast services](multicast-broadcast-services.html).

## Spatial anchors and maps: TS 23.437

TS 23.437 supports mobile metaverse services. A [spatial anchor](glossary.html#g-spatial-anchor) ties a place in three dimensions to service information so that authorised users can find the service there. A spatial map is built from processed sensor data and makes localisation and anchor assignment possible. The specification covers creation, update, deletion, retrieval, discovery and subscription for anchors and for maps, group management for anchors, usage information, a localisation service, registration of data sources and of application servers with map capabilities, and APIs. It can use [sensing result](glossary.html#g-sensing-result)s from the network, as described on [ISAC architecture](isac-architecture.html).

![A diagram of anchors attached to places in a space with a map beneath them built from several data sources. This is an original telcodex.io diagram.](images/spatial-anchor-concept.svg "Anchors and maps")

## Studies and guidance

TR 23.700-35 is the phase 4 study of SEAL and reports technical gaps, adoption gaps and guidance on API design; it lists eight technical gaps. TR 23.949 gives usage guidance for SEAL services, and TR 23.947 gives guidelines for application enablement in general. Because those documents are overview material, they are best read when you plan to build on the enablers, together with the specific enabler pages: [V2X services](v2x-services.html) and [UAS and drones](uas-and-drones.html).

## In short

- SEAL offers common vertical services such as location, groups, configuration, keys and data delivery.
- [SEALDD](glossary.html#g-sealdd) handles data transmission and storage, and TS 23.437 adds spatial anchors and maps.
- Studies and guidance documents help applications adopt the enablers; one is marked not to be implemented.

## Where to look in the specifications

- TS 23.434: SEAL architecture and common services.
- TS 23.433: data delivery enabler.
- TS 23.437: spatial anchors and spatial maps.
- TR 23.700-35, TR 23.949, TR 23.947: study and guidance documents.
