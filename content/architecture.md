# Network architecture

**Short answer:** No normative 6G system architecture exists yet in the 3GPP material behind this site. The normative baseline is the 5G system architecture and procedures (TS 23.501 and TS 23.502), and the 6G studies (TR 22.870 and TR 38.914) list architecture requirements such as simplification, interworking with 5G and 4G, and AI and data services. Those requirements are under study, not a design.

The supplied 3GPP material contains no 6G network architecture specification. What it does contain is the complete 5G system architecture that 6G starts from, the procedures that run on it, the 4G system it interworks with, and a list of architecture-related requirements from two 6G studies. This section walks through those four layers of evidence so you can tell what is defined from what is wished for.

> **Status:** Mixed. The 5G architecture and procedures (TS 23.501, TS 23.502) are normative baseline Release 20 texts. The 6G architecture content is limited to study requirements. Where a page says "the study lists" a feature, it is a requirement, not a design.

![Where the architecture section sits in the learning path. This is an original telcodex.io diagram titled Where this section fits in the learning path.](images/path-architecture.svg "You are in stage B: the system")

## A layered reading

A helpful mental model has five layers. At the top, applications and third parties reach network capabilities through exposure. Beneath that sit control functions for access, sessions, policy and subscriptions. The user plane (the [UPF](glossary.html#g-upf) role) forwards and anchors data. Access can be 3GPP radio, non-3GPP, wireline or satellite. Alongside all of them sit management, analytics and energy information. The picture is a teaching device, not an interface diagram.

![Five stacked layers from applications down to management and data. This is an original telcodex.io diagram titled A layered reading of the system.](images/architecture-layers.svg "A layered reading of the system")

## What the pages cover

- [The 5G system architecture](5g-system-architecture.html) describes the roles of the network functions, the access types, slicing, sharing and the many special services built on the service-based design.
- [5G procedures](5g-procedures.html) groups the end-to-end flows: registration, sessions, handover, interworking, exposure and policy.
- [5G core vs 6G core](5g-core-vs-6g-core.html) compares what exists with what the studies say they want.
- [6G architecture requirements](6g-architecture-requirements.html) gathers the requirements from the service and radio studies.
- [EPC and 4G baseline](epc-4g-baseline.html) explains the legacy system 5G and 6G must work with.
- [Restoration and resilience](restoration-and-resilience.html) covers failure detection and recovery.

## Why does 6G architecture start from 5G?

The service study assumes 6G keeps existing 5G services and wants mobility between the 6G and 5G cores, so reading the 5G baseline is part of reading 6G. It also makes it easier to see which 6G requirements are really new, for instance a network federation concept, an AI agent that receives intents, or a hosting environment for computing services. These ideas continue on the [core](core.html), [AI](ai-and-analytics.html) and [management](management.html) pages.

## Reading tips

Keep three terms in mind. The [service-based architecture](glossary.html#g-sba) lets functions offer services to each other. A [network function](glossary.html#g-nf) is a modular piece of that architecture. A reference point is a defined interface between two functions. The pages avoid reproducing interface diagrams, because those belong to the specifications; use the [spec lookup](spec-lookup.html) to open the right document.

## Where to go next

If you are new to the system, begin with the [5G system architecture](5g-system-architecture.html). If you already know the 5G core, jump to [6G architecture requirements](6g-architecture-requirements.html). For the radio side, go to [radio access](ran.html).

## In short

- No 6G architecture specification is in the supplied set; the 5G architecture is the baseline.
- Six pages cover the baseline, procedures, comparison, requirements, 4G and resilience.
- Study requirements are labelled as such throughout.

## Where to look in the specifications

- TS 23.501 - 5G system architecture, stage 2.
- TS 23.502 - 5G system procedures, stage 2.
- TR 22.870 clause 5.9 and TR 38.914 clause 5.2 - architecture-related 6G requirements.
