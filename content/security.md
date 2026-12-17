# Security and privacy

Security in 3GPP (for example [5G AKA](glossary.html#g-5g-aka) authentication and [SUCI](glossary.html#g-suci) identifier privacy) covers who may connect, how traffic is protected, how network products are tested and how the system prepares for future threats. This section groups the security material of the supplied set into five pages, in an order that moves from the 5G baseline to specialised and forward-looking topics.

> **Status:** Mostly normative baseline from Release 20. The 5G security architecture (TS 33.501) and the security assurance specifications are normative. The algorithm study (TR 33.771), the post-quantum study (TR 33.703) and the study reports on new services are informative. Six-generation security appears as requirements in TR 22.870 and as study scope in TR 33.771.

## How the security specifications are organised

The security work in the supplied set is in the 33 series, plus a group of algorithm specifications in the 35 series. Roughly, they divide into:

- The core architecture and procedures: TS 33.501, with companions for security event handling (TS 33.502) and network domain security (TS 33.210).
- Security assurance specifications for different network product classes, a testing family built on TS 33.117.
- Study reports on topics such as best practice for the service-based architecture, new services and post-quantum cryptography.
- The 256-bit algorithm sets in TS 35.240 to TS 35.248, including authenticated encryption ([AEAD](glossary.html#g-aead)) constructions.

![A map of the security specification families: architecture, assurance, algorithms and studies. This is an original telcodex.io diagram.](images/security-spec-map.svg "A map of the security specification families")

## The pages in this section

- [5G security architecture](5g-security-architecture.html): domains, authentication, keys and the protection of the service-based core.
- [Security assurance and SCAS](security-assurance-scas.html): how products are tested against requirements.
- [256-bit algorithms](crypto-256bit-algorithms.html): three algorithm sets and a study on authenticated encryption for a future system.
- [Post-quantum and 6G security](pqc-and-6g-security.html): preparing for quantum threats and the security requirements in the use case study.
- [Security for new services](security-for-new-services.html): study reports on AI/ML data collection, new femto and wireless backhaul nodes and more.

![A strip showing the learning path stage that contains the security section. This is an original telcodex.io diagram.](images/path-security.svg "Where security sits in the learning path")

## Security in other sections

Security shows up in many other places. The exposure framework is covered in [CAPIF and exposure](capif-and-exposure.html), sensing security in [ISAC security, privacy and charging](isac-security-privacy-charging.html), and satellite security in [satellite voice, security and charging](satellite-voice-security-charging.html). Management access control is in [provisioning, slices and onboarding](provisioning-slices-onboarding.html).

## A word on 6G

The use case study lists security requirements, such as protection of subscriber identity, preparation for quantum computing, cryptographic agility and protection against false base stations. These are potential requirements. The supplied set does not define a 6G security architecture. For the framing, see [what is 6G](what-is-6g.html) and [6G architecture requirements](6g-architecture-requirements.html).

## In short

- Security specifications span architecture, assurance testing, algorithms and studies.
- 6G security appears as requirements and study scope, not as a finished design.
- Five pages follow, from the 5G baseline to new services.

## Where to look in the specifications

- TS 33.501 - security architecture and procedures for the 5G system.
- TS 33.117 and the product class specifications - security assurance.
- TS 35.240 to TS 35.248 - the 256-bit algorithm sets.
- TR 22.870 - security requirements in the use case study.
