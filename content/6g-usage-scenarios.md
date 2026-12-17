# 6G usage scenarios and use cases

The 6G use case study, TR 22.870, is a long catalogue of things a 6G system might be asked to do. This page gives you the shape of it: the six scenarios, how many use cases fall in each cluster, the new terms the study defines, and how the individual cases are boiled down into consolidated requirements.

> **Status:** Study level, stage 1. The requirements are potential requirements. Many performance values in the study are still in brackets, which means not yet agreed. The supplied summary of this report covers some clauses in full and others by heading only, and this page says so where it matters.

## Six scenarios, many use cases

The scenarios mirror those introduced on [What is 6G?](what-is-6g.html). The study then groups its use cases into clusters. AI has the most, with 62 cases. Industry and verticals has 30, [integrated sensing and communication](glossary.html#g-isac) has 27, ubiquitous connectivity has 21 and immersive communication has 19. Massive communication has only 3 and a handful of other cases cover computing, information services and disaster spectrum scanning. Separately, a chapter on system and operational aspects covers migration, security, resilience, energy and network simplification.

![A bar chart of use case counts per cluster, with AI the largest. This is an original telcodex.io diagram titled Use cases per cluster.](images/use-case-clusters-bars.svg "Use cases per cluster, as stated in the layout of the study")

![Six scenario boxes, each with the 5G scenario it extends or the new emphasis it brings.](images/usage-scenarios-map.svg "Usage scenarios and the 5G ideas they extend")

## New vocabulary

The study defines terms that recur through the 6G pages. A 6G AI Service is training, model management or inference that the network offers to subscribers or to applications they have authorised. A 6G Computing Service uses computing resources in a Service Hosting Environment that the operator fully controls. 6G System Data is data generated or collected by the system itself, separate from user traffic. An AI Agent is an automated entity pursuing a goal for someone else, an Intent is a statement of goals without the method, and a [Network Digital Twin](glossary.html#g-network-digital-twin-ndt) is a virtual replica of part of a network used for emulation. Network Federation means separate 6G networks sharing resources while staying autonomous.

![Eight defined terms from the study in plain words. This is an original telcodex.io diagram titled Terms the study defines.](images/key-6g-terms.svg "Terms the study defines")

The [glossary](glossary.html#g-intent-driven-management) explains intent-driven operation, and the [AI pages](ai-and-analytics.html) pick up agents and AI services.

## From use cases to consolidated requirements

With roughly 470 per-use-case requirements, the study merges them into consolidated potential requirements grouped by theme. Examples include:

- **Legacy and interworking:** keep 5G services, mobility with the 5G core and the 4G core, access over non-3GPP networks.
- **Security and privacy:** resistance to quantum-computer attacks, the ability to swap cryptographic algorithms, detecting fake base stations, privacy of identities and 6G System Data.
- **Resilience:** operation during power outages, on-demand provisioning for urgent events, autonomous recovery.
- **Energy:** carbon-aware service options and UE energy saving.
- **Data and charging:** exposure of 6G System Data without personal identifiers, and charging for AI traffic and combined services.
- **AI:** a network AI agent that turns intents into services, hosting of third-party AI applications, AI traffic characteristics.
- **Sensing, connectivity, immersive, massive, vertical:** the scenario-specific requirements covered on later pages such as [sensing](isac.html), [satellite](ntn-3gpp.html), [media and XR](media-and-xr.html) and [verticals](verticals.html).

## Performance requirements

The study also has a consolidated performance chapter for AI, sensing, ubiquitous connectivity, immersive and other cases. Its tables hold sample values such as burst sizes and latencies for AI services, and most are still bracketed. The supplied summary read only table captions, headers and sample rows, so detailed numbers are not reproduced here. For radio-side KPIs that are firmer, see [KPIs and targets](6g-kpis-and-targets.html).

## How to read the study with care

The study notes that mentioning an AI Agent does not imply an architecture, and that questions such as whether IMS is involved will be settled in a later normative phase. Wording like "subject to subscriber permission" replaces the word consent, and regulatory conditions are handled with a separate phrase. When you use this report, quote the cluster or theme and the word "potential".

## In short

- Six scenarios, with AI (62 cases) and industry (30) the largest clusters.
- New terms such as 6G AI Service and 6G System Data recur across the site.
- Requirements are potential and many numbers are bracketed.

## Where to look in the specifications

- TR 22.870 clause 3.1 - key definitions.
- TR 22.870 clause 4 - overview, scenarios and document layout.
- TR 22.870 clause 14 - consolidated potential requirements, including performance in 14.2.
- TR 22.870 clause 15 - conclusions and recommendations.
