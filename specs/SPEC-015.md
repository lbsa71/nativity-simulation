# SPEC-015 Heterogeneous economic uncertainty

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Heterogeneous economic uncertainty

The intention model MUST allow the effect of economic uncertainty to vary by sex, migrant status and economic vulnerability. It MUST compare conditional marginal effects with the economic-uncertainty evidence cited in the README.

### Acceptance criteria

- Run the same economic-uncertainty contrast on matched synthetic states and report the marginal effect by the supported subgroup dimensions. Hold the other covariates fixed for each contrast.
- In the benchmark, document the definition of economic resilience or uncertainty, sample eligibility, covariates and uncertainty intervals. Report unestimated or unsupported contrasts explicitly.
- Show the reported and simulated contrasts side by side. Avoid treating the source's subgroup associations as universal or established causal effects.

### Evidence

[README §10](../README.md) proposes heterogeneous effects and validation against Lindström. The [Phase 1 state](../nativity/population.py) and [period conditions](../nativity/inputs.py) still need socioeconomic groups and uncertainty covariates for this benchmark.

[ADR-006#DEC-004](../adrs/ADR-006.md#dec-004-allow-economic-uncertainty-effects-to-vary)

Question: Approve the uncertainty variable, subgroup definitions, and the benchmark estimand and tolerance for the available sample.
