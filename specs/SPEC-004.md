# SPEC-004 Expected annual state flows

Status: implemented

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Expected annual state flows

Phase 1 MUST advance deterministic expected counts in annual steps and retain fractional counts throughout state transitions and reports.

### Acceptance criteria

- Two runs with the same scenario and end year return identical annual results, cohort statistics and state totals.
- A fractional expected birth contributes its full fractional count to births and the next parity state. The reproductive step leaves the total number of existing people unchanged before demographic flows.
- Reconcile every year's closing stock with the opening stock plus births and immigration minus deaths and emigration, within floating-point tolerance. The next year's opening stock equals the previous closing stock.

### Evidence

[README quick start](../README.md#kör-fas-1), [reproduction and population tests](../tests/test_simulation.py), and the [fractional birth-total contract](001-live-births/spec.md).

[ADR-003#DEC-001](../adrs/ADR-003.md#dec-001-advance-expected-state-counts)
