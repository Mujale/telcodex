# ISAC explained

This is the five-minute version of integrated sensing and communication. If you only want to know what the idea is, how it works in a network and why anyone cares, read this page and stop. If you want the full requirements and architecture, the [ISAC hub](isac.html) lists the deeper pages.

> **Status:** The service requirements (TS 22.137, stamped Release 21) and the architecture (TS 23.137, Release 20) are normative texts. The first architecture covers only gNB-based sensing of aerial objects. The supplied sources do not give a deployment date for any of it.

## The idea

A radio signal that leaves an antenna does not stop at the receiver. It bounces off buildings, vehicles, people and drones. A network that listens to those echoes can estimate where things are, how fast they move and, in some cases, what shape they have. [ISAC](glossary.html#g-isac) is the name for doing this with the same kind of radios that carry data, rather than with a separate radar. In the requirements document the object being sensed does not need to be a subscriber.

![Three ways of arranging the sending and receiving nodes: one node doing both, two separate nodes and several nodes together. This is an original telcodex.io diagram.](images/sensing-modes.svg "Monostatic, bistatic and multistatic sensing")

## Three arrangements

The requirements describe how the transmitter and receiver may be arranged:

- **[Monostatic](glossary.html#g-monostatic).** The same node sends the signal and receives the echo.
- **[Bistatic](glossary.html#g-bistatic).** One node sends and a different node receives.
- **[Multistatic](glossary.html#g-multistatic).** Several transmitters or receivers cooperate, which gives several views of the same object.

The transmitter and receiver can be a radio node or a device, and the requirements allow them to be at the same place or apart.

## What the network does

![A simple flow from an application request through the network to a sensing radio node and back as a result. This is an original telcodex.io diagram.](images/isac-how-it-works.svg "From request to result")

1. An application asks the network for sensing in an area for a period of time. It may state accuracy targets.
2. A new core function, the [sensing function](glossary.html#g-senf) (SenF), checks that the request is allowed.
3. The sensing function picks one or more gNBs that will take part as sensing entities.
4. Those gNBs gather sensing data and send it to the sensing function.
5. The sensing function processes the data into a result, for example the position and speed of a drone, and delivers it once, at intervals, or when an event occurs, such as an object entering an area.

The detailed procedure and the interfaces are on [ISAC architecture](isac-architecture.html).

## What can be sensed

The requirements define KPIs and seven service categories grouped into object detection and tracking, environment monitoring and motion monitoring. Examples named in the source include detecting people, animals, drones and vehicles, rainfall and flooding monitoring, human activity and hand gestures. The target figures differ by category, and they are explained on [ISAC service requirements](isac-service-requirements.html).

## What is limited today

The first architecture handles only aerial objects, only 3GPP access and only [gNB](glossary.html#g-gnb)-based sensing. Several details, such as the interface to the gNB, are marked as still to be aligned with the radio working groups in the supplied text. Questions about privacy, active attacks and unauthorised listening are studied separately on [security, privacy and charging for sensing](isac-security-privacy-charging.html).

## Why it matters for 6G

The 6G radio study lists sensing as a requirement area and the Release 21 requirements text states that sensing applies to 6G. The 6G study calls for a common sensing framework. See [6G usage scenarios](6g-usage-scenarios.html) for how it fits the wider scenario list.

## In short

- ISAC uses radio echoes to learn about objects while the network keeps carrying data.
- A sensing function in the core coordinates gNBs and delivers results to applications.
- Release 20 covers only aerial object detection and tracking by gNBs.

## Where to look in the specifications

- TS 22.137, clause 4: operation modes; clause 6: KPIs and categories.
- TS 23.137: the stage 2 description of the function and procedures.
- TR 38.914: sensing as a 6G requirement area.
