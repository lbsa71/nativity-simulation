# SPEC-021 Monte Carlo ensembles

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Monte Carlo ensembles

The stochastic model MUST support a configurable 1,000–10,000 Monte Carlo replications per parameter set.

Proposed decision: Use deterministic seed derivation, isolated replicate execution and streaming aggregation so ensembles can be reproduced and parallelized.

Question: Confirm acceptance criteria and link a reciprocal ADR before resolving.
