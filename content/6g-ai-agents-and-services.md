# 6G AI agents and services

The most forward-looking AI content in the supplied set is in the use case study TR 22.870. Its AI clause imagines services that the network offers: AI model services, computing services, agents that act on a user's behalf, and AI features inside voice and messaging. This page lays out what the study lists, in plain words, and what it deliberately leaves open.

> **Status:** Study and stage 1 requirements. TR 22.870 (version 20.0.0) lists "potential" requirements, and states that mentioning an AI agent does not imply an architecture. IMS-related AI wording also appears in Release 21 stage 1 texts (TS 22.228 and TS 22.173), and the study leaves open whether IMS takes part until the normative stage. Nothing here is a specification of behaviour.

## Defined terms

The study defines these terms in its terminology clause:

- A 6G AI service is a service the network offers to subscribers, or to applications they have authorised.
- A 6G computing service uses computing resources in a service hosting environment.
- The service hosting environment is operator-controlled and hosts services.
- An [AI agent](glossary.html#g-ai-agent) is an automated entity that works toward a goal for someone else.
- An [intent](glossary.html#g-intent) states expectations and constraints without saying how to meet them.

![An agent, an AI service and a computing service connected through a hosting environment. This is an original telcodex.io diagram.](images/ai-service-agent-concept.svg "AI services, computing services and agents")

## Network AI agents

The consolidated requirements for a network AI agent come as a table of 13 items. In plain terms, a subscriber or an approved outside party can hand the agent an intent. The agent has to know who is asking, tie the request to a subscription, and turn it into concrete services and performance needs. It then judges whether the request can be met and talks it over with the user. Further items ask the agent to deliver service for a chosen time and place, call on outside capabilities, watch how the service performs, adapt it, recover it after degradation and tell devices when the service is available. See [intent management](intent-management.html) for the existing management-side intent model, and the [Network Digital Twin](glossary.html#g-network-digital-twin-ndt) entry for the twin idea.

![A flow where an intent is sent, authorised, translated, checked for feasibility and negotiated. This is an original telcodex.io diagram.](images/intent-negotiation-flow.svg "Intent negotiation in outline")

## Third-party AI agents and AI traffic

Ten requirements cover agents that belong to outside parties. An agent's application details can be recorded and changed, and the agent can be linked to subscribers for a long or short time. One network or device may host several such applications. The agents may ask for network services, must be authenticated, can receive network information that helps joint tasks, and need ways to find and talk to each other, including with mixed media data. Resources, such as a slice, can be assigned to a group of agents, and the groups need coordination inside and between them. The study also covers AI model services and AI traffic. Charging for AI traffic is part of the charging requirements; see [charging for new services](charging-for-new-services.html).

## AI in IMS services

A group of 15 requirements concerns AI services built on IMS. An assistant can live in the operator network and be tailored to each user, and assistants may interact with one another. During a session an assistant could use network capabilities such as messaging, voice, quality changes or sensing, or reach outside capabilities. Other items cover the safe handling of personal data, a way to register and find AI services, answering calls for an unavailable user with tailored replies and a summary afterwards, and improving audio and video for people with disabilities, including in emergency communication. See [IMS, voice and messaging](ims-voice-messaging.html).

![Examples of AI features in IMS: assistant, call answering and accessibility support. This is an original telcodex.io diagram.](images/ims-ai-services.svg "Examples of AI services in IMS")

## What is not decided

The study says nothing about how an AI agent is built, which protocols it uses or where it runs. It also does not set dates. For the bigger picture see [AI and analytics](ai-and-analytics.html) and [AI-native 6G](ai-native-6g.html), and for the whole use case study see [6G usage scenarios](6g-usage-scenarios.html).

## In short

- TR 22.870 defines AI services, computing services and AI agents and lists requirements for each.
- Network AI agents focus on intents, third-party agents on registration, discovery and cooperation.
- IMS AI services are listed as use cases whose IMS involvement is still open.

## Where to look in the specifications

- TR 22.870 - the AI clause, definitions and the consolidated requirement tables.
- TS 22.228 and TS 22.173 - Release 21 IMS stage 1 texts with AI wording.
