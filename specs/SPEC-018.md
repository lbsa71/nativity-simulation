# SPEC-018 Separate population projection

Status: implemented

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Separate population projection

The Phase 1 population projection MUST treat births, deaths, immigration and emigration as distinct flows and report closing population by age and sex and the dependency ratio.

### Acceptance criteria

- The yearly balance equals opening population plus births and immigration minus deaths and emigration. Report immigration and emigration as gross flows.
- Apply deaths and emigration to the opening age groups, age the surviving residents with an open age group at 100+, then add newborns and immigrants to the closing population. In a no-exit fixture, ten births add ten to age zero across both sexes.
- The closing age groups sum to the closing population. Compute the dependency ratio as `(ages 0–14 + ages 65+) / ages 15–64` and leave it blank for an empty working-age denominator. Migration enters the population balance through immigration and emigration. TFR is computed from age-specific birth rates.

### Evidence

[README §13](../README.md), [Phase 1 flow definitions](../docs/phase-1.md), and the [aging and balance tests](../tests/test_simulation.py).

[ADR-005#DEC-001](../adrs/ADR-005.md#dec-001-project-population-through-separate-flows)
