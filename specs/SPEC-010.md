# SPEC-010 Parenthood and childfree values

Status: implemented

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Parenthood and childfree values

Phase 1 MUST represent the parenthood value and childfree value separately when computing the probability of wanting another child.

### Acceptance criteria

- For a fixed age, parity, motivation and partnered status, increasing only the childfree value lowers expected desire. The parenthood value for that fixed parity and the latent motivation group remain unchanged.
- In the synthetic A/B contrast, the B conditions differ from A only in childfree value while the cohort motivation distribution is equal. The calculation uses the difference between the two values together with the separate motivation term.
- Results from this contrast are interpreted as a change in the synthetic childfree value. Estimating both value histories is part of the research model.

### Evidence

[README §5](../README.md), [value terms in reproduction](../nativity/fertility.py), and the [A/B input test](../tests/test_simulation.py).

[ADR-004#DEC-002](../adrs/ADR-004.md#dec-002-keep-parenthood-and-childfree-values-separate)
