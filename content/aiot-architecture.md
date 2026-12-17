# AIoT architecture

This page explains how the 5G system is extended to serve [ambient IoT](glossary.html#g-ambient-iot) devices: the functions involved, the ways a reader can connect to the core, the services offered to applications and the application enablement layer built on top. It covers the stage 2 specification TS 23.369, the enablement layer specification TS 23.370 and two second-phase studies.

> **Status:** TS 23.369 and TS 23.370 are Release 20 specifications. TR 23.700-30 (core architecture, phase 2) and TR 23.700-26 (application enablement, phase 2) are informative studies. The enablement layer applies only to the radio-access-node reader; the device reader and autonomous devices are marked not applicable there.

## The building blocks

![A diagram of the ambient IoT function, the data management function, the access network, the device reader, the exposure function and an application. This is an original telcodex.io diagram.](images/aiot-system-architecture.svg "Core functions for ambient IoT")

A new function called the Ambient IoT Function ([AIOTF](glossary.html#g-aiotf)) is the centre of the design. It terminates the dedicated signalling with devices, authorises requests from applications, selects the readers and the radio nodes, triggers the operations and gathers the results. A new data management function ([ADM](glossary.html#g-adm)) handles stored device profiles and application subscription data in cooperation with the unified data repository. The [NEF](glossary.html#g-nef) exposes the service to untrusted application functions, the [NRF](glossary.html#g-nrf) registers the function, and the [AMF](glossary.html#g-amf) takes part when connectivity is indirect.

A reader is the node that actually communicates with the device. Two architectures are described. In the first, an NG-RAN node, possibly one with only AIoT functions, acts as the reader. It can connect to the AIOTF directly or indirectly through the AMF. In the second, a user device acts as the reader and messages travel over RRC to the radio network, then to the AMF, then to the AIOTF. A deployment may use just one of the connectivity options.

## Reference points and interfaces

The reference points are named AIOT1 to AIOT8. They link the device to the function, the radio network to the function, the function to the AMF, the NEF, the NRF and the data management function, and the data management function to the repository and the NEF. The new service-based interfaces are offered by the AIoT function and the data management function, and four existing ones are enhanced. The same style of service-based interface is described on [NF service APIs](nf-service-apis.html).

## Services

![A flow that starts with an application request for inventory, passes through authorisation and reader selection, and ends with aggregated results. This is an original telcodex.io diagram.](images/aiot-services-flow.svg "An inventory request from start to results")

TS 23.369 describes three services.

- **Inventory** discovers and acquires device identifiers in a target area. Filters can limit which devices respond, and the results from several readers can be aggregated.
- **Command** sends an operation instruction, such as read or write, to a device or a group.
- **Uplink application container transfer** lets devices that can send autonomously deliver data to an application.

Supporting capabilities include discovery and selection of readers and radio nodes, assistance information given to the radio network so it can run the operation, device profile management, authorisation of application requests, identifiers and filtering, device location, device context in the AIOTF, registration of autonomous devices, reachability subscription, parameter provisioning and power saving for devices that only transmit autonomously. Each has procedures, including release of a session and indirect delivery through the AMF.

## The enablement layer

TS 23.370 sits between third-party AIoT applications and the system services. Its server acts as an application function towards the core and as an API exposing function in the common API framework described on [CAPIF and exposure](capif-and-exposure.html). It can use services of the enabler layers explained on [SEAL and application enablement](seal-and-application-enablement.html). Its capabilities include scenario-based inventory, where an application names a scenario and provides few parameters, provisioning of application data and device information, presence monitoring, statistical information per device type, history queries and location deviation monitoring.

![A layered picture with applications on top, the enablement layer in the middle and the system AIoT services at the bottom. This is an original telcodex.io diagram.](images/aiot-enablement-layers.svg "Where the enablement layer sits")

Why is such a layer needed? TR 23.700-26 explains: the core returns lists of device identifiers, devices cannot run application clients, and applications think in terms of objects and events such as shipments and counts. Its four key issues cover enhancing the enablement layer, exposing value-added information, provisioning and monitoring presence, and aligning data semantics. It examined 15 solutions.

## Second-phase architecture study

TR 23.700-30 asks what is needed for the device reader option and for devices that send on their own. Its second key issue asks how such a device announces itself, how data reaches the application, how power is saved and how inventory and command should change. Its solutions cover registration (initial, mobility and periodic), data transfer and routing to the application, sensor and time-based collection and configuration or activation.

## In short

- A new AIoT function and a data management function are the core of the architecture.
- Inventory, command and uplink container transfer are the services applications use.
- The enablement layer turns device identifier lists into application-level information.

## Where to look in the specifications

- TS 23.369: architecture, services, procedures and network function services.
- TS 23.370: enablement layer capabilities and workflows.
- TR 23.700-30: phase 2 core architecture study.
- TR 23.700-26: phase 2 application enablement study.
