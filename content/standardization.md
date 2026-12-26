# Standardization work

**Short answer:** 6G standardization in 3GPP runs as studies first and specifications second. The Release 20 studies (normative status: none, they are technical reports) collect use cases, requirements and radio scenarios; the normative 6G specifications are planned for Release 21. The work is split across the 3GPP Technical Specification Groups: SA for services and system architecture, RAN for radio, and CT for core network protocols and terminals.

6G standardization is not one project. It is a set of studies and work items spread across several 3GPP groups, each looking at one layer of the system. This page explains who studies what, how a study becomes a specification, and where the supplied documents show the split between Release 20 and Release 21 work.

> **Status:** Explainer drawn from the working-methods report and the 6G study documents. Group responsibilities are inferred from the document headers and the specification series; the sources do not include a full organisation chart.

## Which 3GPP groups work on 6G?

The radio group ([TSG](glossary.html#g-tsg) RAN) wrote the study on 6G radio scenarios and requirements, TR 38.914, and maintains the NR and LTE radio specifications that 6G builds on. The services group (TSG SA) is split into working groups. SA1 writes service requirements, including TR 22.870 on 6G use cases and the Release 21 stage 1 texts. SA2 owns system architecture and procedures such as TS 23.501 and TS 23.502. SA3 handles security and privacy studies, SA5 handles management, charging and energy-efficiency work, and TSG CT holds the core network protocols.

![Six boxes for RAN, SA1, SA2, SA3, SA5 and CT with their topic areas. This is an original telcodex.io diagram titled Who studies what.](images/standardization-who-does-what.svg "Groups that appear in the supplied documents")

This split is why the site has separate sections: [architecture](architecture.html) for SA2 material, [radio access](ran.html) for RAN, [management](management.html) and [security](security.html) for SA5 and SA3.

## How does a 3GPP study become a specification?

A study item explores feasibility and ends in a technical report ([TR](glossary.html#g-tr-ts)). If the outcome is promising, a work item defines the normative job. Change requests then edit the specification while it is under control. Over time the document becomes frozen, where only essential corrections are accepted, and finally closed. The [glossary](glossary.html#g-study-item-work-item) has short definitions, and [3GPP releases and specifications](3gpp-releases-and-specs.html) covers the version rules in detail.

![A chain of five steps from study item to closed specification. This is an original telcodex.io diagram titled From study to specification.](images/standardization-study-to-spec.svg "How a study becomes a specification")

## What is the difference between Release 20 and Release 21 for 6G?

In the supplied set, Release 20 hosts the study phase. The radio study lists requirements and evaluation scenarios, and the service study consolidates roughly 470 potential requirements into a smaller set of consolidated ones. Release 21 shows up as stage 1 specifications that were stamped later and already mention 6G RAN as one of the access types they cover. The ISAC stage 1 specification, TS 22.137, is one of those Release 21 texts and is treated on the [sensing pages](isac.html).

Alongside these, other Release 20 studies cover themes that matter for 6G without being 6G-only. Examples include energy efficiency, AI/ML for RAN mobility, and security items such as longer cryptographic keys. They appear on the [energy](energy-and-sustainability.html), [mobility](ltm-and-mobility.html) and [security](security.html) pages.

## How requirements flow downward

A usage scenario in the service study becomes a set of consolidated requirements. The radio study turns the scenarios into KPIs and evaluation environments. Later work items would map those into architecture and protocol specifications. Only the first two steps are present in the supplied material, which is why the pages on [usage scenarios](6g-usage-scenarios.html) and [KPIs and targets](6g-kpis-and-targets.html) use careful wording: requirements are potential, and targets are study targets.

## What to keep in mind

Standardization is iterative. A study may be amended in later versions, and work items can narrow or drop ideas. For that reason telcodex.io labels each page with its status and quotes release stamps rather than predicting results. If you need dates, use the [timeline page](6g-timeline.html).

## In short

- RAN studies the radio; SA1 writes service requirements; SA2, SA3 and SA5 cover architecture, security and management.
- A study ends in a report, a work item produces specifications, and change requests refine them.
- The set shows Release 20 studies and Release 21 stage 1 texts, not a finished 6G system.

## Where to look in the specifications

- TR 21.900 clauses 2 and 6 - definitions and work item management.
- TR 38.914 clause 1 - objectives of the radio study.
- TR 22.870 clause 1 - scope of the use case study.
- TS 22.137 - stage 1 requirements for sensing, stamped Release 21.
