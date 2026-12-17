# NWDAF and network analytics

Analytics in the 5G core turns data from network functions into statistics and predictions that other functions use to act. This page explains the architecture, the model lifecycle ideas and a study on user plane data, plus the security checks defined for the analytics function.

> **Status:** TS 23.288 is normative (version 20.2.0). Its summary notes that large input and output tables were only sampled, so detail here is limited. TR 23.700-04 is a study: solutions are alternatives and many carry open notes. TS 33.521 and TR 33.785 are security items mentioned only in outline.

## The analytics architecture

TS 23.288 centres on the network data analytics function, [NWDAF](glossary.html#g-nwdaf). It can gather data from the access and mobility function, session function, user plane function, policy function, subscriber data functions, application functions, repository and management. Supporting functions include a data collection coordination function, a messaging framework adaptor, an analytics data repository and the exposure functions. The specification gives the reference architecture, a functional description, procedures per kind of analytics and service definitions.

![A loop where data from network functions flows into an analytics function whose output feeds policy and management. This is an original telcodex.io diagram.](images/analytics-loop.svg "The analytics loop")

## Accuracy, feedback and models

The specification defines terms that show how analytics is meant to be consumed responsibly: analytics accuracy information, analytics feedback information (what consumers did with earlier analytics), labels that state the goal of supervised training, and accuracy figures for models. [Federated learning](glossary.html#g-federated-learning) and its horizontal and vertical forms are also defined. Together they describe a lifecycle in which a model is provisioned, used, monitored for accuracy and updated.

![Stages of a model lifecycle from data collection through training, deployment, monitoring and update. This is an original telcodex.io diagram.](images/ml-model-lifecycle.svg "A model lifecycle in outline")

## Exposure and consumers

Analytics results can be exposed to applications through the exposure function. A prominent consumer is the policy function ([PCF](glossary.html#g-pcf)), which can base decisions on analytics (see [policy control and URSP](policy-control-and-ursp.html)). The application layer has its own analytics enablement service; see [AI/ML enablement layer](aiml-enablement-layer.html). Management-side analytics are discussed in [closed loops, SON and analytics](closed-loops-sons-and-analytics.html).

## A study on user plane data

TR 23.700-04 has two work areas. The first asks whether and how to standardise transfer of standardised data over the user plane for collecting device data for AI/ML on the radio side, where the model trains on the device. The second asks how to improve core analytics for user plane performance. Key issue 1 covers device data collection over the user plane (with many alternative solutions), and key issue 2 covers AI/ML-assisted user plane traffic analytics. Requirements include operator control over starting, stopping and managing data collection, full visibility of the data, and no roaming support in that release. The report closes with interim agreements and conclusions. Security aspects for these key issues appear in [security for new services](security-for-new-services.html).

![A device sending collected data over the user plane to a collection server under operator control. This is an original telcodex.io diagram.](images/ue-data-collection-concept.svg "Device data collection concept")

## Security of the function

Security assurance work covers the analytics function: TS 33.521 sets test cases for it, with items such as data masking, authorisation by analytics identifier and access control for ML models. TR 33.785 studies the security of device data collection for AI/ML. See [security assurance (SCAS)](security-assurance-scas.html).

## In short

- The analytics function gathers data, produces analytics and exposes it with accuracy information.
- Models have a lifecycle with provisioning, monitoring and update.
- A core study looks at device data collection and traffic analytics over the user plane.

## Where to look in the specifications

- TS 23.288 - architecture enhancements for network data analytics services.
- TR 23.700-04 - core network enhanced support for AI/ML, phase 2.
- TS 33.521 - security assurance for the analytics function; TR 33.785 - security of device data collection.
