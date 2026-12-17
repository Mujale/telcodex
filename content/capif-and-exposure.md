# CAPIF and exposure

Operators open their networks to outside applications through programming interfaces. The common API framework, CAPIF, gathers the parts every such interface needs, such as who may call, how an interface is published and how calls are logged, so each individual interface does not repeat them. This page explains the roles, the lifecycle of an interface and the related studies.

> **Status:** Mixed. TS 23.222 and TS 33.531 are normative (Release 20). TR 23.700-43, TR 23.947, TR 33.700-23 and TR 28.888 are studies or informative reports. TR 23.700-43 is only a short summary in the supplied set, so its detail is limited. TR 23.947 states that it is informative and is not to be implemented.

## The problem CAPIF solves

Without a common framework, every northbound interface would define its own way of registering callers, finding interfaces and checking permissions. CAPIF defines one functional model for this, independent of what the interfaces carry. It can be hosted by a public or a non-public network and is independent of the radio access used. Exposure through the [NEF](glossary.html#g-nef) is the best-known user of the framework, and exposure of management services follows the same idea.

## Roles in the framework

TS 23.222 defines a set of roles:

- The [API invoker](glossary.html#g-api-invoker) is the application that calls an interface.
- The [API exposing function](glossary.html#g-aef) hosts service interfaces and is the entry point for calls. It enforces access rules at run time.
- The API publishing function publishes interface information to the core function.
- The API management function lets the provider administer and monitor the interfaces.
- The [CAPIF](glossary.html#g-capif) core function onboards invokers, registers provider functions, keeps the registry and issues authorisation.
- The resource owner and its function matter in resource-owner-aware access, where the owner of a resource must approve the call.

![Roles in the framework: invoker, core function, exposing function, publishing function and management function. This is an original telcodex.io diagram.](images/capif-roles.svg "Roles in the common API framework")

## The interface lifecycle

The specification describes procedures in a natural order. First an invoker is onboarded and later offboarded. A provider publishes an interface, can update or unpublish it, and invokers discover what is available. Event subscription and notification keep both sides informed. Authentication, security method negotiation and authorisation precede calls, followed by logging, charging, monitoring and auditing. Further procedures cover access control and exposure policy, roaming policy, topology hiding, dynamic routing, authorisation revocation and interconnection between framework deployments.

![A left to right flow from onboarding through publishing, discovery, authorisation, invocation and logging. This is an original telcodex.io diagram.](images/api-lifecycle-flow.svg "The life of a northbound API")

## Studies around the framework

- TR 23.700-43 (study on the fourth phase) defines seven key issues and fourteen solutions. The issues include stopping access for an invoker with changed status, richer administration and analytics, certificate unavailability, knowing whether an exposing function is up, roaming control and serving area. The supplied summary is short.
- TR 23.947 gives developer guidance on combining CAPIF, the edge enabler layer ([edge computing](edge-computing.html)) and the service enabler architecture layer. It includes example use cases, role mapping and multi-domain considerations.
- TR 33.700-23 studies security for the fourth phase: group authorisation for invokers deployed in a device, security for open discovery, purpose-based authorisation, certificate unavailability and location security. TS 33.531 is the security assurance specification for the core function with test cases for items such as onboarding credentials and nested invocation.
- TR 28.888 studies enhanced exposure of management services to external consumers, including authorisation using CAPIF, access control on notifications and transformation of information.

## Layers of exposure

The same common framework can sit above the core exposure function, the edge enabler layer, application enablers and management exposure, which is why this page is both a core and a management topic. See [network slicing](network-slicing.html) for slice exposure and [SBMA management architecture](sbma-management-architecture.html) for management services. Security is expanded in [security for new services](security-for-new-services.html), and charging of API usage in [IMS and API charging](ims-and-api-charging.html).

![Layers of exposure from core to edge to management sitting under one common framework. This is an original telcodex.io diagram.](images/exposure-layers.svg "Where the common framework sits")

## In short

- CAPIF gives northbound interfaces one shared way to register, publish, discover and authorise.
- The framework has defined roles and a clear lifecycle.
- Phase 4 studies and security studies are not yet normative.

## Where to look in the specifications

- TS 23.222 - functional architecture and information flows for CAPIF.
- TR 23.700-43 and TR 23.947 - phase 4 study and developer guidelines.
- TR 33.700-23 and TS 33.531 - security study and security assurance specification.
- TR 28.888 - exposure of management services.
