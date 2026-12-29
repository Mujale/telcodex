# 6G vs 5G

**Short answer:** 5G is a finished, normative 3GPP system: its service requirements are in TS 22.261, its core architecture is in TS 23.501 and its NR radio is fully specified. 6G is still under study in Release 20 (TR 22.870 for use cases and service requirements, TR 38.914 for the radio), with the first normative 6G specifications planned for Release 21. So any comparison today sets a specified system against a list of study targets, and it should be read that way.

> **Status:** Comparison. The 5G column is normative baseline. The 6G column is study-level only: requirements and targets that can still change, be narrowed or be dropped before any 6G specification exists.

## How is 6G different from 5G at a glance?

| Topic | 5G (normative) | 6G (under study) |
|---|---|---|
| Where it is defined | TS 22.261 (service requirements), TS 23.501 (architecture), NR radio specifications | TR 22.870 (use cases), TR 38.914 (radio scenarios and requirements) |
| Service framing | Mobile broadband, ultra-reliable low-latency communication and massive IoT | Six usage scenarios aligned with ITU-R IMT-2030 |
| Radio design | Specified: cyclic-prefix OFDM waveform, LDPC coding for data, polar coding for control | Waveform, numerology and channel coding are open study items |
| Core network | Service-based core with functions such as the AMF, SMF, UPF, PCF, NEF and NWDAF | No 6G core design; the study lists requirements for a future core |
| AI | Analytics through the NWDAF and AI/ML work added release by release | AI treated as one of the usage scenarios, with AI services and AI agents as study items |
| Satellite access | Normative in NR since Release 17 | Terrestrial and satellite access to share as much as possible (study requirement) |
| Release | Release 15 onwards | Release 20 studies, Release 21 planned for first specifications |

## What did 5G set out to do?

The 5G service requirements in TS 22.261 group the work around three families: enhancements to mobile broadband, ultra-reliable and low-latency communication for uses such as automation and remote driving, and massive IoT with very large numbers of devices. Those families shaped the NR radio and the 5G core. Both are normative and keep growing in each release. The [5G system architecture](5g-system-architecture.html) page explains the core in more detail.

## What do the 6G studies add?

The 6G use case study arranges its work around six usage scenarios. Three extend the 5G families: immersive communication, hyper reliable and low-latency communication, and massive communication. Three are new in emphasis: ubiquitous connectivity, AI and communication, and integrated sensing and communication. The study pairs these with design principles taken from the ITU-R framework, such as sustainability and security with resilience. See [what is 6G?](what-is-6g.html) and [usage scenarios](6g-usage-scenarios.html) for the full picture.

## Is the 6G radio different from 5G NR?

Nobody can say yet. NR is specified: it uses a cyclic-prefix OFDM waveform, LDPC codes on data channels and polar codes on control channels. The 6G radio study (TR 38.914) calls the new radio 6GR and lists targets and requirements, but it leaves waveform, numerology and channel coding as items for the study to decide. Treat any claim that 6G "uses" a particular waveform as unconfirmed. The [radio access network](ran.html) section separates targets from specified features.

## Will the 6G core replace the 5G core?

The 3GPP material behind this site contains no 6G core design. The use case study lists what a future core should support, including simplification, flexible routing, federation of networks, data, AI and computing services, and interworking with the 5G and 4G cores. Many of these extend features the 5G core already has, such as slicing, exposure and analytics. The side-by-side detail is on [5G core vs 6G core](5g-core-vs-6g-core.html).

## Does 6G keep 5G services?

The studies assume that 6G supports existing 5G services unless a requirement says otherwise, and that interworking and service continuity with 5G stay as simple as possible. That follows the pattern of earlier generations: the 5G requirements already ask for mobility between the 5G core and the 4G core with minimal impact on users. How 6G and 5G will share spectrum and interwork is covered in [6G migration and interworking](6g-migration-and-interworking.html).

## Which "6G features" already exist in 5G?

Several topics often presented as 6G already have normative 5G specifications. Satellite access for NR has been normative since Release 17. Integrated sensing has stage 1 requirements in TS 22.137 and a stage 2 architecture with a sensing function in TS 23.137. Network analytics through the NWDAF has been in the 5G core for several releases. The 6G studies build on these features. See [satellite and NTN](ntn-3gpp.html) and [ISAC](isac.html).

## In short

- 5G is normative; 6G is at the study stage in Release 20, with first specifications planned for Release 21.
- 6G adds three usage scenarios to the three 5G families: ubiquitous connectivity, AI and communication, and sensing.
- The 6G radio and core designs are not decided; waveform, numerology and channel coding are open.
- Satellite access, sensing and analytics already have normative 5G specifications that the 6G work builds on.

## Frequently asked questions {#faq}

### What is the main difference between 6G and 5G?

5G is a normative 3GPP system, while 6G is still under study in Release 20, with the first normative 6G specifications planned for Release 21. A comparison today sets a specified system against study targets.

### Does 6G use a new waveform?

Not decided. 5G NR uses a cyclic-prefix OFDM waveform with LDPC and polar coding, while the 6G radio study TR 38.914 leaves waveform, numerology and channel coding open.

### Will 6G support 5G services?

That is the working assumption. The 6G use case study assumes that 6G supports existing 5G services unless a requirement says otherwise, and that interworking and service continuity with 5G stay as simple as possible.

## Where to look in the specifications

- TS 22.261 - 5G service requirements.
- TS 23.501 - 5G system architecture and network functions.
- TS 38.211 and TS 38.212 - NR waveform and channel coding.
- TR 22.870 - 6G use cases and service requirements.
- TR 38.914 - 6G radio scenarios and requirements.
