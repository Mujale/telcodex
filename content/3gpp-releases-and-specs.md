# 3GPP releases and specifications

Before you can read 6G documents with confidence, it helps to know how 3GPP numbers, versions and releases work. This page is a decoder. It explains who produces the documents, how a number such as 38.133 tells you the topic, what the three digits in a version mean, and what "frozen" and "closed" signal.

> **Status:** Explainer based on the 3GPP working-methods report (TR 21.900, Release 20). That report itself says it is guidance on working methods and not an approved procedure document, so treat the details as a description of practice.

## Who produces the documents

The work is split among [Technical Specification Groups](glossary.html#g-tsg). In the supplied material three of them appear: TSG RAN for radio access, TSG SA for services, architecture, security, management and charging, and TSG CT for core network protocols and terminals. Each group has Working Groups beneath it. A permanent Support Team looks after the whole document set, while the groups are responsible for technical content. Each specification has a prime responsible group and a rapporteur, a delegate who edits it.

![Three boxes for TSG RAN, TSG SA and TSG CT with the kinds of specifications they own.](images/tsg-wg-map.svg "The three groups behind the supplied documents")

## Reports and specifications

A Technical Report, shown as [TR](glossary.html#g-tr-ts), records studies and results. A Technical Specification, shown as TS, defines behaviour or limits. A study item explores feasibility and ends in a report. A work item describes a body of work that results in new or changed specifications. Changes to a specification under control go through a change request, a formal proposal on a standard form. A related text proposal, sometimes called a pseudo change request, is used for documents not yet under change control. See the [glossary entry for study and work items](glossary.html#g-study-item-work-item) for short definitions, and [standardization work](standardization.html) for how a study turns into a specification.

## The three-stage method

3GPP describes features in three [stages](glossary.html#g-stage-1-2-3). Stage 1 states what services users need. Stage 2 describes the architecture and procedures that deliver them. Stage 3 gives the protocol detail. The series number often tells you the stage: 22 is service aspects, 23 is technical realization (mainly stage 2) and 24 holds the signalling between a device and the core. The [service requirements baseline](service-requirements-baseline.html) is stage 1, the [5G system architecture](5g-system-architecture.html) is stage 2.

![Three connected boxes for stage 1, stage 2 and stage 3. This is an original telcodex.io diagram titled The three-stage method.](images/releases-three-stages.svg "The three-stage method from need to protocol")

## Decoding a specification number

Numbers follow the form aa.bbb. The first two digits are the series. Series 21 holds requirements and working-method documents, 26 codecs, 28 management, 29 core signalling, 32 charging, 33 security, 36 LTE radio, 37 aspects across several radio technologies and 38 5G New Radio. The three digits after the dot are guidance only: the 800s are working reports not meant for publication and the 900s are reports intended for publication.

![A grid of twelve series numbers with a short meaning for each. This is an original telcodex.io diagram titled Spec number decoder.](images/spec-number-decoder.svg "A quick decoder for the series number")

## Versions, releases and freezing

A version has three numbers, x.y.z. Below 3, x marks a draft or an early presentation to the group. From 3 upward the first number equals the release, so a document at 20.1.0 belongs to Release 20. The middle number rises with each technical change approved, the last with editorial changes. Releases differ by the functionality they add. A specification can be draft, frozen, closed or withdrawn. Frozen means only essential corrections are accepted, closed means no changes at all. Seeing 21.0.0 on a service text, as on several stage 1 documents, says the document was stamped for Release 21.

## Why this matters for 6G

Most documents you will use are Release 20. Read them with the right expectation: a Release 20 study can list requirements and targets for 6G, but the same release's specifications mostly define 5G and 5G-Advanced behaviour. The [timeline page](6g-timeline.html) shows the stamps seen in the supplied set.

## In short

- TSG RAN, SA and CT own the documents; a Support Team manages them.
- TR means report, TS means specification; the series number hints at the topic and stage.
- Version x.y.z: from 3 upward x equals the release, and frozen or closed describes how open a document is to change.

## Where to look in the specifications

- TR 21.900 clause 4 - numbering scheme, versions, releases, freezing and closing.
- TR 21.900 clause 2 - definitions of feature, work item, study item and change request.
- TR 21.900 clause 3 - Support Team responsibilities.
