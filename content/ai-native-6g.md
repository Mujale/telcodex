# AI-native 6G

"[AI-native](glossary.html#g-ai-native)" is a popular description of 6G, but 3GPP documents use it with care. This page explains what the supplied specifications and studies actually say, how that differs from the AI already present in 5G and which parts remain open.

> **Status:** Study level. The AI requirements come from TR 22.870 (use case study) and TR 38.914 (radio study), both informative. The 5G analytics and enablement specifications are normative baseline. No AI-native architecture is defined in the supplied set. An earlier version of this page described waveform and architecture details that the sources do not contain; they have been removed.

## AI in 5G today

In the 5G core, analytics is a service. The analytics function ([NWDAF](glossary.html#g-nwdaf)) collects data from other functions and from management, produces statistics and predictions, and supplies them to consumers such as the policy function. Model provisioning and lifecycle are part of that service. See [NWDAF and analytics](nwdaf-network-analytics.html). At the application layer, an enablement service supports ML model retrieval, training (including [federated learning](glossary.html#g-federated-learning)) and inference ([AI/ML enablement layer](aiml-enablement-layer.html)). In management, a specification defines lifecycle control of AI/ML ([AI/ML management](ai-ml-management.html)). In the radio, studies cover AI for the air interface and for mobility. These are services and features added to a system that was designed without AI as a foundation.

## What the 6G studies ask for

The use case study groups many use cases under an AI usage scenario, and its consolidated requirements cover AI services offered by the network, network AI agents, third-party AI agents and IMS-based AI services. The radio study names two directions: AI used by the network to run itself, and the network designed to carry and support AI. It also lists an AI-related KPI area. These are targets and requirement areas, not design choices; read [6G KPIs and targets](6g-kpis-and-targets.html) and [6G AI agents and services](6g-ai-agents-and-services.html).

![A comparison of AI as an add-on in 5G and as a studied built-in capability for 6G. This is an original telcodex.io diagram.](images/ai-native-vs-5g-ai.svg "AI in 5G compared with the 6G study view")

## AI for the network and the network for AI

AI for the network covers things like radio optimisation, mobility and automation: the network uses models to operate better. The network for AI means connectivity and compute designed so that AI workloads, such as training, inference or agent traffic, can be carried and charged for. The use case study talks about AI traffic and its charging, and about a hosting environment controlled by the operator for computing services.

![Two directions: AI improving the network, and the network supporting AI workloads. This is an original telcodex.io diagram.](images/ai-for-network-network-for-ai.svg "AI for the network and the network for AI")

## What stays open

The supplied set does not say where models should run, how many layers of intelligence a 6G system has, or which learning methods will be used. TR 38.745 on AI-assisted mobility reaches conclusions and recommendations for mobility only; see [LTM and mobility](ltm-and-mobility.html). The use case study explicitly notes that mentioning an AI agent does not imply an architecture. The core study in TR 23.700-04 treats user-plane data collection and analytics as key issues with alternative solutions and interim agreements.

## Data, control and privacy

Every AI study in the set assumes some form of operator control. The core study expects full operator control of data collection and no roaming support in that release. The use case study asks for data collection under privacy requirements. Related security work is in [security for new services](security-for-new-services.html), and operator-level control loops are in [autonomous networks](autonomous-networks.html).

## How to read the claims

When you read "AI-native 6G" elsewhere, check three things: is it a requirement area from the use case study, a study conclusion from a technical report, or a normative feature in a Release 20 specification? This site labels each one. See [standardization work](standardization.html) for how studies become specifications.

## In short

- 5G AI is a set of services added to a system; 6G studies ask for AI as services and as a design consideration.
- Two directions: AI for the network, the network for AI.
- No AI-native architecture exists in the supplied specifications.

## Where to look in the specifications

- TR 22.870 - AI usage scenario and consolidated requirements.
- TR 38.914 - AI-related requirements and KPI areas in the radio study.
- TR 38.745 - AI-assisted mobility study.
- TR 23.700-04 - core network AI/ML study, phase 2.
