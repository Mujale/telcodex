# 5G core vs 6G core

**Short answer:** The 5G core is normative and service-based (TS 23.501 and TS 23.502), while the 6G core has no published design yet, only study-level requirements in TR 22.870 and TR 38.914. Many of those requirements extend 5G features such as slicing, exposure, edge computing and analytics. AI agents, network federation and a hosted computing service are new in emphasis.

A common question is how the 6G core will differ from the 5G core. The supplied 3GPP material cannot answer that directly, because it contains no 6G core design. What it can do is show what the 5G core already provides and which requirements the 6G studies put on a future core. This page sets the two side by side and keeps the difference between fact and requirement visible.

> **Status:** Comparison. The 5G side is normative baseline (TS 23.501, TS 23.502). The 6G side is study-level requirements from TR 22.870 and TR 38.914. No 6G core architecture, interface list or function list is present in the supplied set.

## What is the 5G core?

The 5G core is built from network functions that offer services to each other through a common service-based framework, with control and user plane separated. The [AMF](glossary.html#g-amf) handles access and mobility, the [SMF](glossary.html#g-smf) handles sessions, the [UPF](glossary.html#g-upf) carries user data and the [NWDAF](glossary.html#g-nwdaf) supplies analytics. Detail is on the [5G system architecture](5g-system-architecture.html) page.

## What do the 6G studies ask of a 6G core?

The service study lists several themes that a 6G core would need to address:

- **Simplification:** fewer signalling steps and faster set-up or rollback of services.
- **Flexible routing:** traffic routed efficiently across several 6G core networks of one operator.
- **Service awareness:** adapting to the characteristics of applications and their traffic.
- **Federation:** separate networks that cooperate while staying autonomous.
- **Data, AI and computing as services:** exposure of 6G System Data, AI services, AI agents and a computing service hosted in an operator-controlled environment.
- **Local area networks:** 6G local area networks and localised services with their own authentication.
- **Interworking:** mobility with the 5G core and the 4G core, access via non-3GPP networks.
- **Autonomous management:** AI-enabled operations supported by network digital twins.

![Four pairs of boxes comparing 5G core features with 6G study requirements. This is an original telcodex.io diagram titled Side by side.](images/core-5g-vs-6g-requirements.svg "5G core features next to the requirements named in the 6G studies")

## How much of the 6G core builds on 5G?

Many 6G requirements extend something 5G already has. Slicing exists and is enhanced in the 6G requirements for creating, modifying and selecting slices. Exposure exists through the NEF. Edge computing support exists in TS 23.501. 5G LAN-type service exists, and the 6G requirements mention local area networks. Analytics exist through NWDAF, and the 6G studies add data collection and an information service. Energy information exists too; see [energy saving architecture](energy-saving-architecture.html).

![A matrix of seven themes against the 5G core texts and the 6G study text. This is an original telcodex.io diagram titled Coverage by theme.](images/sba-vs-requirements-matrix.svg "Coverage by theme")

## What is new for the 6G core?

AI agents that translate intents into services, network federation, and a computing service with a hosting environment have no direct 5G equivalent in the supplied material. The study is careful to say that naming AI agents does not fix any architecture choice, and that whether IMS is involved in AI services is for later work. These themes are developed on the [AI-native 6G](ai-native-6g.html) and [management](management.html) pages.

## How to stay accurate

Say "the study lists" instead of "the 6G core will". Name a requirement together with its clause. Avoid inventing functions, interfaces or protocol names, since none are given. For the wider comparison beyond the core, see [6G vs 5G](6g-vs-5g.html). For the details of the 5G core side, continue to [the core section](core.html); for the requirement list, see [6G architecture requirements](6g-architecture-requirements.html).

## In short

- The 5G core is a service-based set of functions; the 6G core has no design in the supplied set.
- The studies ask for simplification, flexible routing, federation, AI and computing services and more.
- Many 6G requirements extend existing 5G features; a few are new in emphasis.

## Frequently asked questions {#faq}

### How is the 6G core different from the 5G core?

No 6G core design has been specified yet. The 6G studies ask a future core for simplification, flexible routing, service awareness, network federation, data, AI and computing services, local area networks, interworking with 5G and 4G, and autonomous management. Many of these extend features the 5G core already has.

### Is there a 6G core architecture specification?

No normative 6G core architecture specification exists yet. The 5G core is normative in TS 23.501 and TS 23.502, while the 6G core requirements on this page are study-level, from TR 22.870 and TR 38.914.

## Where to look in the specifications

- TS 23.501 - the 5G core architecture.
- TR 22.870 clause 5.9 and clause 14.1 - network aspects and consolidated requirements.
- TR 38.914 clause 5.2 - architecture requirements on the radio side.
