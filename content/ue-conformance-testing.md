# UE conformance testing

A requirement is only useful if it can be tested. UE conformance specifications explain how a device is shown to meet the radio requirements: the common test environment, which tests apply to which device, how test points are chosen and how tolerances are treated. This page walks through that chain for NR.

> **Status:** Normative baseline, Release 20 (TS 38.508-1, 38.508-2, 38.521-1, 38.521-3, 38.522 and TR 38.905). The supplied summaries condense large test-point tables and one RF test part is very large, so this page covers structure only.

![Four layers: applicability, test cases, test points and common environment. This is an original telcodex.io diagram titled Conformance building blocks.](images/conformance-pyramid.svg "Conformance building blocks")

## The common test environment

TS 38.508-1 defines the common test environment, test equipment requirements and reference conditions. It includes test frequencies for FR1, FR2, aggregation and dual connectivity, reference system configurations and simulated cells, test states for the device, generic and auxiliary procedures, default radio and core messages, and separate environments for RF, signalling and RRM tests. It also includes special set-ups for vertical devices, satellite access and air-to-ground positioning, and for sidelink. Its companion, TS 38.508-2, defines the capability declaration tables, known as the implementation conformance statement.

![Four steps of a test set-up. This is an original telcodex.io diagram titled A test set-up.](images/test-setup-concept.svg "A test set-up, concept only")

## RF test cases

TS 38.521-1 holds RF conformance tests for frequency range 1, and TS 38.521-3 holds those for interworking, covering aggregation across ranges and dual connectivity of LTE and NR. The tests mirror the requirements chapters: transmit power, how power changes over time, signal quality, emissions, beam correspondence, and receiver tests such as sensitivity, maximum input level, selectivity and blocking. The text explains how a test requirement is derived from a minimum requirement by adding a test tolerance, along with fall-back rules and the notation for clauses, see [UE radio requirements](nr-ue-rf.html).

## Which tests apply

TS 38.522 states which test cases apply to a given device based on its declared capabilities. Depending on what the vendor declares, each test is either always run, run only under a condition, or skipped. It covers FR1 and FR2 standalone, interworking, performance tests, RRM tests and satellite access. The [RRM](glossary.html#g-rrm) requirements the tests check are on the [RRM page](nr-rrm.html).

![Five steps from declaring capabilities to judging results. This is an original telcodex.io diagram titled Which test applies?.](images/applicability-flow.svg "Which test applies, concept only")

## How test points are derived

A device cannot be tested at every band, bandwidth and allocation. TR 38.905 stores the reasoning for choosing test points: dimensions of selection, rules for single carrier, aggregation, uplink MIMO, supplementary uplink, vehicle sidelink, reduced capability, transmit diversity, shared spectrum and air-to-ground, analysis of additional reductions and emissions per signalling value, rules for reference sensitivity with aggregation, and rules for FR2, EN-DC and NTN. It also describes deriving satellite ephemeris with a free open-source tool.

## The tolerance principle

The minimum requirements ignore measurement uncertainty, so tolerances are added to relax them into test requirements, following a shared-risk principle. This is why a test limit can differ from the requirement text, and it applies equally to base stations; see [base station radio requirements](nr-base-station-rf.html) and the [radio feature families](nr-radio-feature-families.html) map.

## Why it matters for 6G

The radio study asks that conformance requirements apply on all deployment bands and that features are designed so UE and base station tests are feasible, with a streamlined framework and a reasonable test set. That goal draws on the experience described here. The glossary defines [ICS](glossary.html#g-ics) and [OTA](glossary.html#g-ota).

## In short

- Test environment (38.508), RF tests (38.521), applicability (38.522) and test points (38.905) fit together.
- Test tolerances relax minimum requirements into test requirements.
- The 6G radio study asks for feasible and streamlined testing.

## Where to look in the specifications

- TS 38.508-1 clauses 4 to 6 - environments for RF, signalling and RRM tests.
- TS 38.522 clause 4 - applicability of RF, performance and RRM tests.
- TR 38.905 clause 4 - test point selection dimensions.
