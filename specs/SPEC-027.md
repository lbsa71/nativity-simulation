# SPEC-027 Priors and identification analysis

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Priors and identification analysis

Unobserved model components SHOULD receive documented literature-informed priors and MUST have an explicit assessment of identification from the available evidence.

### Acceptance criteria

- For each prior, document its family, scale, support, provenance, applicable population and uncertainty. Record which assumptions transfer international evidence to Sweden.
- Compare alternative plausible priors or parameter combinations. Report components or combinations that the observations distinguish and those that remain sensitive to priors.
- Use a synthetic recovery or sensitivity exercise with known inputs to demonstrate the diagnostic. Report when similar aggregate fits arise from different latent mechanisms.

### Evidence

[README §§16, 19 and 20 Phase 3](../README.md) asks for priors and identification analysis. [Phase 1](../docs/phase-1.md) uses synthetic values rather than fitted priors.

[ADR-006#DEC-006](../adrs/ADR-006.md#dec-006-document-priors-and-test-identification)

Question: Approve the priority priors and literature transfer assumptions, and the criterion for calling a parameter identifiable or leaving it unresolved.
