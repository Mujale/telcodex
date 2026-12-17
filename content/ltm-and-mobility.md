# LTM and mobility enhancements

Moving between cells quickly and without interruption is a standing goal for every generation, and the radio study asks for zero interruption between transmission points of one base station. This page looks at the mobility tools that already appear in the 5G radio resource management requirements, and at a Release 20 study on using AI and machine learning to improve mobility.

> **Status:** Normative baseline for the tools in TS 38.133 (Release 20), and study level for TR 38.745 (Release 20, version 20.0.0, March 2026). The study report is short, and the summary of the radio resource management text lists the tools by name only, so detail is limited.

## Mobility tools in the RRM tests

The radio resource management specification, TS 38.133, includes requirements and test cases for several mobility approaches. A conditional handover is prepared in advance and executed when a condition set by the network is met. A conditional change of the secondary cell group applies the same idea in dual connectivity. Lower-layer triggered mobility, or LTM, lets the network switch the serving cell or secondary cell using layer 1 or layer 2 signalling, so that candidate cells are configured ahead of time. A dual active protocol stack handover keeps the source link while the device connects to the target. Redirection points the device to another frequency. All of these sit in the connected-state mobility chapter of [radio resource management](nr-rrm.html).

![Five boxes naming the mobility tools in the RRM tests. This is an original telcodex.io diagram titled Mobility tools in the RRM tests.](images/handover-types-compare.svg "Mobility tools in the RRM tests")

## How LTM works in outline

The sequence is intentionally simple. The device reports measurements on candidate cells. The network prepares one or more of them ahead of time, so that their configuration is already known. When conditions call for it, a lower-layer signal triggers the switch, and the device continues on the new cell. Because preparation is done before the switch, the interruption can be short. The supplied summaries give the idea and the testing references but not the signalling.

![Four steps of lower-layer triggered mobility. This is an original telcodex.io diagram titled Lower-layer triggered mobility.](images/ltm-concept-flow.svg "Lower-layer triggered mobility, concept only")

## AI and machine learning for mobility

TR 38.745 studies AI/ML use cases for the radio access network. The first is a multi-hop UE trajectory. Earlier releases predict the next cell; this study extends it to a chronological list of cells where the device is expected to connect, with the expected stay in each, plus a measured version of the same list. The second and third are AI-assisted LTM within one central unit and across central units. Training can be done in the management system or in the base station, and inference in the base station or the central unit, with input from device measurements, neighbouring nodes and the local node. The predicted trajectory is passed to target nodes over the inter-node interface. The study ends with conclusions and recommendations for the normative phase, which the supplied summary does not detail.

## Why it matters for 6G

The radio study lists "AI for network" as a requirement and asks for efficient mobility management with fast network-based seamless mobility. The mobility use cases here are one concrete example of what that might look like. See [KPIs and targets](6g-kpis-and-targets.html) for the mobility KPIs and [AI/ML enablement](aiml-enablement-layer.html) for the wider framework. The [AI-native 6G page](ai-native-6g.html) puts these ideas in context.

## Terms and related pages

The [gNB](glossary.html#g-gnb) hosts the central unit and distributed unit, see [CU / DU](glossary.html#g-cu-du). For terms such as [LTM](glossary.html#g-ltm) in the glossary, use the entries linked here. The general list of capabilities across the radio specifications is on [radio feature families](nr-radio-feature-families.html).

## In short

- Conditional handover, conditional secondary cell change, LTM, dual active protocol stack handover and redirection appear in the RRM requirements.
- TR 38.745 studies multi-hop trajectory prediction and AI-assisted LTM, with conclusions for normative work.
- Detail is limited because the supplied summaries are short.

## Where to look in the specifications

- TS 38.133 clause 6 - connected state mobility and L1/L2 triggered mobility.
- TR 38.745 clauses 4 and 5 - use cases, conclusions and recommendations.
