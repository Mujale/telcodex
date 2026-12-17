# Intent-driven management

An [intent](glossary.html#g-intent) describes what someone wants from the network, such as an outcome or a limit, without saying how to achieve it. Intent-driven management lets the management system translate that statement into actions and keep checking that the goal is met. This page explains the idea, the structure of an intent, the lifecycle and a phase 4 study.

> **Status:** TS 28.312 (version 20.1.0) is normative. Its summary notes that large attribute tables and examples were sampled, so field-level detail is not covered here. TR 28.881 (version 20.0.0) is a study. An external industry model is referenced in the specification; this page does not name it.

## The concept

TS 28.312 describes intents by the role of the user: someone who owns a business relationship with the network, a person operating the network and a function inside it. An intent states expectations, targets and a context for particular managed objects. A management service that handles intents is called an intent-driven management service. It must understand the intent, check it can be met, take the steps and report back. See [management](management.html) for the wider framework.

![An intent being created, translated into actions, executed and reported on in a continuous loop. This is an original telcodex.io diagram.](images/intent-lifecycle.svg "The intent lifecycle in outline")

## What an intent contains

The content model has four main parts: an expectation, which says what outcome is wanted; targets, which give measurable values to reach; objects, which say what the expectation applies to; and a context, which describes the situation the intent holds in. Intents are handled by a function that can decompose them into smaller intents, pass some to other handlers and keep traceability from each part back to the original.

![An intent with expectation, targets, objects and context, and its decomposition into smaller intents. This is an original telcodex.io diagram.](images/intent-structure.svg "The parts of an intent")

## Handling an intent

The specification defines functionality around the intent:

- querying what an intent handler can do,
- reporting on how the intent is going,
- checking whether it is feasible,
- detecting and resolving conflicts between intents,
- exploring options before committing,
- degrading gracefully by following the preferences stated in the expectation,
- negotiating fulfilment,
- and moving through handling states from creation to removal.

Intents relate to the [closed control loop](glossary.html#g-closed-control-loop), since fulfilment often runs as a loop that monitors and adjusts; see [closed loops, SON and analytics](closed-loops-sons-and-analytics.html). They also relate to rules and policies, but an intent states goals, whereas a policy states what to do under conditions.

## Phase 4 study

TR 28.881 studies enhancements for the fifth generation advanced system. Topics include radio service intent enhancements (reliability, civic area and assurance duration), radio network intent enhancements such as feature context and transient overload, decomposition assistance and reporting, traceability, invariant guidance, interpretation assistance information, enhanced exploration, guarantee requirements, handling capability configuration and discovery, feasibility check with recommendations, state transitions, interaction with AI/ML management and with the digital twin, natural language translation, and core network service intent. Two topics, service protection intent and an intent handling function at a managed element, have no solution in the study.

![Pieces of the intent handling process: express, translate, decompose, negotiate and monitor. This is an original telcodex.io diagram.](images/intent-decomposition.svg "Intent decomposition")

## Intent in the 6G use case study

TR 22.870 lists intent-based service provisioning from subscribers and authorised third parties as a requirement for network [AI agents](glossary.html#g-ai-agent). This is a stage 1 potential requirement; see [6G AI agents and services](6g-ai-agents-and-services.html). A [network digital twin](network-digital-twin.html) can help check an intent before it is applied.

## In short

- An intent states goals and limits, not steps.
- Its content model has expectation, targets, objects and context.
- A phase 4 study explores richer intents, but remains informative.

## Where to look in the specifications

- TS 28.312 - intent-driven management services.
- TR 28.881 - study on intent-driven management, phase 4.
- TR 22.870 - intent in the AI agent requirements.
