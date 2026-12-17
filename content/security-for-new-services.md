# Security for new services

Each new service brings new threats. A device sending data for AI training, a node mounted on a vehicle, a small cell in a customer's building and a multipath transport all need security that earlier specifications did not cover. This page gathers study reports on these topics and points to related pages elsewhere on the site.

> **Status:** Studies. TR 33.785 (version 20.0.1), TR 33.786 (20.0.1), TR 33.778 (20.0.1), TR 33.724 (20.0.1), TR 33.746 (20.1.0) and the femto specification TS 33.545 (20.1.0). The TS is normative; the reports are informative and some state that they must not be implemented. Summaries were short, so each topic is described at the level of key issues.

## AI/ML data collection and enablement

TR 33.785 studies the security and privacy of collecting device data for AI/ML, based on the core study in TR 23.700-04. Key issue 1 concerns the connection between the device and a data collection function over a user plane path, where the operator keeps controllability and visibility. Key issue 2 concerns authorisation for exposing device data towards external servers. Solutions are grouped for the device connection and for exposure. Tools referenced include the 5G security architecture, application key management, network domain security, bootstrapping and TLS. See [NWDAF and analytics](nwdaf-network-analytics.html).

TR 33.786 studies security of the AI/ML enablement service. Its two key issues are authorisation of AI/ML members and secure model access. Solutions include token-based authorisation, authorisation of clients as [federated learning](glossary.html#g-federated-learning) members, reuse of existing application enabler security and authorisation for model access. See [AI/ML enablement layer](aiml-enablement-layer.html).

![Threats grouped around AI data collection, exposure, model access and new nodes. This is an original telcodex.io diagram.](images/new-service-threat-map.svg "A map of threats for new services")

## Multipath transport

TR 33.778 studies pre-shared key mode for multipath QUIC and TLS between a device and the user plane function. The report poses one key issue and weighs six candidate solutions before concluding. It builds on the server authentication already in TS 33.501 and states that it is not meant to be implemented. The related feature is multi-access sessions; see [5G procedures](5g-procedures.html).

## Wireless access backhaul nodes

TR 33.724 studies security for wireless access backhaul ([WAB](glossary.html#g-wab)) nodes and their mobile form. Four key issues cover the link between the node and operation and maintenance, protection against compromised nodes, secure interfaces for mobile nodes and protection of the control plane over backhaul sessions. Five solutions are mapped to the issues. See [IAB and repeaters](iab-and-repeaters.html) and [provisioning, slices and onboarding](provisioning-slices-onboarding.html).

![A mobile backhaul node linked to a donor, with threats on the management link and interfaces. This is an original telcodex.io diagram.](images/wab-security-concept.svg "Wireless backhaul node security")

## NR femto

TS 33.545 defines the security architecture of NR [femto](glossary.html#g-femto): customer-premises equipment that connects devices over the radio to the operator through broadband backhaul. It reuses the earlier home base station framework and covers requirements on the security gateway, locally deployed user plane function, device authentication with certificates, hosting party authentication, location security and verification, backhaul link protection, access control, topology hiding, closed access group verification, message and traffic filtering, configuration reporting, tampering detection, protection against quality-of-service attacks and hardening. TR 33.746 (phase 2) has five key issues: detecting misconfigured or compromised devices, local access and local user plane, protection of the femto MS link, quality-of-service attacks in edge computing and hardening. The related assurance specifications are TS 33.546 and TS 33.547 in [security assurance and SCAS](security-assurance-scas.html).

![A femto device behind a security gateway with a local user plane function and hosting party authentication. This is an original telcodex.io diagram.](images/femto-security-concept.svg "NR femto security in outline")

## Elsewhere on the site

Security of sensing is discussed in [ISAC security, privacy and charging](isac-security-privacy-charging.html), ambient IoT security in [ambient IoT](ambient-iot.html), satellite security in [satellite voice, security and charging](satellite-voice-security-charging.html) and exposure security in [CAPIF and exposure](capif-and-exposure.html).

## In short

- New services have their own key issues in study reports.
- Femto is covered by a specification plus a phase 2 study.
- Cross-links lead to the security of sensing, ambient IoT and satellite services.

## Where to look in the specifications

- TR 33.785 and TR 33.786 - AI/ML data collection and enablement security.
- TR 33.778 - pre-shared key for multipath QUIC and TLS.
- TR 33.724 - wireless access backhaul nodes.
- TS 33.545 and TR 33.746 - NR femto.
