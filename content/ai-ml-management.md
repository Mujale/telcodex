# AI/ML management

When a model is used inside a network, someone has to train it, test it, deploy it, watch it and retire it. TS 28.105 defines how the management system does this for AI/ML in the 5G system, and a phase 3 study extends it. This page walks through the lifecycle and the study topics.

> **Status:** TS 28.105 (version 20.0.0) is normative. TR 28.882 (version 20.0.0) is a study with conclusions and recommendations for normative work. The summary of TS 28.105 states that its class attribute tables and API files were not transcribed, so this page covers concepts only.

## What the specification covers

TS 28.105 gives management capabilities and services for AI/ML across management and orchestration (for example analytics in the management plane), the core (such as the analytics function) and the radio access network. It provides use cases, requirements, an information model, service components and RESTful solution sets for the model lifecycle. It is generic and does not depend on one learning method. It describes learning methods (supervised, semi-supervised, unsupervised and reinforcement), complexity (classic or deep), architecture (centralised, distributed or federated) and continuity (offline or continual).

## The managed capabilities

The management system can control these steps for a model:

- training
- testing
- inference emulation, where behaviour is checked without affecting the live network
- deployment
- inference

For the radio side the specification describes training and inference both in the radio node, or training in the management system with inference in the radio node. The core side has corresponding variants for analytics ([NWDAF](glossary.html#g-nwdaf)). See [NWDAF and analytics](nwdaf-network-analytics.html) for the core view.

![A wheel of lifecycle stages: train, test, emulate, deploy, infer and monitor. This is an original telcodex.io diagram.](images/aiml-lifecycle-wheel.svg "The AI/ML lifecycle managed by the system")

## Where training happens

A recurring question is where the training occurs: on the device, in the radio node, in the management system or at an application server. TR 28.882 touches all of these.

![Four places a model can be trained: device, radio node, management system and application server. This is an original telcodex.io diagram.](images/training-locations.svg "Possible training locations")

## The phase 3 study topics

TR 28.882 covers management support for radio-defined AI/ML use cases and lifecycle improvements. Its main topics are:

- management support for collecting data used to train a model on the device (using beam management as the example use case);
- management support for training a model on the network side in the management system;
- management of vertical [federated learning](glossary.html#g-federated-learning);
- data collection for two-sided models, such as channel state compression with pairing identifiers;
- energy-aware choice of federated learning clients;
- enhanced reinforcement learning training with performance targets;
- model transfer and delivery to the device;
- management support for distributed inference;
- sustainability: energy information for training and inference.

The study ends with conclusions and recommendations for normative work. It builds on TS 28.105, the energy-efficiency specification TS 28.310 (see [energy saving architecture](energy-saving-architecture.html)), the radio AI/ML study TR 38.843 and an earlier phase 2 study.

## Where this fits

Management-plane analytics ([MDA](glossary.html#g-mda)) supply data to the same lifecycle.

AI/ML management is a part of the wider automation picture in [management](management.html) and links to [autonomous networks](autonomous-networks.html) and [closed loops, SON and analytics](closed-loops-sons-and-analytics.html). The application-layer counterpart is [AI/ML enablement layer](aiml-enablement-layer.html).

## In short

- Management defines lifecycle capabilities: training, testing, emulation, deployment and inference.
- Phase 3 adds device-side and network-side training data collection, federated learning topics and sustainability.
- The study's recommendations point to future normative work.

## Where to look in the specifications

- TS 28.105 - AI/ML management.
- TR 28.882 - study on AI/ML management, phase 3.
- TS 28.310 - energy efficiency of 5G (referenced by the study).
