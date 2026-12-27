# SPEC-016 Period and cohort fertility benchmark

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Period and cohort fertility benchmark

The historical benchmark MUST test period fertility swings and completed cohort fertility jointly and report their fit separately.

### Acceptance criteria

- Report observed and simulated TFR by calendar year and completed fertility by birth cohort. Annotate the historical period markers and cohort comparisons cited in README §11 and record definitions and coverage.
- Compute comparable observed and simulated peak-to-trough changes or ranges for the selected period windows and birth cohorts. Report errors for both outcome families and flag a sign error or a model that matches only the period series.
- Use the same cohort maturity and population rules within each comparison. Label synthetic stress tests separately from empirical fits.

### Evidence

[README §11](../README.md) gives period and cohort anchors. [Phase 1 counterfactuals](../docs/phase-1-counterfactuals.md) document a missed historical rebound and provide a starting point for the benchmark.

[ADR-005#DEC-002](../adrs/ADR-005.md#dec-002-report-period-and-cohort-outcomes-separately)

Question: Approve the period and cohort windows, harmonized completion age, and fit tolerances for the historical benchmark.
