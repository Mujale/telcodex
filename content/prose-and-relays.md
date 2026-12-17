# Proximity services and relays

Proximity services let devices find and talk to each other directly when they are close, without sending their traffic through the network. A relay lets a device that has poor or no coverage reach the network through another device. This page explains the 5G proximity services ([ProSe](glossary.html#g-prose)) as specified in Release 20: the five enablers, the policy and security pieces and the service interfaces in the core.

> **Status:** Release 20 normative specifications (TS 23.304 for the stage 2 system, TS 24.555 for device policies, TS 29.553, TS 29.555 and TS 29.559 for core services, TS 33.503 for security). The 6G radio study keeps NR sidelink as it is for vehicle and mission-critical use, so proximity is baseline here. Read [mission-critical services](mission-critical-services.html) first if your interest is public safety.

## The five enablers

TS 23.304 lists five enablers:

1. **Direct discovery.** A device finds other proximity-enabled devices nearby using direct radio transmissions over NR. Discovery may be open or restricted, and a dedicated function manages the names used.
2. **Direct communication.** Devices in range set up a path between them, with broadcast, groupcast or unicast modes.
3. **UE-to-network relay.** A relay device gives another device indirect connectivity to the network, with layer 2 and layer 3 variants and multi-hop operation through intermediate relays.
4. **UE-to-UE relay.** A relay lets two end devices communicate when they are out of range of one another, with single-hop, multi-hop layer 3 and integrated discovery.
5. **Intermediate relay.** An intermediate relay forwards traffic in a multi-hop chain towards the network.

![A diagram of a remote device reaching the network through a relay device, with a dashed direct link to a second device. This is an original telcodex.io diagram.](images/prose-relay-concept.svg "A relay extends the reach of the network")

Around these enablers, TS 23.304 covers service authorisation and provisioning of policies and parameters, subscription and authorisation towards the radio network, identifiers, address allocation, quality of service, emergency service through a relay, limited service state, path selection and switching between direct and network paths, multi-path communication, reselection between relays, power saving in the direct link, congestion control for relays, relaying of public warnings and use in non-public networks.

## Discovery models

![A comparison of open and restricted discovery with who announces and who monitors in each. This is an original telcodex.io diagram.](images/prose-discovery-models.svg "Open and restricted discovery")

The discovery policy and the name management function work together: a device announces or monitors, and the network authorises it. The stage 3 specification TS 29.555 defines the interface between name management functions of different networks, so discovery can work across home, visited and local networks. It offers operations to authorise announcing and monitoring and to update them.

## Policy in the device

TS 24.555 specifies how proximity policies are encoded in the policies that the network sends to a device. It covers policy for discovery, direct communication, the relay and remote device roles, the end device and relay roles for UE-to-UE relay, multi-hop relay, and the reporting of usage information. These policies are carried by the same device policy mechanism that is used for route selection, described on [policy control and URSP](policy-control-and-ursp.html).

## Core services and security

![A diagram of the core service interfaces used by proximity services: anchor, name management and key management. This is an original telcodex.io diagram.](images/prose-service-apis.svg "Core services supporting proximity")

- **Anchor services (TS 29.553).** The ProSe anchor function supports control plane security for relays. It stores and retrieves context for remote, end and intermediate devices, checks whether a device is authorised to use relay services and resolves a remote user identifier to the [permanent subscriber identifier](glossary.html#g-supi). It offers two services, a key service for registering and retrieving context and a service for resolving the remote user.
- **Key management (TS 29.559).** The key management service supports the keys for the direct link; the summary here is short, so the detail is limited.
- **Name management (TS 29.555).** As above.
- **Security architecture (TS 33.503).** The security architecture covers protection of discovery, direct communication and relays, and is the reference for the services above.

The style of these interfaces matches the other core services in [NF service APIs](nf-service-apis.html), and the roles of relays in public safety are in [mission-critical services](mission-critical-services.html). Security for new services is also summarised on [security for new services](security-for-new-services.html).

## In short

- Five enablers cover discovery, direct communication and three relay types.
- Device policy and core services (anchor, name management, key management) support them.
- Release 20 content is baseline; NR [sidelink](glossary.html#g-sidelink) is reused as is in the 6G study.

## Where to look in the specifications

- TS 23.304: stage 2 for 5G proximity services.
- TS 24.555: device policies.
- TS 29.553, TS 29.555, TS 29.559: anchor, name management and key management services.
- TS 33.503: security for proximity services.
