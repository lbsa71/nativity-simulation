# SPEC-017 SCB observation layer

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 SCB observation layer

The demographic observation layer SHOULD use Statistics Sweden (SCB) as its primary source. It MUST support joint comparison of period, age-specific, parity-specific and completed-cohort outcomes.

### Acceptance criteria

- Produce comparable rows for TFR, ASFR, first-birth hazard by age, second-birth hazard by age and time since first birth, completed cohort fertility, cohort childlessness and mean age at first birth where suitable observations exist.
- Each observed series identifies the source table or study, release, time coverage, units, denominator and population. Use the same age, parity and cohort definitions for the compared simulated series or report the difference.
- Report unavailable benchmarks with their coverage or access gap. A TFR-only comparison does not meet the joint evidence requirement.

### Evidence

[README §12](../README.md) names the targets. [The data catalogue](../docs/phase-1.md#datakatalog-för-kommande-kalibrering) identifies candidate sources. The simulator currently has no empirical loader.

[ADR-006#DEC-002](../adrs/ADR-006.md#dec-002-use-scb-as-the-primary-demographic-source)

Question: Approve the initial SCB releases, national or regional scope, and any register or alternative source needed for parity and spacing denominators.
