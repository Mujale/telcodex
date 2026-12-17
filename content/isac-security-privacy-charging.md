# Security, privacy and charging for sensing

A network that senses its surroundings creates new risks and new things to bill for. Radio echoes can reveal people who do not know they are observed, attackers can fake echoes, and operators need a clear way to charge a sensing consumer. This page summarises the two Release 20 studies that look at those questions, together with the relevant requirements in the stage 1 text.

> **Status:** Both studies (TR 33.777 for security and privacy, TR 28.893 for charging) are informative and cover gNB-based sensing of aerial objects only. Several of the problems below have solutions only on paper, and two of them have no solution at all in the study.

## The security study

TR 33.777 builds on the architecture in [ISAC architecture](isac-architecture.html) and takes the 5G security framework (see [5G security architecture](5g-security-architecture.html)) as the baseline. It defines five key issues.

![A map of five sensing threats: unauthorised service use, tampering with operations, privacy leakage, active attacks and unauthorised passive sensing. This is an original telcodex.io diagram.](images/sensing-threat-map.svg "Five threat areas for sensing")

1. **Authorisation and exposure.** Who may invoke sensing, revoke it and receive results. Threats include unauthorised access and tampering, injection, sniffing or replay between the consumer and the network. Potential requirements: mutual authentication, integrity, confidentiality and replay protection and authorisation of each request.
2. **Security of operations.** The same protections are needed between the [sensing entity](glossary.html#g-sene) and the [sensing function](glossary.html#g-senf), including when the exposure function selects the sensing function or when the function revokes a service.
3. **Privacy.** Sensing may gather and reveal information on things or people who do not know they are observed. The study asks for a way to reduce the privacy threat and notes that some measures may lie outside 3GPP.
4. **Active attacks.** An attacker could generate signals that imitate or hide an aerial object, which would hurt reliability for applications such as air traffic management. The potential requirement is that the sensing system mitigates such attacks. The study has no solution for it.
5. **Unauthorised passive sensing.** A receiver near the operator's sensing signals could exploit them without being noticed. The study states that it does not examine feasibility and has no solution yet.

### Solutions where the study has them

For authorisation it describes seven approaches. Examples are mutual certificate-based authentication between the exposure function and the application with an OAuth token, token issuance by the repository function, a two-level scheme that checks service access at the exposure function and local policy at the sensing function, and reuse of existing 5G clauses for internal and external consumers. For the connection between sensing entity and sensing function there are five approaches, such as [network domain security](glossary.html#g-nds-ip), IPsec and DTLS, and protection depending on the transport. For privacy, the study proposes data minimisation and avoidance of unnecessary collection. See [5G security architecture](5g-security-architecture.html) for the mechanisms that these solutions reuse.

## The charging study

TR 28.893 follows the stage 1 statement that sensing must be chargeable, for example based on [KPIs](glossary.html#g-kpi) and duration. It names two business roles: the operator that provides the service and the sensing service consumer that uses it. In every use case the consumer is the charged party and the operator is the charging party.

![A flow showing a sensing request creating charging events for the request, the data, the achieved quality and a cancellation. This is an original telcodex.io diagram.](images/sensing-charging-flow.svg "Charging events around a sensing request")

The study covers five use cases:

- charging for the request and the result;
- charging that depends on performance parameters such as accuracy and detection probabilities (which the text notes may be informational instead of billable units);
- charging for sensing data, duration or volume;
- charging when the request is cancelled by the application or the network;
- charging tied to a quality target, where the sensing function evaluates whether the target was met.

Each use case leads to key issues about where the charging trigger function sits and which information it needs, followed by solutions (ten in the first topic) and an evaluation. A second topic covers [converged charging](glossary.html#g-converged-charging) for applications that use sensing. The general charging concepts are on [charging architecture](charging-architecture.html) and [charging for new services](charging-for-new-services.html).

## Privacy in the requirements

The stage 1 text, summarised on [ISAC service requirements](isac-service-requirements.html), asks for protection of identifiable information, limited exposure of results and consent before a result is linked with a subscriber. It also asks for KPIs that work where consent can and cannot be obtained.

## In short

- The security study defines five key issues; two (active attacks and passive sensing) have no solution yet.
- Authorisation solutions mostly reuse existing 5G token and transport protections.
- The charging study gives five use cases, with the consumer as the charged party.

## Where to look in the specifications

- TR 33.777: key issues, solutions for authorisation, entity-to-function security and privacy, conclusions.
- TR 28.893: sensing charging use cases, solutions and recommendations.
- TS 22.137 clauses 5.2.4 and 5.2.5: the requirements behind them.
