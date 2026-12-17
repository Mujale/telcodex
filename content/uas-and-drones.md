# UAS and drones

An uncrewed aerial system, or [UAS](glossary.html#g-uas), is a drone together with the controller and the services around it. Mobile networks can help by connecting both the drone and its controller, by tracking where the drone is and by letting an authority approve a flight. This page explains the UAS application enabler (TS 23.255), the stage 3 services of the supplier that authorises drones (TS 29.255) and what the 6G radio study says about drones.

> **Status:** Release 20 normative specifications. The 6G radio study lists UAV service as a requirement area with a deployment scenario for air-to-ground coverage; no 6G drone design is in the supplied set. Sensing-based drone services are studied in a separate report, covered on [ISAC architecture](isac-architecture.html).

## The pieces

Drones are managed by a UAS service supplier ([USS](glossary.html#g-uss)) and, in some regimes, by a wider traffic management system. The network offers an application enabler layer, UAE, that sits on top of the common enabler services of [SEAL and application enablement](seal-and-application-enablement.html). It has a client in the drone or its controller and a server in the network, and the server offers APIs. The enabler applies to 4G and 5G.

![A diagram of a drone, its controller, the network enabler server and the service supplier with connections between them. This is an original telcodex.io diagram.](images/uas-architecture-concept.svg "Participants in a drone service")

Identities are central: a drone identifier, a system identifier, a supplier identifier and an identifier of the enabler server. The enabler helps register with the enabler layer and uses common services, for example location and group management.

## What the enabler does

The architectural requirements and procedures cover these areas:

- **Drone-to-drone communication** through the network using unicast.
- **Pairing and control quality.** Pairing a drone with its controller, provisioning quality for command and control traffic, collecting monitoring events from clients and changing quality when the controller is a phone or a paired device.
- **Control mode selection and switching.** Command and control can use several modes, for example through the network or through direct links. The enabler configures the modes and the primary and secondary links, lets the client switch without the server for immediate changes and monitors whether the direct link is available.
- **Monitoring.** Real-time connection status, location reporting, location deviation and reporting of network events to the supplier.
- **Multiple suppliers.** Capability reporting, policy and a change of supplier during flight, including an immediate change by the client.
- **Safety support.** Detect and avoid assistance, tracking dynamic drones relative to a host drone, flight path monitoring assistance, flight routes provided by the system, support for zones where transmission is not allowed and sensing-based avoidance of zones where drones are not allowed.

![A diagram of control mode switching between a network path and a direct path, with a client deciding when to switch. This is an original telcodex.io diagram.](images/c2-mode-switching.svg "Switching the control path")

The enabler also describes deployment models and edge placement. The edge options tie to [edge computing](edge-computing.html).

## Supplier services: TS 29.255

TS 29.255 is a stage 3 specification for the services of the USS, which is functionality within an application function. It defines one service on the interface between the supplier and the network: an authentication and authorisation service for the drone. The network function that consumes it, in the exposure function, can ask the supplier to authenticate and authorise a drone, and the supplier can notify the network when re-authentication, re-authorisation or revocation is needed. The specification defines a custom operation to request authentication, a notification operation, data types for drone authentication information and responses, error handling, security and use of the common API framework. The summary says it uses the authentication service of the application function; the full set of the service's attributes is not repeated here. The service model matches the pattern on [NF service APIs](nf-service-apis.html).

## What the 6G study says

The 6G radio study lists [UAV](glossary.html#g-uav) service as a requirement area: wide coverage, connectivity with high capacity and support for movement, in networks built for drones and in shared networks. It also lists an air-to-ground deployment scenario. Sensing for drones is a use case of the sensing requirement area, and the Release 20 sensing architecture is limited to aerial objects, as explained on [ISAC explained](isac-explained.html).

## In short

- The UAS enabler offers pairing, control quality, mode switching, monitoring and safety support for drones.
- The supplier services let the network authenticate and authorise drones and revoke authorisation.
- The 6G radio study keeps UAV service as a requirement area.

## Where to look in the specifications

- TS 23.255: application layer support for UAS.
- TS 29.255: stage 3 services of the UAS service supplier.
- TR 38.914: UAV requirement area and air-to-ground scenario.
