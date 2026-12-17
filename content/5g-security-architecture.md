# 5G security architecture

The 5G security architecture explains who is trusted, how a device proves its identity, how keys are created and how signalling and data are protected. This page follows the structure of TS 33.501 and adds the specifications and studies around it.

> **Status:** Normative baseline. TS 33.501 (version 20.3.0), TS 33.502 (20.1.0) and TS 33.210 (20.0.0) are Release 20 specifications. TR 33.755 and TR 33.758 are studies. Several study findings mention that a practice "could be studied for 6G"; those are suggestions in the studies, not decisions.

## Security domains and requirements

TS 33.501 describes the security architecture in domains and then sets requirements per entity: the device, base stations, the access and mobility function and security anchor function, the subscriber data function with its identifier deconcealment function, the authentication server function, the data repository, the slice-specific authentication function and the residential gateway. See [5G system architecture](5g-system-architecture.html) for the roles.

![Entities that carry security requirements: device, base station, access function, subscriber data and authentication functions. This is an original telcodex.io diagram.](images/security-domains.svg "Entities with security requirements")

## Authentication and keys

Primary authentication uses [5G AKA](glossary.html#g-5g-aka) or EAP-AKA'. The home network keeps control: linking, and home-triggered authentication are defined. Keys come in a hierarchy, derived from a root key down to keys for signalling and user data protection, and the specification covers security contexts and multiple registrations. See also [AKA](glossary.html#g-aka).

![A stepwise derivation of keys from a long-term credential to access and non-access keys. This is an original telcodex.io diagram.](images/key-hierarchy-concept.svg "A key hierarchy in outline")

Protection mechanisms cover non-access, radio signalling and user plane. They are completed by algorithm selection with security mode commands, handling of state changes and movement, changing keys while a session continues, dual connectivity, radio re-establishment and lower-layer triggered mobility. Subscriber privacy relies on concealed identifiers; see [SUPI and SUCI](glossary.html#g-suci) and [post-quantum and 6G security](pqc-and-6g-security.html). Other items are protection of roaming steering and device parameter updates, checks on counters and cellular IoT security.

## Protecting the service-based core

The core is exposed to attacks on functions, services and interfaces, so TS 33.501 has a set of rules for the service-based architecture: the repository function, the exposure function, the proxy ([SCP](glossary.html#g-scp)) and the edge protection proxy ([SEPP](glossary.html#g-sepp)) between operators, plus a user plane proxy for inter-operator traffic ([IPUPS](glossary.html#g-ipups)) and signalling monitoring. TS 33.502 defines handling of security-related events: malformed messages, authorisation or authentication failure, massive numbers of messages, configuration and unexpected communication flows. TS 33.210 covers network domain security for IP ([NDS/IP](glossary.html#g-nds-ip)): security gateways, IPsec profiles and key management, and TLS, JWE and JWS profiles.

![Tokens and TLS protecting a request between two network functions through the repository. This is an original telcodex.io diagram.](images/sba-token-flow.svg "Token flow in the service-based core")

## Best practice for the service-based core

TR 33.755 compares best security practices from the web standards bodies for tokens and signed data against the 5G service-based architecture. Each numbered practice (up to 42) is assessed for validity and use. Topics include limiting token privileges and audience, preventing replay, client authentication and end-to-end TLS, TLS termination at intermediaries and cryptographic practice for signed tokens. The report ends with recommended follow-up.

## Non-public networks and the user plane

TR 33.758 studies a public network hosting a non-public network and adds the user plane interface N9 between domains. Two key issues concern tunnel endpoint identifiers and inter-domain security; three solutions are considered: an extended user plane proxy, randomising each identifier and verifying identifiers with tokens, followed by conclusions. Definitions are in the glossary under [TEID](glossary.html#g-teid).

## How this connects to testing

The requirements in TS 33.501 are tested in products by the assurance family in [security assurance and SCAS](security-assurance-scas.html). Algorithms are the subject of [256-bit algorithms](crypto-256bit-algorithms.html).

## In short

- TS 33.501 defines domains, requirements per entity, authentication, keys and protection of the service-based core.
- Companions cover events handling and network domain security.
- Studies on best practice and non-public networks extend it.

## Where to look in the specifications

- TS 33.501 - main security architecture.
- TS 33.502 and TS 33.210 - events handling and network domain security.
- TR 33.755 and TR 33.758 - best practice and non-public network studies.
