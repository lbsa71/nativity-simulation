# README coverage review

This review covers all 28 drafts produced by Specks in `e701aef`. The [spec catalog](../specs/README.md) contains the revised acceptance criteria and reciprocal links to [the decisions](../adrs/README.md). The ADRs record the architecture already supported by the README or current implementation. Each research spec retains a specific question for approval before implementation.

## Verified Phase 1 behavior

The following requirements already describe existing behavior and have status `implemented`.

| Area | Specs | Evidence |
| --- | --- | --- |
| CLI and runtime | [002](../specs/SPEC-002.md), [003](../specs/SPEC-003.md), [005](../specs/SPEC-005.md) | The default run emitted 524 scenario-years across four consistent CSV tables. Selection, deduplication, inclusive end year, invalid inputs and standard-library startup were exercised. |
| Transition model | [004](../specs/SPEC-004.md), [006](../specs/SPEC-006.md), [007](../specs/SPEC-007.md), [010](../specs/SPEC-010.md) | Existing unit tests exercise fractional birth totals, stage gating, repeatability and population balances. A fixed-state check verified that changing only the childfree value changes desire with the same partnership count. |
| Population and policy boundary | [018](../specs/SPEC-018.md), [019](../specs/SPEC-019.md) | The flows and dependency ratio reconciled across the default run. Population outcomes come directly from the scenario inputs and demographic model. |

## Decisions requiring approval

The questions in these 19 specs keep them in `blocked` status. The groups below show which decisions can be reviewed together.

| Approval area | Decision | Specs |
| --- | --- | --- |
| Life-course model | Choose time resolution, pregnancy and competing-event rules, partner eligibility, a negotiation rule, and which hazards to estimate. Decide whether the motivation alternative needs an additional period effect within living cohorts. | [008](../specs/SPEC-008.md), [009](../specs/SPEC-009.md), [012](../specs/SPEC-012.md), [013](../specs/SPEC-013.md) |
| Sources and measurement | Approve the default-path evidence and proxies, GGS cross-wave rules, economic-uncertainty contrasts, SCB releases, observable-node scope and source-to-target mapping. Confirm which microdata and priors can support the initial fit. | [011](../specs/SPEC-011.md), [014](../specs/SPEC-014.md), [015](../specs/SPEC-015.md), [017](../specs/SPEC-017.md), [024](../specs/SPEC-024.md), [025](../specs/SPEC-025.md), [026](../specs/SPEC-026.md), [027](../specs/SPEC-027.md) |
| Benchmarks and reports | Set historical windows, comparability rules and fit tolerances. Choose the intended-family-size and partnership metrics for the first calibrated report. | [016](../specs/SPEC-016.md), [020](../specs/SPEC-020.md) |
| Calibration and replication | Set the replication budget and precision target. For ABC-SMC, approve the observation summaries, weights, priors, thresholds and stopping rule. | [021](../specs/SPEC-021.md), [022](../specs/SPEC-022.md) |
| Counterfactuals and the first empirical claim | Decide how A's default mechanism may differ from C's, which experiments and observations to hold out, how to initialize 1900 and define 1950 institutions, and how to construct a zero-net-migration case. Approve minimality and the joint fit thresholds for the constant-motivation test. | [023](../specs/SPEC-023.md), [028](../specs/SPEC-028.md), [029](../specs/SPEC-029.md) |
