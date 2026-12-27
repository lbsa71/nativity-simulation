# SPEC-014 Swedish intention calibration

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Swedish intention calibration

Intention calibration MUST compare the 2012 and 2021 Swedish GGS response distributions for intention to have a child within three years and intention to have a child later.

### Acceptance criteria

- For both waves and each horizon, report observed and simulated shares for definitely yes, probably yes, probably no and definitely no. Report the denominator, weighting, eligibility and treatment of missing answers.
- Compare patterns by age, sex, parity, partnership and education using supported cells or interactions. Expose suppressed or incomparable cells and the reason for omitting them.
- Show the mean intended family size alongside the distributions as a comparability diagnostic. Use the full response distributions as the primary fit target.
- Demonstrate the mapping between the simulated yearly intention and each survey question and horizon before computing a distance or likelihood.

### Evidence

[README §9](../README.md) specifies the distributions and cautions on the mean. [Phase 1](../docs/phase-1.md) exposes a yearly expected intention count.

[ADR-006#DEC-003](../adrs/ADR-006.md#dec-003-harmonize-the-two-intention-surveys)

Question: Approve the survey extract, harmonization rules and weights, and specify which subgroup comparisons and fit criteria should govern calibration.
