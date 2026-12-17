# AI/ML enablement layer

Applications that use machine learning need help from the network: finding models, training them across many clients, and getting inference results. 3GPP defines an application-layer enablement service for this, together with an analytics enablement service. This page explains what they offer and what a phase 2 study adds.

> **Status:** TS 23.482 (version 20.3.0) and TS 23.436 (version 20.2.0) are normative Release 20 specifications. TR 23.700-83 is a study that states it is not to be implemented; its solutions are candidates for the normative work. The summaries note that information element and API tables were only read from captions, so detail is limited.

## The enablement idea

The AI/ML enablement service, AIMLE, sits in the application enablement layer built on the service enabler architecture layer, beside the edge enabler layer ([edge computing](edge-computing.html)). It offers common capabilities that vertical and application providers can reuse rather than build themselves. TS 23.482 defines architectural requirements and architectures for use inside a network, outside it, across several operators and while roaming, the functional entities with reference points, and identities.

![Application clients and servers with an AIMLE server and a model repository in the enablement layer. This is an original telcodex.io diagram.](images/aimle-architecture-concept.svg "The AIMLE architecture concept")

## What AIMLE offers

The feature list in TS 23.482 is wide. Grouped, it contains:

- Model handling: retrieval, management, update, performance monitoring and maintenance, assisted model selection.
- Training: model training, horizontal and hierarchical federated learning, vertical federated learning and a training capability evaluation.
- Membership: registration, event subscription and grouping of federated learning members, plus client registration, discovery, selection and participation.
- Task and split operation: task transfer, split AI/ML operation with intermediate node discovery, data management assistance, transfer learning and context transfer.
- Inference: collaborative, direct and hierarchical inference with performance feedback.
- Mobility and federation: roaming service migration, a federated AI/ML service and server discovery.

[Federated learning](glossary.html#g-federated-learning) means models are trained where data lives and only model updates are shared, which suits privacy-sensitive settings.

![Several clients training locally and sharing updates with a server that combines them. This is an original telcodex.io diagram.](images/federated-learning-concept.svg "Federated learning in outline")

## Application analytics

TS 23.436 defines the application data analytics enablement service ([ADAE](glossary.html#g-adae)). It contains an analytics data collection coordination function and an analytics data repository, and defines many analytics types: application performance, slice-specific application performance, location accuracy, service API analytics, edge load, collision detection, energy efficiency of the data network, and detection of degradation in model performance. Its slice-specific analytics link to [network slicing](network-slicing.html), and the core counterpart is described in [NWDAF and analytics](nwdaf-network-analytics.html).

## The phase 2 study

TR 23.700-83 builds on both specifications. It defines eight key issues and groups solutions into model inference with exposure and feedback, performance monitoring and maintenance, cross-network support including roaming and federation, split AI/ML pipelines with multi-client pipelines and relays, hierarchical deployments with edge training and discovery, and sample alignment for vertical federated learning. It also introduces reference points for the enhanced architecture and evaluates deployment scenarios and business relationships before conclusions.

![A model split across a device, an edge relay and a server in a pipeline. This is an original telcodex.io diagram.](images/split-ai-pipeline.svg "A split AI/ML pipeline")

## Related pages

Lifecycle control at the management level is described in [AI/ML management](ai-ml-management.html); the overview is in [AI and analytics](ai-and-analytics.html). The vertical use of such services is discussed in [verticals](verticals.html). The exposure function ([NEF](glossary.html#g-nef)) that supplies core data is described on [core and exposure](core.html).

## In short

- AIMLE provides model, training, membership and inference services to applications.
- ADAE provides application-layer analytics.
- The phase 2 study lists key issues and candidate solutions but is not normative.

## Where to look in the specifications

- TS 23.482 - AI/ML enablement service architecture and flows.
- TS 23.436 - application data analytics enablement service.
- TR 23.700-83 - study on application layer support for AI/ML services, phase 2.
