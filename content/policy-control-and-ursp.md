# Policy control and URSP

Policy is how an operator tells the network and the device how to treat traffic: which session to use, which quality to give, when to limit and when to report. In the 5G system the policy function is central to this. This page explains the roles, how 5G policy differs from the 4G framework it replaced, and how the device learns its route selection rules.

> **Status:** Normative baseline. TS 23.503 is Release 20 (version 20.3.0 in the supplied set) and is a very large text, so this page describes families of decisions, not every rule. The title of TS 24.368 was not captured in its summary, and the page says so where it matters.

## The policy function and who it talks to

The [PCF](glossary.html#g-pcf) provides three kinds of policy according to TS 23.503. Access and mobility policy goes to the [AMF](glossary.html#g-amf). Session policy and charging control, including rules, quality of service, gating, usage monitoring and traffic steering, goes to the [SMF](glossary.html#g-smf). UE policy, including the route selection rules, goes to the device. The PCF also works with the user data repository, the charging function, the exposure function, the analytics function and applications.

![Three policy outputs from the policy function to the access function, the session function and the device. This is an original telcodex.io diagram.](images/policy-pcf-roles.svg "What the policy function decides and for whom")

## Decisions that use outside information

TS 23.503 lists several ways the policy function can base its choices on more than the subscription:

- Network analytics: results from the [NWDAF](glossary.html#g-nwdaf) can influence the decision. See [NWDAF and analytics](nwdaf-network-analytics.html).
- Spending limits: counters kept by the charging function can tighten or relax what is allowed. See [NF service APIs](nf-service-apis.html).
- Awareness of whether the device actually applied a route selection rule, through reporting of rule enforcement.
- Energy consumption information, which links policy to the energy work in [energy saving architecture](energy-saving-architecture.html).

## Rules for sessions

For each session the policy function creates [PCC](glossary.html#g-pcc) rules, which tie a traffic description to a quality and charging treatment. The binding mechanism connects a rule to a session and a quality flow. Other features in the specification include event reporting, redirection, resource sharing between application sessions, traffic steering, and support for emergency, priority and mission critical services. Background data transfer negotiation lets an application plan a transfer and agree a quality in advance.

## URSP: the device's routing table

The UE route selection policy, [URSP](glossary.html#g-ursp), is a set of rules in the device. Each rule has a traffic descriptor, such as an application or destination, and a list of route choices, such as a data network, a slice or an access type. When an application starts traffic, the device picks the matching rule and then an existing or new session that fits. TS 24.526 defines how these policies are delivered and encoded, and the same specification covers access network discovery and selection policy and what happens when rules are unknown or unexpected. Reporting of URSP rule enforcement lets the network learn which rule the device used. [Network slicing](network-slicing.html) shows why this matters for slice selection.

![A device matching an application to a rule and then choosing a session or slice. This is an original telcodex.io diagram.](images/ursp-rule-concept.svg "How a URSP rule picks a route")

## Interworking with 4G policy

TS 23.203 describes the policy and charging control architecture for the 4G packet system and fixed broadband. It uses a different set of entities and reference points, including a spending limit interface and application detection control. In 5G the roles are folded into the PCF and the session side. See [EPC and 4G baseline](epc-4g-baseline.html) for the legacy view. TS 24.526 also explains precedence between URSP and older selection rules when both exist.

![A side by side comparison of how policy roles map from the 4G framework to the 5G framework. This is an original telcodex.io diagram.](images/pcc-4g-vs-5g.svg "Policy roles in 4G and 5G")

## Device configuration objects

TS 24.368 defines a management object for NAS configuration on the device, covering items such as signalling priority, attach behaviour, periodic network search and retry behaviour. The supplied summary did not capture the specification's full title, and it lists many configuration items by name only.

## In short

- The PCF issues access, session and device policy; URSP is the device's route selection table.
- Analytics, spending limits and energy information can influence decisions.
- 4G used a different policy architecture whose roles 5G merges into the PCF.

## Where to look in the specifications

- TS 23.503 - policy and charging control framework for the 5G system.
- TS 24.526 - UE policy including URSP and access network selection policy.
- TS 23.203 - the 4G policy and charging control architecture.
- TS 24.368 - NAS configuration management object.
