# Energy and sustainability

Energy is moving from a background concern to a design criterion. The supplied 3GPP material treats it in three ways: as something a service can be judged and adjusted by, as a performance indicator for the radio, and as a set of tools for saving energy in networks and devices. This section explains each and points to the detailed page.

> **Status:** Study level for the service-criteria work (TR 22.883, Release 20) and the 6G requirements in TR 22.870 and TR 38.914. The energy-efficiency specifications used in the architecture and management pages are Release 20 normative baseline or study reports, as labelled on the next page.

![Where the energy section sits in the learning path. This is an original telcodex.io diagram titled Where this section fits in the learning path.](images/path-energy.svg "You are in stage C: intelligence and operations")

## Energy as a service criterion

The Release 20 study on energy efficiency as a service criterion looks at exposing energy-related characteristics to authorised users, at adjusting a delivered service when those characteristics change, and at the security, charging and privacy sides of both. Energy-related characteristics include consumption, the mix of energy supply, carbon footprint and energy availability. Use cases cover options that save energy in the device, adjusting service to the energy supply mix, showing end-to-end consumption and carbon-equivalent information, exposing a subscriber's carbon footprint, tolerating lower quality to save energy, delivering non-time-critical content in a greener way, and informing devices about network energy characteristics. The report ends with consolidated requirements and potential KPIs.

![Six boxes naming the topics of the energy study. This is an original telcodex.io diagram titled Energy as a service criterion.](images/energy-requirements-map.svg "Energy as a service criterion, topics in the Release 20 study")

## 6G requirements on energy

The 6G use case study lists thirteen consolidated energy requirements. They include energy-aware service options based on carbon-equivalent information, sharing energy and emission data with third parties that are allowed to see it, combined network-plus-device energy gains compared with 5G, device energy saving based on traffic and task offloading, an energy preference setting, slice-level energy credit limits, energy reduction through cooperating devices, AI-assisted energy optimisation in operations, energy estimation for one-to-many services and collection of energy-supply data from an external system. The study ties them to sustainability goals and to the carbon trajectory work of other bodies; the page does not restate those targets.

## The radio side

The radio study names energy efficiency of the network and the device as a target. Its KPI is deliberately relative: energy consumption or saving is evaluated at zero load and at a partial load rather than as a single absolute number, and effects on communication performance may be reported. A related definition appears in the management specification, which describes energy efficiency as performance divided by energy consumption.

![Three boxes for energy consumption, energy efficiency and the radio KPI. This is an original telcodex.io diagram titled Energy efficiency as a ratio.](images/energy-kpi-concept.svg "Energy efficiency as a ratio")

## How the pages fit

[Energy saving architecture](energy-saving-architecture.html) covers the service and application-layer architecture for energy information, the energy-aware policy work in the core, the management KPI framework, energy-saving states and a media energy study. Related items elsewhere: [5G system architecture](5g-system-architecture.html) lists energy efficiency and saving among the architecture features, and [KPIs and targets](6g-kpis-and-targets.html) lists the radio KPI. Management-side energy handling will be covered with the [management pages](management.html), and [charging for new services](charging-for-new-services.html) covers charging aspects of energy-driven service changes.

## Terms

The glossary defines [EIF](glossary.html#g-eif), [energy efficiency](glossary.html#g-energy-efficiency) and [KPI](glossary.html#g-kpi).

## In short

- Energy is treated as a service criterion, a radio KPI and a set of savings tools.
- The 6G use case study lists thirteen consolidated energy requirements.
- The radio KPI is relative, evaluated at zero and partial load.

## Where to look in the specifications

- TR 22.883 clauses 5 and 6 - use cases, consolidated requirements and KPIs.
- TR 22.870 clause 14.1.1.4 - consolidated 6G energy requirements.
- TR 38.914 clause 5.1.15 - energy efficiency KPI.
