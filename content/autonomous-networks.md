# Autonomous networks

An autonomous network is one that observes itself, decides and acts with little or no human involvement. 3GPP does not define a single "autonomous network" feature. Instead it has building blocks that together make operation more automatic: closed control loops, self-organising functions, data analytics, intent and digital twins. This page lists them and notes what the 6G study asks for.

> **Status:** Normative baseline for the building blocks (TS 28.567, 28.104, 28.313, 28.312, 28.561, all Release 20) and study-level for the 6G requirement. An earlier version of this page described a numbered scale of autonomy levels and a zero-touch idea. Neither appears in the supplied sources and they have been removed.

## The building blocks

- A [closed control loop](glossary.html#g-closed-control-loop) monitors, analyses, decides and executes without a person in the middle. It is defined as a management function that operates without intervention other than possible initial configuration (TS 28.567).
- [Self-organising network](glossary.html#g-son) functions handle tasks such as setting up a new radio node, optimising random access, mobility robustness, neighbour relations, cell identity and load balancing (TS 28.313).
- Management data analytics ([MDA](glossary.html#g-mda)) provides analysis that feeds decisions (TS 28.104).
- Intent lets a human state goals instead of steps (TS 28.312).
- A network digital twin lets changes be tested without touching the live network (TS 28.561).

![Five building blocks around a loop: analytics, intent, loops, SON and digital twin. This is an original telcodex.io diagram.](images/autonomy-building-blocks.svg "Building blocks of automation")

## How they combine

A typical flow uses several blocks at once. An intent sets the goal. Analytics provides the picture of current conditions. A loop decides on an action and applies it. A digital twin may check the action first. SON functions are a ready-made set of loops for the radio network. The loop's steps are described in [closed loops, SON and analytics](closed-loops-sons-and-analytics.html), the twin in [network digital twin](network-digital-twin.html) and the intent model in [intent-driven management](intent-management.html).

![A control loop with monitor, analyse, decide and execute stages and a side path to a digital twin. This is an original telcodex.io diagram.](images/control-loop-concept.svg "A control loop in outline")

## What the 6G study says

The use case study TR 22.870 includes autonomous operation among its consolidated requirements. It asks for network management with autonomous capability, for example AI-enabled, including management of legacy parts, and lists resilience aspects such as autonomous detection and recovery. It also lists digital twin requirements, including supporting autonomous networks and validating AI/ML models, and operational data collection. These are potential requirements. They do not describe how autonomy would be achieved. See [6G architecture requirements](6g-architecture-requirements.html).

## Limits and open points

The supplied sources do not define degrees of automation, and they do not say when human approval is needed beyond individual loop escalation features (TS 28.567 has decision escalation as one of its topics). The AI side of automation, such as model lifecycle, is in [AI/ML management](ai-ml-management.html), and the radio-specific AI study is in [LTM and mobility](ltm-and-mobility.html). To see where analytics sit in the bigger picture, go to [AI and analytics](ai-and-analytics.html).

## Why it matters

Networks grow more complex as more services, slices and access types are added. Automation reduces manual work and speeds up reaction, but it also needs trustworthy data, clear goals and safeguards. Several specifications address these: conflict management between loops, escalation of decisions and access control for management services ([provisioning, slices and onboarding](provisioning-slices-onboarding.html)).

## In short

- 3GPP offers automation building blocks rather than a single autonomous network feature.
- Loops, SON, analytics, intent and digital twins can be combined.
- The 6G study asks for autonomous OAM and recovery as potential requirements.

## Where to look in the specifications

- TS 28.567 - management aspects of closed control loops.
- TS 28.313 - self-organising networks for 5G.
- TS 28.104, TS 28.312 and TS 28.561 - analytics, intent and digital twin.
- TR 22.870 - autonomous operation requirements.
