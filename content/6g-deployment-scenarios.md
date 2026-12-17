# 6G deployment scenarios

A KPI only means something in a place. The radio study therefore defines fourteen deployment scenarios, from a small indoor office to a single very large cell, and gives each a carrier frequency, a bandwidth, a layout and a user mix. This page explains them in groups so you can match a KPI to the environment it was written for.

> **Status:** Study level (TR 38.914). The scenarios exist to evaluate the design; no operator is required to deploy them. Carrier frequencies are proxies used for simulation; one of them is explicitly pending an ITU-R decision.

## The fourteen scenarios

![Fourteen boxes naming the evaluation scenarios, from indoor hotspot to single cell with large coverage.](images/scenario-map.svg "The evaluation scenarios in the radio study")

They fall into four families. **Dense and local:** indoor hotspot, dense urban, urban macro, sub-urban macro, urban grid and indoor factory. **Wide area:** rural, extreme long-distance coverage in low-density areas, urban coverage for massive connection and a single cell with large coverage. **Moving users:** high speed train and highway. **Beyond the ground:** air-to-ground, serving commercial aircraft, and [non-terrestrial networks](glossary.html#g-ntn).

## What the scenarios describe

Each scenario table lists the carrier options, the aggregated bandwidth, the base station layout (inter-site distance, antenna height), the number of antenna elements, how users are distributed between indoor and outdoor, and their speed. For example:

- **Indoor hotspot:** an open office with 12 transmission points about 20 m apart, users indoors at 3 km/h.
- **Dense urban:** macro cells with optional micro cells, 200 m macro spacing and a mix of indoor and car users.
- **Rural:** large cells with spacing of about 1.7 km or 5 km, with fast vehicles. The study notes that many rural sites are low-band only.
- **High speed train:** a linear layout with remote radio units along the track, up to 500 km/h.
- **Air-to-ground:** upward-pointing cells with a range of about 100 km, speeds up to 1500 km/h and altitude up to 15 km.
- **Non-terrestrial:** orbits from very low to geostationary, with transparent or regenerative payloads, and carrier options up to the 20 and 30 GHz range.
- **Indoor factory:** used for reliability, positioning and sensing evaluation, with sparse or dense clutter and low or high base station heights.

![A bar chart of top user speeds: indoor hotspot, rural, highway, train and air-to-ground.](images/scenario-mobility-speeds.svg "Maximum user speeds by scenario")

## Frequency proxies

The study uses carrier frequencies around 700 MHz, 2 GHz, 4 GHz and 7 GHz as proxies, drawn from existing World Radiocommunication Conference ranges. A frequency around 15 GHz is included in the study but pending confirmation from ITU-R, and a few scenarios also list around 30 GHz. Bandwidth is never scaled up from a smaller simulation, and typical antenna configurations are to be used. Use [spectrum bands and coexistence](spectrum-bands-and-coexistence.html) for what is and is not confirmed about spectrum.

![A logarithmic frequency ruler with the proxy carriers and the 15 GHz item flagged as pending.](images/scenario-frequency-bands.svg "Carrier frequency proxies used in the scenarios")

## Using the scenarios

When you read a [KPI](glossary.html#g-kpi) target on the [KPIs and targets](6g-kpis-and-targets.html) page, find its scenario here. Reliability and positioning use the indoor factory, connection density uses urban coverage for massive connection, and the mobility classes use the highway, train and air-to-ground environments. The [NTN pages](ntn-3gpp.html) take the non-terrestrial scenario further, and the [sensing pages](isac.html) use the indoor factory and urban macro for sensing targets. A [gNB](glossary.html#g-gnb) in a scenario table is simply a transmission point with antennas, not a product.

## In short

- Fourteen scenarios in four families, used to evaluate proposals.
- Frequencies are proxies; 15 GHz is pending ITU-R.
- Scenarios do not mandate deployments.

## Where to look in the specifications

- TR 38.914 clause 4 - scenario tables 4.1-1 to 4.14-1 and common notes in 4.0.
- TR 38.914 clause 5.1 - how KPIs refer to scenarios.
