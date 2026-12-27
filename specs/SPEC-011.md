# SPEC-011 Default-path reproduction

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Default-path reproduction

The model MUST keep a separate default path for live births without strong explicit intention. Historical estimates of that pathway MUST use evidence beyond a single aggregate fertility series.

### Acceptance criteria

- At fixed partnered exposure and other parameters, setting the default-path hazard to zero removes default births and leaves planned births unchanged. The two paths add to total births.
- A historical report states the risk set and denominator used for the default-path probability, and distinguishes that resulting probability from the input exposure or hazard before conception and pregnancy outcomes.
- For each empirical estimate, record the independent evidence, period coverage and uncertainty. Flag periods where the pathway is weakly identified and report sensitivity to the unresolved assumption.

### Evidence

[README §6](../README.md) seeks indirect identification. [Phase 1](../docs/phase-1.md) uses synthetic exposure among partnered women without current intention.

[ADR-004#DEC-003](../adrs/ADR-004.md#dec-003-separate-default-path-exposure-from-its-estimation)

Question: Approve the sources and proxies for contraception, pregnancy intention and institutional change, and the periods where each can identify the default path.
