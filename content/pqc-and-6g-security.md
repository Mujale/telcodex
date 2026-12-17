# Post-quantum and 6G security

A large enough quantum computer could break the public-key methods used in today's protocols. Moving to post-quantum cryptography, PQC, is therefore a planning topic for every standards body. This page explains the 3GPP study on that transition and the security requirements that the 6G use case study lists.

> **Status:** Study level. TR 33.703 (version 20.1.0) is a Release 20 study that says it is generation agnostic. The security requirements in TR 22.870 (version 20.0.0) are potential consolidated requirements for a future system. No PQC mechanism is specified as normative in the supplied set.

## The transition study

TR 33.703 covers introducing standalone and hybrid PQC in the protocols listed in the 3GPP cryptographic inventory. It looks at the principles and attributes of PQC, how bigger keys, signatures and messages affect procedures, security levels I to V aligned with existing assurance levels, and the suitability of signature classes, which include lattice-based and hash-based. It considers protocols that other bodies are updating, such as those for tokens, key exchange and certificates, and protocols that 3GPP itself defines and that are not expected to be updated elsewhere.

![A timeline-like path from classic algorithms through hybrid use to standalone post-quantum use. This is an original telcodex.io diagram.](images/pqc-transition-concept.svg "A PQC transition in outline")

## Hybrid, standalone and agility

A hybrid scheme combines a classic method with a post-quantum method so that security holds if either one holds. A standalone scheme uses only the post-quantum method. The study discusses both, along with cryptographic agility (being able to change algorithms) and diversity. The security level choice and the size of the new objects affect message sizes and procedures.

## Two 3GPP-defined protocols at risk

The study names two 3GPP-specified protocols that use asymmetric cryptography and whose update is not expected from other bodies. One is the calculation of the concealed subscription identifier ([SUCI](glossary.html#g-suci)), which hides the permanent identifier ([SUPI](glossary.html#g-supi)) so it is not sent in the clear. The other is [MIKEY-SAKKE](glossary.html#g-mikey-sakke), a key management method. The study lists 23 solutions for SUCI calculation, grouped into six groups (A to F) and evaluated together, and a mitigation for MIKEY-SAKKE. For services that depend on group security, see [mission critical services](mission-critical-services.html).

![A concealed identifier computed in the device and revealed only in the home network. This is an original telcodex.io diagram.](images/suci-concept.svg "SUCI in outline")

## Security requirements in the use case study

TR 22.870 lists security requirements in a table of 18 consolidated items. Themes include protection of the subscriber identity, protection against quantum threats, cryptographic agility, protection against false base stations, flexible security per subscriber and use of the subscriber identity module as an anchor for digital identity. They are listed as potential requirements, and the study does not describe how they would be met. The AEAD study on [256-bit algorithms](crypto-256bit-algorithms.html) is one related technical activity.

![A map of security requirement themes: identity, quantum, agility, false base station and digital identity. This is an original telcodex.io diagram.](images/security-cprs-map.svg "Security requirement themes")

## What is not known

The supplied set does not say when PQC would be introduced in any release, nor which algorithms are chosen. TR 33.703 concludes with a set of findings, but the summary does not turn them into decisions. For the architecture the study would change, see [5G security architecture](5g-security-architecture.html), and for the general direction see [6G architecture requirements](6g-architecture-requirements.html).

## In short

- PQC is a study topic covering hybrid and standalone schemes and agility.
- SUCI calculation and MIKEY-SAKKE are the 3GPP-defined protocols examined.
- The use case study lists security requirements as potential, not decided.

## Where to look in the specifications

- TR 33.703 - transition to post-quantum cryptography.
- TR 22.870 - security requirements for a future system.
- TS 33.501 - current subscription identifier privacy.
