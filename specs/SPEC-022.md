# SPEC-022 Bayesian likelihood-free calibration

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Bayesian likelihood-free calibration

When a tractable explicit likelihood is unavailable, the first likelihood-free calibration strategy SHOULD be Approximate Bayesian Computation with Sequential Monte Carlo (ABC-SMC).

### Acceptance criteria

- Version the priors, summary-statistic definitions, distance and scaling, threshold schedule, seeds and observation targets. Use period, age and completed-cohort fertility, cohort childlessness, intention and partnership summaries at minimum where data permit, and document the role of migration.
- With a known synthetic case, demonstrate that each accepted simulation satisfies the threshold for its round and report accepted particles, weights and rejected counts.
- Report sensitivity to distance weights, thresholds and priors. Show predictive checks for each outcome family and make data gaps visible.

### Evidence

[README §16](../README.md) recommends ABC-SMC conditionally. [Phase 1](../README.md#kör-fas-1) has synthetic inputs and no fitting strategy.

[ADR-007#DEC-002](../adrs/ADR-007.md#dec-002-use-abc-smc-when-the-likelihood-is-intractable)

Question: Approve the first summary statistics, distance and weights, tolerance schedule, priors and stopping criteria once the observation set is fixed.
