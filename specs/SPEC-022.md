# SPEC-022 Bayesian likelihood-free calibration

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Bayesian likelihood-free calibration

When an explicit simulator likelihood is unavailable, calibration SHOULD support ABC-SMC using fertility, intention, partnership, childlessness and migration summary statistics with an explicit acceptance threshold.

Proposed decision: Implement calibration behind a strategy interface, with ABC-SMC as the initial likelihood-free strategy.

Question: Confirm acceptance criteria and link a reciprocal ADR before resolving.
