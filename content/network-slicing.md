# Network slicing

A network slice is a separate logical network, with capabilities of its own, built on shared infrastructure. Slicing lets one operator serve very different needs, such as a media service and an industrial control service, with different treatment for each. This page follows slicing through the requirements, the core and the application layer.

> **Status:** Mixed. Slicing in the 5G system is normative baseline (TS 23.501, 23.502, 23.503). TS 23.435 is a Release 20 specification. TR 26.941 is a study with conclusions and recommendations. The supplied sources contain no 6G-specific slicing design.

## The idea in one paragraph

A slice instance bundles the function instances and resources, on the control and user side, that together give an agreed behaviour. A device can use more than one slice at a time, each identified by an [S-NSSAI](glossary.html#g-s-nssai). The stage 1 requirements in TS 22.261 describe slicing as a service requirement, and the architecture and policy specifications describe how it is realised. See [service requirements baseline](service-requirements-baseline.html) and [5G system architecture](5g-system-architecture.html).

![Three slices of different shape stacked over shared infrastructure. This is an original telcodex.io diagram.](images/slice-concept-layers.svg "Slices as logical networks over shared resources")

## Slices and policy

Slice choice starts in the device. [URSP](glossary.html#g-ursp) rules (see [policy control and URSP](policy-control-and-ursp.html)) map an application to a slice. The network then selects functions for that slice, and the [policy function](glossary.html#g-pcf) can apply slice-related limits such as data rate caps for a slice. The slice management side creates and changes slice instances; see [provisioning, slices and onboarding](provisioning-slices-onboarding.html).

## Exposing slice capabilities to applications

TS 23.435 defines network slice capability enablement for the application layer, built on the service enabler architecture layer. A server in this layer exposes slice-related capabilities that come from management services and from core services such as the exposure function, the analytics function and the slice admission control function. Applications supply policies made of a trigger and an action, and the server aligns them with the operator's own policy and with a service agreement. The business models allow the provider to be an operator, an edge or cloud provider or a vertical customer. Shared radio networks and national roaming let one provider offer slices using the resources of several operators. The summary notes that detailed parameter tables were only read from captions, so detail is limited.

![An application server calling a slice enablement server which uses management and core services. This is an original telcodex.io diagram.](images/slice-exposure-concept.svg "Slice capability exposure to applications")

## Slices for media services

TR 26.941 studies what 5G media streaming needs from slicing. It covers slice selection through URSP, network-initiated slice replacement without application influence, and replacement requested by the application function through the policy function or through the exposure function. It also looks at service continuity for flows that move between slices and at orchestration and exposure of slice capabilities. The key issues include provisioning a policy template for several slices, dynamic slice selection, discovery of the policy application function, interoperability between application functions, bootstrapping an application on a slice and a temporary slice change for one device. The report ends with conclusions and recommendations for normative work. For the media context see [media and XR](media-and-xr.html).

![Steps of replacing a slice for a media flow while keeping service going. This is an original telcodex.io diagram.](images/slice-replacement-flow.svg "Slice replacement for a media flow")

## Why slicing matters for later features

Slicing links to several other pages: [edge computing](edge-computing.html) places functions near users, [charging for new services](charging-for-new-services.html) and [5G converged charging](5g-converged-charging.html) include slice-level charging, and the [AI and analytics](ai-and-analytics.html) section uses slice-specific analytics.

## In short

- A slice is a logical network over shared resources, chosen through device rules and network selection.
- Slice capabilities can be exposed to applications through an enablement layer.
- The media study recommends work on slice replacement and flow migration.

## Where to look in the specifications

- TS 22.261 - slicing as a service requirement.
- TS 23.435 - network slice capability exposure for the application layer.
- TR 26.941 - network slicing extensions for 5G media services.
- TS 23.502 and TS 23.503 - slice handling in procedures and policy.
- TS 28.531 - slice management (see the management section).
