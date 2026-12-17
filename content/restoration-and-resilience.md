# Restoration and resilience

Networks fail: a gateway restarts, a link drops, a site loses power. This page looks at two things: the restoration procedures that the 5G system already specifies, and the resilience requirements the 6G use case study lists. The first is normative baseline, the second is study level.

> **Status:** Restoration procedures in TS 23.527 are normative Release 20 text. The 6G resilience items come from TR 22.870 and are potential requirements. The supplied summary of TS 23.527 lists features and a few mechanisms; it does not reproduce full procedures.

## Restoration in the 5G system

TS 23.527 defines how the system detects failures and recovers across several interfaces and functions. Its feature list covers the link between session management and user plane functions, the user plane tunnels between the radio and the core, the service-based interfaces, the public warning system, multicast and broadcast services and network timing synchronisation. It also covers restart handling for user plane and session functions, tunnel context management, partial failure handling and service recovery with reselection of function instances.

![Four steps of restoration on the control and user plane link. This is an original telcodex.io diagram titled Restoration on the N4 link.](images/restoration-n4-concept.svg "Restoration on the N4 link")

## How failures are noticed

The main detection mechanism for the link between the session and user plane functions is a heartbeat, a request-and-response exchange that reveals when the peer is gone or has restarted. For user plane tunnels, path monitoring takes a similar role. For service-based interfaces, the system relies on discovery and reselection so that a caller can reach another instance. For partial failures, grouping identifiers let the network tell which sessions were affected without treating the whole node as lost.

![Four boxes: heartbeat, path monitoring, service reselection and partial failure handling.](images/failure-detection-concept.svg "Ways failures are noticed")

The functions involved, such as the [SMF](glossary.html#g-smf), the [UPF](glossary.html#g-upf) and the [AMF](glossary.html#g-amf), are described on the [5G system architecture](5g-system-architecture.html) page, and the sessions on [5G procedures](5g-procedures.html). The warning system uses the same restoration thinking, as it must keep working in emergencies; see the baseline in [service requirements](service-requirements-baseline.html).

## What the 6G study asks for

The use case study consolidates ten resilience requirements. They ask the system to limit degradation under abnormal user-path conditions, to let operators exchange information so regulated services like emergency calls and warnings survive a power outage, to provision services on demand for urgent events and to roll them back within hours, and to simplify the network to cut signalling and set-up time. They also ask for minimal disruption in disasters including multi-network cases, less signalling after recovery, longer operation during power shortage, spectrum scanning to support temporary first-responder networks, and autonomous detection, isolation and recovery.

![Six boxes for resilience requirement themes. This is an original telcodex.io diagram titled Resilience requirement themes.](images/resilience-requirements.svg "Resilience requirement themes from the use case study")

The radio study adds resilience at the radio level: continued operation or fast restoration after disruption, and the ability to connect uncovered areas through complementary infrastructure. It also asks that non-terrestrial operation work without a satellite positioning system in idle and connected states, which is picked up on the [satellite pages](ntn-3gpp.html).

## Linking baseline and requirements

The baseline shows mechanisms that already exist: heartbeat, path monitoring, group-based recovery. The study shows goals that go beyond them, such as autonomous recovery and on-demand provisioning. The jump between the two is where management automation enters; see [autonomous networks](autonomous-networks.html). For architecture-level context, read [6G architecture requirements](6g-architecture-requirements.html).

## In short

- TS 23.527 specifies restoration for N4, user plane tunnels, service-based interfaces, warnings, multicast and timing.
- Detection relies on heartbeats, path monitoring, reselection and group identifiers.
- The 6G study lists ten resilience requirements, all potential.

## Where to look in the specifications

- TS 23.527 clauses 4 onward - restoration procedures by interface.
- TR 22.870 clause 14.1.1.3 - consolidated resilience requirements.
- TR 38.914 clauses 5.1.19 and 5.3.5 - resilience in the radio study.
