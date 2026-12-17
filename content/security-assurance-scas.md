# Security assurance and SCAS

Writing security requirements is one thing; checking that a product meets them is another. 3GPP defines a scheme for testing network products against security requirements, with a general catalogue and one specification per product class. This page explains the scheme and gives a map of product classes to specifications.

> **Status:** Normative baseline, Release 20. TS 33.117 is version 20.2.0 and the product class specifications are versions 20.0.0 to 20.2.0. TR 33.916 describes the methodology and is a report. Many class specifications are short summaries in the supplied set (a few kilobytes each), so this page covers structure and notable test themes only.

## The scheme

The security assurance methodology, [SECAM](glossary.html#g-secam), described in TR 33.916, defines an evaluation scheme for 3GPP network products. It covers an accreditation model and roles, the output of an evaluation and its acceptance by operators, a single assurance level and a security baseline. Each class of product gets a security assurance specification, [SCAS](glossary.html#g-scas).

![Roles and steps of the assurance scheme from specification to evaluation to acceptance. This is an original telcodex.io diagram.](images/secam-flow.svg "The assurance scheme in outline")

## Structure of a SCAS

TR 33.916 explains how a SCAS is written. It has a description of the network product class ([NPCD](glossary.html#g-npcd)), a security problem definition with threats and objectives, and security requirements split into functional requirements, hardening and basic vulnerability testing. Existing requirements from other 3GPP specifications are reused. Each test case in a specification has a name, purpose, preconditions, execution steps, expected results and the expected format of evidence. Threats are catalogued in TR 33.926. A common way to classify such threats is [STRIDE](glossary.html#g-stride); the supplied summaries do not show how it is applied, so no detail is given here.

![A SCAS broken into product class description, problem definition and requirements with tests. This is an original telcodex.io diagram.](images/scas-structure.svg "Structure of a security assurance specification")

## The general catalogue

TS 33.117 is the catalogue of general requirements. It covers protection of service-based interfaces at the transport layer and token verification, data protection, availability and integrity, authentication and authorisation, session protection, event logging, operating system and web server requirements, network device requirements and hardening. It also lists basic vulnerability testing: port and vulnerability scanning and robustness and fuzz testing. Class specifications adapt these items.

## Product classes

| Product class | Specification | Notable test themes |
|---|---|---|
| 4G core control node (MME) | TS 33.116 | adaptations of the catalogue and node-specific tests |
| 4G base station (eNB) | TS 33.216 | algorithm selection, key refresh, bidding-down prevention |
| 5G base station (gNB) | TS 33.511 | air interface protection, policy enforcement, certificates |
| Split 5G base station | TS 33.523 | extra tests for the central and distributed units and their interfaces |
| Access and mobility function | TS 33.512 | AMF-specific requirements |
| User plane function | TS 33.513 | user data protection on N3, N9 and N4; identifier uniqueness |
| Subscriber data function | TS 33.514 | identifier deconcealment and rejection of invalid concealed identifiers |
| Session function | TS 33.515 | policy precedence, charging identifier uniqueness |
| Inter-operator edge proxy | TS 33.517 | separation of material, policy mismatch handling |
| Repository function | TS 33.518 | discovery authorisation, token request checks |
| Exposure function | TS 33.519 | exposure-specific requirements |
| Analytics function | TS 33.521 | data masking, authorisation and model access |
| IMS | TS 33.226 | IMS-specific requirements and tests |
| Femto and its gateway | TS 33.546, TS 33.547 | device authentication, hosting party authentication |
| Common framework core function | TS 33.531 | credentials and nested invocation |

![Product classes arranged in groups: radio, core, interconnect, IMS and femto. This is an original telcodex.io diagram.](images/product-class-map.svg "Product class map")

## Threat catalogue and container products

TR 33.926 captures the common model of a generic network product, generic critical assets, a generic threat catalogue based on the STRIDE method and generic assets and threats for functions in the service-based architecture. Annexes then cover each product class: 4G core and radio nodes, 5G radio nodes including the split forms and femto, many 5G core functions, IMS, the management function and the common framework core function.

TR 33.730 is a study on assurance for container-based products. It asks how those threats and assets and the general test cases apply when a product is delivered as container images with an orchestration platform inside the product boundary. It describes packaging classes from a minimal container product to a platform-ready product and looks for new or modified test cases. As a study, it sets no requirement.

## Where it fits

For the overview of this section see [security and privacy](security.html).

Requirements to be tested come from [5G security architecture](5g-security-architecture.html). Management of test evidence is outside the supplied set. Exposure testing links to [CAPIF and exposure](capif-and-exposure.html), and the analytics tests to [NWDAF and analytics](nwdaf-network-analytics.html).

## In short

- SECAM defines the scheme, SCAS the per-product tests and TS 33.117 the general catalogue.
- Each product class has a short specification built on the catalogue.
- Test cases follow a fixed template with evidence.

## Where to look in the specifications

- TR 33.916 - assurance methodology.
- TS 33.117 - catalogue of general requirements.
- TS 33.116, 33.216, 33.511 to 33.519, 33.521, 33.523, 33.226, 33.546, 33.547 - product class specifications.
