# AI and analytics

Artificial intelligence shows up in many places in 3GPP work: in the radio, in the core's analytics, in the application enablement layer, in network management and in the 6G use case study as services the network might offer. This section separates those places so you can see which parts are specified for 5G today and which are study-level ideas for 6G.

> **Status:** A mix. Analytics in the 5G core (TS 23.288), AI/ML enablement for applications (TS 23.482, TS 23.436) and AI/ML management (TS 28.105) are Release 20 specifications. The core, application and management studies are informative. The 6G AI ideas come from TR 22.870 and TR 38.914 and are study requirements, not designs.

![A strip showing the learning path stage that contains the AI and analytics section. This is an original telcodex.io diagram.](images/path-ai.svg "Where AI and analytics sit in the learning path")

## Where AI appears

- In the radio, where the radio study lists AI for the network and the network for AI as requirement areas, and a mobility study looks at AI-assisted handover. See [LTM and mobility](ltm-and-mobility.html) and [KPIs and targets](6g-kpis-and-targets.html).
- In the core, through analytics services ([NWDAF](glossary.html#g-nwdaf)) that collect data and produce predictions. See [NWDAF and analytics](nwdaf-network-analytics.html).
- In the application layer, through an enablement service for training and inference at the edge of the network. See [AI/ML enablement layer](aiml-enablement-layer.html).
- In management, through lifecycle control of models and use of analytics for automation. See [AI/ML management](ai-ml-management.html).
- In services, where the use case study imagines AI services, agents and assistants. See [6G AI agents and services](6g-ai-agents-and-services.html).

![Five places where AI appears: radio, core, application layer, management and services. This is an original telcodex.io diagram.](images/ai-where-it-appears.svg "Where AI appears in the system")

## What "AI-native" adds

Today AI is mostly an add-on to specific functions. The [AI-native](glossary.html#g-ai-native) idea is explained on the [AI-native 6G](ai-native-6g.html) page, which explains how the studies use the term and what they ask of a future design. The key distinction is between AI that supports the network, and the network providing AI as a service to subscribers and third parties.

## A shared vocabulary

The use case study defines an AI service as training, management or inference that the system offers to subscribers or to applications they have authorised, and an AI agent as an automated entity pursuing a goal on behalf of another entity. A Network Digital Twin is a virtual replica of part of a network used for emulation or simulation (see [network digital twin](network-digital-twin.html)). [Intent](glossary.html#g-intent) expresses expectations without saying how to meet them (see [intent management](intent-management.html)). A [Network Digital Twin](glossary.html#g-network-digital-twin-ndt) is covered on its own page. Terms are in the [glossary](glossary.html).

## Data and trust

AI needs data. The studies repeatedly stress that the operator keeps control of data collection and that user consent and privacy requirements still apply. TR 23.700-04, for example, assumes the operator has full control over collection and full visibility of what is reported. Security for AI-related key issues is covered in [security for new services](security-for-new-services.html).

## How the section is organised

Start with [AI-native 6G](ai-native-6g.html), then follow the core, application and management pages in that order. The last page, on services and agents, reads best after [intent management](intent-management.html). To see how AI-driven automation closes loops, continue to [closed loops, SON and analytics](closed-loops-sons-and-analytics.html).

## In short

- AI in 3GPP means analytics in the core, enablement at the application layer, lifecycle management and radio studies.
- 6G adds study-level ideas about AI services and agents offered by the network.
- Operator control of data and privacy are recurring conditions.

## Where to look in the specifications

- TR 22.870 - AI service, agent and IMS AI requirements.
- TR 38.914 - AI-related radio requirements and KPI.
- TS 23.288, TS 23.482, TS 23.436 and TS 28.105 - analytics, enablement and management.
