# SPEC-007 Conditional state transitions

Status: implemented

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Conditional state transitions

Each Phase 1 behavioral transition MUST use its relevant current state and period inputs and allocate the eligible expected count between its outcomes.

### Acceptance criteria

- On an identical age-parity-motivation state, increasing only the childfree value changes desire while leaving the partnership count at that step unchanged.
- Disabling partnership formation for an initially unpartnered state leaves no partner-dependent attempts or births. On an already partnered state, setting only the default-path hazard to zero removes default births while leaving planned births unchanged.
- The state counts entering and leaving the reproductive step reconcile. The grouped Phase 1 state and its annual period inputs are the fixture for these checks.

### Evidence

[README §2](../README.md), [transition implementation](../nativity/fertility.py), and [partner and default-path tests](../tests/test_simulation.py).

[ADR-003#DEC-001](../adrs/ADR-003.md#dec-001-advance-expected-state-counts)
