# IMS restoration

What happens to calls and registrations when a part of [IMS](glossary.html#g-ims) stops working? A serving function can crash, a proxy can become unreachable, the policy function behind it can fail or an underlying core function can go down. This page explains the restoration procedures in TS 23.380 and the resiliency study TR 29.867 that asks how to stop a flood of registration attempts after a failure.

> **Status:** TS 23.380 is a Release 20 specification; procedures for the failure of other network elements are noted as not defined in this version. TR 29.867 is a study with seven candidate solutions for a single key issue. Related 5G core restoration is on [restoration and resilience](restoration-and-resilience.html).

## Why restoration exists

The functions involved are the serving and proxy session control functions, called [S-CSCF](glossary.html#g-cscf) and P-CSCF, and the subscriber database, the [HSS](glossary.html#g-hss), that holds the data needed to rebuild state.


IMS stores state: which serving function handles a user, which proxy a device uses and which services are active. When a node that holds this state fails, the network and the device must discover the failure quickly, pick another node and rebuild the state without the user doing anything. The restoration specification defines how.

![A flow showing a failed serving function being detected, a new one being assigned and the registration continuing. This is an original telcodex.io diagram.](images/ims-restoration-flow.svg "Restoring a failed serving function")

## Serving function restoration

The first group covers a failed serving session control function. The procedures are:

- **Registration.** When a device registers and the assigned serving function does not answer, the interrogating function asks the subscriber database for the capabilities needed to assign a new serving function and forwards the request. A reselection indication may be sent, and the subscriber database allows the new serving function to take over.
- **Terminating.** If a call arrives for a user whose serving function has failed, the network re-assigns one and rebuilds what it needs, using restoration information that the subscriber database stores.
- **Originating.** If the device or an application server originates a request and the serving function has failed, the same re-assignment applies.
- **Data backup.** The serving function can back up restoration information in the subscriber database and update it.

The application server side also appears: an application server can be re-selected, using a reselection indication and the subscribe and notify framework.

## Proxy failure recovery

A proxy failure is harder because the device must learn to use another proxy. TS 23.380 gives several options, which differ by access type:

![A diagram of options for recovering from a failed proxy: informing the device, a keep-alive check, subscriber-database based restoration and policy-function based restoration. This is an original telcodex.io diagram.](images/pcscf-failure-options.svg "Options for proxy recovery")

- updating the data session or bearer at the proxy failure;
- informing the device about the failure;
- a keep-alive mechanism so the device notices a failure itself;
- restoration driven by the subscriber database for 3GPP access;
- restoration driven by the policy function;
- variants for wireless local access, for 5G core and for 4G with 5G interworking, plus a clause on how proxy restoration interacts with network-based IP flow mobility (NBIFOM).

## Other failures

The specification also covers recovery after a failure of the service centralisation and continuity application server, with enhanced third-party registration and an enhanced service request. It covers detection of failures of 4G and 5G core functions so that IMS can restore sessions faster, and recovery after a policy function failure, including a bypass procedure.

## The resiliency study

TR 29.867 asks a different question: how to prevent a storm of registrations. If all proxies fail, many devices retry, perhaps at a fixed interval, and an enormous number of requests per minute can arrive after a network-wide failure. The study gives an example with tens of millions of voice subscribers to show the scale. It assesses existing mechanisms, including the restoration procedures, overload control, [unified access control](glossary.html#g-uac) and dynamic extension of registration timers, and finds each limited in some situations.

![A comparison of the seven candidate solutions grouped by whether the device, the proxy or the session function detects the failure. This is an original telcodex.io diagram.](images/ims-resiliency-solutions.svg "Candidate solutions in the resiliency study")

The seven solutions include detecting failure with a back-off timer on the device, notifying the device of a proxy failure through protocol configuration options, release of the data session by the session function, access restriction using a dedicated access category, an indication in session establishment, exceptional handling through configuration options and a mobile-originated recovery variant. The study evaluates and concludes, but they are not normative features. For the 5G core background see [policy control and URSP](policy-control-and-ursp.html), and for the architecture see [IMS architecture and security](ims-architecture-and-security.html).

## In short

- Restoration procedures cover serving function failure, proxy failure, application server failure and policy function failure.
- A separate study looks at stopping mass registration attempts after a failure.
- The resiliency solutions are candidates, not specified features.

## Where to look in the specifications

- TS 23.380: restoration procedures.
- TR 29.867: IMS resiliency study.
- TS 23.527: restoration procedures of the 5G system, covered on the resilience page.
