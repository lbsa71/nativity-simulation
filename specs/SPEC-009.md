# SPEC-009 Latent parental motivation

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Latent parental motivation

The research model MUST compare stable latent motivation with a varying-motivation alternative while keeping motivation, desire, intention and reproductive behavior distinct.

### Acceptance criteria

- Using identical period conditions, the stable variant preserves the motivation distribution across entry cohorts. A cohort-varying variant can change that distribution while preserving an assigned trait within each cohort.
- If a period-varying trait is enabled, report its effect on the same living cohort separately from cohort composition and from period effects on desire or timing.
- Survey intention is recorded as evidence for the relevant observed transition. The report states what additional evidence supports any inference about latent motivation.

### Evidence

[README §4](../README.md) sketches cohort and period terms. [Phase 1](../nativity/inputs.py) uses two persistent motivation groups and changes their entry distribution only in D.

[ADR-004#DEC-001](../adrs/ADR-004.md#dec-001-keep-motivation-separate-from-observed-choices)

Question: Should the calibrated alternative vary motivation by cohort only, or estimate an additional within-cohort period effect? Approve the identifying assumptions for any period effect.
