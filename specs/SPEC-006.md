# SPEC-006 Separated life-course mechanisms

Status: implemented

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Separated life-course mechanisms

Phase 1 MUST represent motivation, desire, partnership, joint willingness, timing, attempts, conception, live birth, parity progression, mortality and migration as distinguishable quantities or transitions.

### Acceptance criteria

- For women aged 15–49, the state distinguishes age, parity, motivation group and partnered status. The yearly computation produces separate counts for desire, partnered women, joint willingness, intention, attempts, planned conceptions and each live-birth path.
- A birth moves the corresponding expected maternal count from parity k to k+1. First and second births are reported separately.
- The demographic step consumes expected births and reports deaths, immigration and emigration as separate flows. The later individual event-history requirements are in [SPEC-008](SPEC-008.md) and [SPEC-012](SPEC-012.md).

### Evidence

[README §§1–3 and 13](../README.md), [Phase 1 model description](../docs/phase-1.md), and the [stage and population tests](../tests/test_simulation.py).

[ADR-003#DEC-001](../adrs/ADR-003.md#dec-001-advance-expected-state-counts)
