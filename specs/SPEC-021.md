# SPEC-021 Monte Carlo ensembles

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Monte Carlo ensembles

The stochastic model MUST support ensembles of 1,000 through 10,000 independent Monte Carlo replications per parameter set and report the uncertainty attributable to sampling.

### Acceptance criteria

- Run ensembles at both stated endpoints with the same reported parameter set. The requested number of valid replicates is accounted for, with any failed attempts logged.
- Replaying an ensemble with the same version, configuration and seed policy reproduces its results. Replaying a replicate by its identifier gives the same result regardless of job ordering.
- For a stochastic fixture, report between-replicate variation and Monte Carlo uncertainty. Keep Phase 1 deterministic expected flows clearly identified.

### Evidence

[README §15](../README.md) proposes the replicate range for the stochastic model. [Phase 1](../docs/phase-1.md) has neither individual draws nor seed inputs.

[ADR-007#DEC-001](../adrs/ADR-007.md#dec-001-make-stochastic-ensembles-reproducible)

Question: Approve the replication budget and required Monte Carlo precision for the agent-model runs.
