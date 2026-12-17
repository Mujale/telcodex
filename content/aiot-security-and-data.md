# AIoT security and data

Two supporting topics complete the [ambient IoT](glossary.html#g-ambient-iot) picture. One is how to keep the service secure when the devices are simple and may speak without being asked; the other is where the network stores the data about devices and applications. This page covers the second-phase security study TR 33.714 and the stage 3 specification TS 29.506 that defines how the [unified data repository](glossary.html#g-udm-udr) is used for AIoT data.

> **Status:** TR 33.714 is a study report with candidate solutions and conclusions. TS 29.506 is a Release 20 stage 3 specification; the supplied summary only partly lists its resources and attributes, so detail here is limited.

## What the security study adds

The first-phase security work covers isolated private networks. The second phase examines three additions: authorisation of a user device acting as an intermediate reader (topology 2), security for devices that can start communication on their own, and security of AIoT in public networks, including whether credentials should live on a subscriber card. Types of device that are limited to isolated private networks stay in that setting.

![A map of five security problems around the ambient IoT service: intermediate reader authorisation, device authentication, data protection, identity protection and paging amplification. This is an original telcodex.io diagram.](images/aiot-threat-map.svg "Five key issues in the security study")

### The five key issues

1. **Authorising the intermediate reader.** Without it, an attacker device could impersonate a legitimate reader, misuse the service or deny it to devices. The requirement is that the system can authorise a capable user device as an intermediate node.
2. **Authenticating autonomous devices.** Because such devices announce themselves and send data, existing authentication needs improvement. Threats include impersonating a device and so reporting a fake identity, which causes charging problems or device theft by replacement, and impersonating the network. The requirement is mutual authentication.
3. **Protecting information.** Data between an autonomous device and the network needs confidentiality, integrity or replay protection, since eavesdropping, manipulation and replay are possible.
4. **Protecting device identifiers.** Autonomous messages make some privacy mechanisms of the first phase infeasible, so the requirement is to prevent identification, linking and tracking through identifiers.
5. **Paging amplification.** One paging message can wake many devices through a mask or a group identifier, including unregistered devices. A forged paging message could make many devices answer, wasting network, application and radio resources. Protection is a "may" requirement and applies when group paging is in scope.

### Solutions

The study lists 24 solutions and maps them to key issues. Authentication solutions build on existing authentication and key agreement methods, including variants for inventory, command and registration and efficient variants. Identifier privacy solutions include stored temporary identifiers, [concealed subscription identifiers](glossary.html#g-suci), a [Bloom filter](glossary.html#g-bloom-filter) in group paging and identifier privacy during registration. Information protection solutions cover service communication and device-initiated procedures. Intermediate reader authorisation is addressed during reader selection and at registration, and one solution addresses paging amplification. For wider security context see [5G security architecture](5g-security-architecture.html) and [security for new services](security-for-new-services.html).

![A diagram of two identifier privacy approaches: a stored temporary identifier and a Bloom filter used in group paging. This is an original telcodex.io diagram.](images/aiot-data-storage-concept.svg "Identifier approaches and the stored data they depend on")

## Storing AIoT data in the repository

TS 29.506 is the stage 3 protocol definition for using the Nudr data repository service with AIoT data. The AIoT data management function uses it to read and write what the system must remember. The resources named in the summary include:

- the device profile data and a bundled variant for several devices;
- the application function authorisation data, with subscriptions to changes in it and individual subscription resources;
- an individual resource for temporary identifier information.

The specification also defines data types, a notification that tells a subscriber when authorisation data changes, error handling and feature negotiation, and an OpenAPI description. The general service style is described on [NF service APIs](nf-service-apis.html), and the function that uses the data is in [AIoT architecture](aiot-architecture.html).

## Why it matters

Stored profiles tell the system which devices exist, which applications may use them and which identifiers are valid. If those records are wrong or stolen, authorisation and privacy fail, so the data model and the security study are two sides of the same issue.

## In short

- The security study defines five key issues and 24 solutions for the second phase of ambient IoT.
- Autonomous devices create new privacy and paging risks that earlier mechanisms did not cover.
- TS 29.506 defines how device profiles and application authorisation data are stored.

## Where to look in the specifications

- TR 33.714: key issues, solutions per issue and conclusions.
- TS 29.506: resources, data model and notifications for AIoT data in the repository.
- TS 23.369: the architecture that uses the stored data.
