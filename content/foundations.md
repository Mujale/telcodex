# 6G foundations

This section answers the first questions: what counts as 6G in 3GPP, what is it expected to achieve, how is it organised and when do the documents say things happen. Read it before the architecture and radio sections, because every later page leans on the vocabulary and targets introduced here.

> **Status:** The foundations rest on two Release 20 study reports, one for the radio and one for services, plus Release 21 service-requirement texts. They are studies and requirements, not a 6G system specification. Pages in this section point out where a number is a study target and where the supplied sources say nothing.

![Where this section sits in the five-stage learning path. This is an original telcodex.io diagram titled Where this section fits in the learning path.](images/path-foundations.svg "You are in stage A: the basics")

## Two studies carry the story

3GPP splits early 6G work between groups. The radio group wrote TR 38.914, a report on [6G radio](glossary.html#g-6gr) scenarios and requirements. The services group wrote TR 22.870, a report on use cases and service requirements. They look at the same system from two sides: one asks what the radio must achieve in a given environment, the other asks what services and operational properties users and operators will want. Both feed ITU-R, which sets the global framework for [IMT-2030](glossary.html#g-itu-r-imt-2030).

![Two columns for the radio study and the service study, with a shared direction between them.](images/foundations-two-studies.svg "One radio study and one service study anchor the foundations")

The explanation pages here unpack them in order:

- [What is 6G?](what-is-6g.html) introduces the six usage scenarios and four design principles.
- [3GPP releases and specifications](3gpp-releases-and-specs.html) teaches you to read spec numbers, versions and releases.
- [The 6G timeline](6g-timeline.html) shows only the dates the documents themselves stamp.
- [Standardization work](standardization.html) explains who studies what and how a study becomes a specification.
- [Usage scenarios and use cases](6g-usage-scenarios.html) summarises the service study.
- [KPIs and targets](6g-kpis-and-targets.html) goes through each radio target.
- [Deployment scenarios](6g-deployment-scenarios.html) describes the fourteen evaluation environments.
- [Features under study](features.html) maps the feature areas to the pages that explain them.
- [Migration and interworking](6g-migration-and-interworking.html) covers moving from 5G and keeping legacy services.
- [The service requirements baseline](service-requirements-baseline.html) summarises the stage 1 texts all of this builds on.

## How to read the evidence

Three habits help. First, separate study from specification: a [TR](glossary.html#g-tr-ts) records options and targets, a TS defines behaviour. Second, check the release stamp on the document, because a Release 20 study cannot describe a Release 22 outcome. Third, treat every number as a target tied to a stated scenario. The radio study, for instance, states a minimum peak rate and treats the bandwidth behind it as an assumption rather than a requirement.

## What this section does not claim

The documents do not give commercial launch dates, final frequency allocations or a finished air interface design. Where older material on the web states those things, telcodex.io leaves them out. When a topic such as waveform or channel coding is only listed as a decision for the study to make, the pages say it is pending.

## Where to go next

Continue with [What is 6G?](what-is-6g.html), then move to the [architecture](architecture.html) and [radio access](ran.html) sections to see the system 6G starts from.

## In short

- Two Release 20 studies, one radio and one service, define the foundations.
- Targets are study targets tied to scenarios, not commitments.
- Dates come only from document stamps.

## Where to look in the specifications

- TR 38.914 - 6G radio scenarios and requirements.
- TR 22.870 - 6G use cases and service requirements, stage 1.
