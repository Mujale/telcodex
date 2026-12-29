# What is 6G?

**Short answer:** 6G is the mobile generation that 3GPP is studying after 5G, aligned with the ITU-R IMT-2030 framework. In the 3GPP material it is still at the study and requirements stage (Release 20 studies TR 22.870 and TR 38.914), organised around six usage scenarios and four design principles. Normative 6G specifications are planned for Release 21, and no finished 6G design exists yet.

In [3GPP](glossary.html#g-3gpp) terms, 6G is the next generation of mobile system being studied after 5G, within the [IMT-2030](glossary.html#g-itu-r-imt-2030) framework. The work is still at the study and requirements stage in the material behind this site. This page gives you the plain-language picture: the scenarios the system is meant to serve, the principles behind its design, and the names you will meet on other pages.

> **Status:** Study level. The two anchor documents are TR 22.870 (service use cases) and TR 38.914 (radio scenarios and requirements). No 6G system specification is included in the supplied material, so nothing here describes a finished design.

## What are the 6G usage scenarios?

The service study organises its work around six usage scenarios that line up with the framework used by ITU-R for IMT-2030. Three of them grow out of the 5G triangle: immersive communication extends enhanced mobile broadband, hyper reliable and low-latency communication extends ultra-reliable low-latency service, and massive communication extends machine-type connectivity. Three are broader: ubiquitous connectivity aims at rural, remote and indoor coverage, AI and communication treats AI as both a user and a provider of network services, and integrated sensing and communication uses radio signals to learn about the environment.

![A ring of the six usage scenarios around a central box. This is an original telcodex.io diagram titled The six usage scenarios.](images/what-is-6g-scenarios-ring.svg "The six usage scenarios named in the use case study")

Each scenario has its own page of detail: see [usage scenarios and use cases](6g-usage-scenarios.html) for the service view and [KPIs and targets](6g-kpis-and-targets.html) for how the radio study measures them.

## What are the 6G design principles?

Beside the scenarios, the study lists principles taken from the ITU-R framework: sustainability, security with resilience, reaching people who are still unconnected, and intelligence available everywhere. They shape requirements across the board. Sustainability shows up as energy and carbon information that can influence how services are delivered, which is explored in [energy and sustainability](energy-and-sustainability.html). Security and resilience show up as requirements for protecting identities, planning for quantum-capable attackers and keeping service running during failures, covered in [security](security.html) and [restoration and resilience](restoration-and-resilience.html).

![Four principle boxes: sustainability, security and resilience, connecting the unconnected, ubiquitous intelligence.](images/what-is-6g-principles.svg "Design principles named alongside the usage scenarios")

## Names you will see

The radio study talks about [6GR](glossary.html#g-6gr), the 6G radio, and about 6G [RAN](glossary.html#g-ran). The service study uses "6G system" and "6G core" in its requirements. Several Release 21 service texts already mention a 6G RAN as one of the access technologies a requirement applies to, which tells you the term is being written into stage 1 specifications. Some other items are defined terms in the service study, for example 6G AI Service, 6G Computing Service and 6G System Data; they are listed on the [usage scenarios](6g-usage-scenarios.html) page.

## How is 6G related to 5G?

The studies assume that 6G supports existing 5G services unless a requirement says otherwise, and that interworking and service continuity are kept as simple as possible. The radio study also asks for a design where standalone operation is the starting point and where terrestrial and satellite access share as much as possible, a theme developed in [satellite and NTN](ntn-3gpp.html). A topic-by-topic comparison is on [6G vs 5G](6g-vs-5g.html). Because so much carries over, the pages about the [5G system architecture](5g-system-architecture.html) and the [service requirements baseline](service-requirements-baseline.html) are part of understanding 6G, not a detour.

## What is still undecided in 6G?

The radio study lists decisions on fundamental radio design, including waveform, numerology and channel coding, as items for later work, so those choices are not stated in the sources. The same goes for final spectrum, covered in [spectrum bands and coexistence](spectrum-bands-and-coexistence.html), and for dates, which are covered on the [timeline](6g-timeline.html) page.

## In short

- 6G is organised around six usage scenarios and four design principles.
- Three scenarios extend 5G; three are new in emphasis: ubiquitous coverage, AI and sensing.
- The material is at the study and requirements stage, with open choices on the radio design.

## Frequently asked questions {#faq}

### What is 6G in 3GPP?

6G is the mobile generation that 3GPP is studying after 5G, aligned with the ITU-R IMT-2030 framework. In Release 20 it is at the study and requirements stage, so no finished 6G design exists yet.

### What are the six 6G usage scenarios?

Immersive communication, hyper reliable and low-latency communication, massive communication, ubiquitous connectivity, AI and communication, and integrated sensing and communication.

### Has the 6G radio design been decided?

No. The radio study TR 38.914 leaves waveform, numerology and channel coding open as items for later work, so no 6G radio design has been chosen yet.

## Where to look in the specifications

- TR 22.870 clause 4 - the usage scenarios and design principles.
- TR 38.914 clause 1 - purpose of the radio study and its targets.
- TR 21.900 - how reports and specifications are produced, if you need background.
