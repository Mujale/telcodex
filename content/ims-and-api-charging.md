# IMS and API charging

Two kinds of services have charging specifications of their own: multimedia sessions on the IP multimedia subsystem, and the programming interfaces that the network exposes to outside applications. This page explains both and a short study on charging for a common API framework.

> **Status:** Normative baseline, Release 20: TS 32.260 (version 20.1.0) and TS 32.254 (20.0.0). TR 28.891 (version 20.0.0) is a short study. The summaries note that large per-node tables were sampled, so this page describes concepts only.

## IMS charging

TS 32.260 defines offline, online and converged charging for the IP multimedia subsystem ([IMS](glossary.html#g-ims)) (see [IMS, voice and messaging](ims-voice-messaging.html)). Its main ideas include:

- Charging method selection and finding the addresses of the charging functions.
- Correlation: identifiers that tie records of one session together across nodes and operators, including the IMS charging identifier, the related identifier, access network charging identifier and operator identifiers.
- Handling of session description protocol information in charging.
- Trigger conditions and capturing location at session release.
- Support for real-time tariff information.
- Identifying the served user.
- A single charging session when an application server or access transfer function acts as a back-to-back user agent.
- Roaming set-ups for voice on IMS, both with breakout in the visited network and routed home.
- Network-provided location and time zone information.
- Transit functions and service continuity charging.

The nodes involved include the call session control functions, application servers, gateways, border and breakout functions and media resource functions, each with its own record content.

![IMS nodes sending charging requests to the charging function and correlating sessions with identifiers. This is an original telcodex.io diagram.](images/ims-charging-concept.svg "IMS charging concept")

## Northbound API charging

TS 32.254 defines charging for the exposure function's northbound interfaces. It builds on the T8 interface of the older exposure function and on the exposure function in the 5G core. Topics are:

- which northbound API procedures are chargeable,
- support in the exposure function for AI/ML related procedures,
- offline charging with records for the older exposure function,
- online charging for the older function using credit control,
- converged charging for the exposure function and for the common framework ([CAPIF](glossary.html#g-capif)) core function over Nchf,
- trigger conditions for records, information elements and feature negotiation,
- charging of virtual network group management.

![An application calling an exposed interface while charging requests flow to the charging function. This is an original telcodex.io diagram.](images/api-charging-concept.svg "API charging concept")

See [CAPIF and exposure](capif-and-exposure.html) for the framework itself.

## The CAPIF phase 3 study

TR 28.891 studies how converged charging supports the common framework enhancements. Its work is split into three topics, and each moves from use cases through key issues and proposed solutions to an assessment and a closing conclusion. Its scope covers charging for service interface instantiation and multi-provider interoperability, and for authorisation and authentication of invokers. It notes that a new reference point connects the core functions of different providers and trust domains, and that the study looks at how charging should work across such cooperating providers. The summary is short, so the detail is limited.

## Where these fit

Both topics rely on the [CHF](glossary.html#g-chf) and the converged charging service described in [5G converged charging](5g-converged-charging.html) and the umbrella in [charging architecture](charging-architecture.html). Charging for voice-related satellite scenarios is in [charging for new services](charging-for-new-services.html).

## In short

- IMS charging uses correlation identifiers and method selection to join records across nodes.
- Northbound API charging covers the exposure function and the common framework core function.
- A short study looks at charging for multi-provider exposure.

## Where to look in the specifications

- TS 32.260 - IMS charging.
- TS 32.254 - exposure function northbound API charging.
- TR 28.891 - charging aspects of CAPIF phase 3.
