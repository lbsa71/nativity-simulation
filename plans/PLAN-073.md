# PLAN-073 First birth conditions

Status: active
Epic: Swedish historical calibration
Lane: First births
Milestone: Assess interacting conditions for 0→1

Implements: SPEC-073#REQ-001, SPEC-073#REQ-002, SPEC-073#REQ-003, SPEC-073#REQ-004, SPEC-073#REQ-005, SPEC-073#REQ-006, SPEC-073#REQ-007

npx @lbsa71/specks@0.11.1 --version returned 0.11.1. Baseline 257 unit tests passed. SPEC-073 and ADR-047 precede the plan. Test in tests/test_entry.py with deterministic fixtures. Context and contrasts can be verified independently. Integrate the year by age probability map only after checks pass.

- [x] TASK-073-01 Own entry_context.py. Use synthetic SCB cells to verify household groups and years. Retrieve and reconcile all inputs.
- [x] TASK-073-02 Own entry_rules.py. Test neutral inputs, lag, shifted hazards and probability bounds, then add a narrow first-rate hook to controls_panel.py.
- [x] TASK-073-03 Own entry_effects.py. Check additive and interacting examples and sum across orders on matched paths.
- [x] TASK-073-04 Own entry_panel.py and documentation. Run the fixed panel, check reference equality, age totals and strict scores. No scoring outcomes enter prediction.
- [x] TASK-073-05 Independently audit observed conditional first-birth rates.
- [x] TASK-073-06 After observing the missed reversal, run two mortgage payment counterchecks.
- [x] TASK-073-07 Test sales delay, turnover and vintage against the financing scenarios.

Failing fixtures preceded implementation. All 269 unit tests and 16 integration tests pass, as do Ruff and mypy. [Swedish evidence](../docs/forsta-barnet.md) records 24 scenarios reproduced byte for byte and six additional sales checks with unchanged early outcomes. Age sums, accounting, matched interactions, ranks and practical errors checked. No scenario meets both goals. Independent retirement review remains open.
