# SPEC-028 Historical counterfactual experiments

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Historical counterfactual experiments

Historical counterfactuals MUST use matched baselines and record which population, institutional, partnership, motivation, migration or fertility inputs each intervention changes or freezes.

### Acceptance criteria

- Define paired cases for 2025 people with 1950 institutions, 1950 reproductive conditions with 2025 partner formation, and constant latent motivation from 1900 to 2025. Also compare fixed partner formation with changing motivation, zero net immigration, and observed migration with differing fertility trajectories.
- For each pair report versions, starting conditions, intervention years and a check that governed inputs outside the intervention match. Clearly label combinations of multiple interventions.
- Report period and cohort fertility, age structure and separately balanced demographic flows. State the operation used to get zero net immigration and show the net balance for its target years.

### Evidence

[README §20 Phase 5](../README.md) enumerates these cases. [Existing counterfactuals](../docs/phase-1-counterfactuals.md) are synthetic stress tests, and the CLI begins in 1920.

[ADR-007#DEC-003](../adrs/ADR-007.md#dec-003-compare-counterfactuals-with-matched-baselines)

Question: Approve the 1950 institutional input bundle, the source and initialization for 1900, and whether zero net immigration means eliminating both gross flows or balancing specified flows.
