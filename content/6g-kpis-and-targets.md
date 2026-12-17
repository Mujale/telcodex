# 6G KPIs and targets

The 6G radio study sets out the performance measures that proposals will be judged against. This page walks through each one in plain words: what it measures, the study target, and the scenario it is tied to. Every figure here is a study target from TR 38.914, not a commitment or a launch specification.

> **Status:** Study level (TR 38.914, Release 20, version 20.1.0). The targets combine values that ITU-R work is expected to use with extra requirements that 3GPP sets for itself. The study says that deployment scenarios used for evaluation do not mandate deployments.

## Speed and capacity

Peak data rate is the highest rate a single user could reach under ideal conditions. The study gives minimum targets of 36 Gbit/s downlink and 18 Gbit/s uplink, derived on the assumption of 600 MHz of bandwidth, although that bandwidth is only an assumption and not a requirement in its own right. Peak spectral efficiency is 60 bit/s/Hz downlink and 30 bit/s/Hz uplink. User experienced rate is measured at the 5th percentile, so it describes the weaker end of users: in the dense urban scenario, 300 Mbit/s downlink and 50 Mbit/s uplink. Average spectral efficiency and area traffic capacity use scenario-specific tables, for example a downlink area capacity target of 40 Mbit/s per square metre in the indoor hotspot.

![Nine boxes with the headline KPI study targets. This is an original telcodex.io diagram titled Headline KPI study targets.](images/kpi-targets-overview.svg "Headline KPI study targets from the radio study")

## Delay and reliability

User plane [latency](glossary.html#g-latency) has two classes: 4 ms for a class labelled IC and 1 ms for a class labelled HRLLC, measured unloaded with small packets. Control plane latency, from idle to the start of continuous data transfer, is 20 ms. Reliability is the probability of delivering a 32-byte layer 2 packet within 1 ms at the cell edge, with a target of 1 minus 10 to the power of minus 5, evaluated in an indoor factory.

![A bar chart of the three latency study targets: 20 ms, 4 ms and 1 ms. This is an original telcodex.io diagram titled Latency study targets.](images/kpi-latency-reliability.svg "Latency targets from the radio study")

## Density, mobility and bandwidth

Connection density is 10^6 devices per square kilometre in the urban massive connection scenario. Mobility is organised in classes from stationary to aircraft speed, with normalised uplink rates for several speeds, and a mobility interruption target of 0 ms between transmission points of one base station. Maximum aggregated bandwidth must be at least 400 MHz, and the design is expected to scale in bandwidth.

## Position, energy and the rest

Horizontal [positioning accuracy](glossary.html#g-positioning-accuracy) at the 90th percentile is 0.75 m in the indoor factory and 6 m in urban macro, with a vertical accuracy target of 3 m as a 3GPP internal KPI. For [energy](energy-and-sustainability.html), the study measures relative energy use or savings at zero load and at partial load rather than a single number. A composite requirement checks that at least 90% of users in a cell meet rate, delay and success probability at once, which the study uses for immersive communication. Sensing has its own table of detection probability, false alarm probability, localisation and velocity accuracy; see [sensing](isac.html). AI and resilience requirements are stated as capabilities, namely support for AI for the network and the network for AI, and continued operation after disruption.

## Coverage as link budget

Coverage is expressed as maximum coupling loss, the difference between maximum transmit power and receiver sensitivity. Basic coverage targets 143 dB and extended coverage 153 dB, each with its own data-rate assumption. The study also wants the existing mid-band site grid reused at around 7 GHz with comparable coverage. [MaxCL](glossary.html#g-maxcl) is explained in the glossary.

![Three boxes: basic coverage, extended coverage and the assumptions. This is an original telcodex.io diagram titled Coverage study targets.](images/kpi-coverage-maxcl.svg "Coverage study targets expressed as maximum coupling loss")

## How to use these numbers

Quote a KPI together with its scenario and say it is a study target. Pair this page with [deployment scenarios](6g-deployment-scenarios.html), which define the environments, and with [usage scenarios](6g-usage-scenarios.html) for the service side. A [KPI](glossary.html#g-kpi) is only meaningful with the conditions attached, and many values here are listed per scenario.

## In short

- Peak rates 36 and 18 Gbit/s, spectral efficiency 60 and 30 bit/s/Hz, at least 400 MHz bandwidth.
- Latency 4 ms, 1 ms and 20 ms control plane; reliability 1 - 10^-5 for 32 bytes in 1 ms.
- Coverage targets of 143 dB and 153 dB MaxCL; all are study targets.

## Where to look in the specifications

- TR 38.914 clause 5.1 - all KPI definitions and tables.
- TR 38.914 clause 5.1.20 - the coverage link-budget method.
- TR 38.914 clause 1 - how the targets relate to ITU-R work.
