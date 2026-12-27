# SPEC-023 Competing explanatory models

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Competing explanatory models

The research analysis MUST compare four hypotheses on common observations: stable motivation with changing conditions, higher childfree value, a declining default mechanism, and varying latent motivation.

### Acceptance criteria

- Run the scenario comparison over 1920, 1950, 1980, 2012, 2021 and 2025 where observations support comparison. Record the shared inputs, allowed differences and periods with no observations.
- Hold the motivation distribution stable in A–C. Make the B childfree-value contrast and the C default-path contrast explicit. Compare D with a corresponding case that shares its other changes and holds motivation stable.
- Compare the models on common held-out targets and report posterior predictive diagnostics when calibrated. Use LOO or Bayes factors only where a comparable probabilistic basis exists.

### Evidence

[README §17](../README.md) gives the scientific comparison. [Synthetic inputs](../nativity/inputs.py) keep the default hazard fixed in A and let it decline in C and D. [The exploratory BC comparison](../docs/phase-1-counterfactuals.md) isolates D's motivation change.

[ADR-004#DEC-004](../adrs/ADR-004.md#dec-004-compare-hypotheses-through-explicit-scenario-constraints)

Question: Approve whether the empirical A baseline allows a contraception-related default trend before C, and choose the held-out periods or cohorts and comparison rule.
