# PLAN-072 Recursive national controls

Status: active
Epic: Swedish historical calibration
Lane: Siblings, mortality and registration
Milestone: Disentangle the accumulated Swedish errors

Implements: SPEC-072#REQ-001, SPEC-072#REQ-002, SPEC-072#REQ-003, SPEC-072#REQ-004, SPEC-072#REQ-005

npx @lbsa71/specks@0.11.1 --version returned 0.11.1. Baseline 248 unit tests pass. SPEC-072 and ADR-046 precede this plan. Tests in tests/test_controls.py. Start with sibling counts by attained age and order. The mortality vector and retrospective ledger are independent. Integrate with SPEC-071 only once fixtures pass.

- [x] TASK-072-01 Own sibling_risk.py. Verify synthetic transitions, weighted baseline, eligibility, rounding, 4+ and interval aging before the panel.
- [x] TASK-072-02 Own mortality_trend.py. Check geometric annual change, standardization and one-year pulse on synthetic schedules.
- [x] TASK-072-03 Own register_ledger.py. Verify signed independent cell residuals and cancellation in national accounting.
- [x] TASK-072-04 Own controls_panel.py and a narrow chance_path.py input hook. Validate the original benchmark, new arms, closed paths and unchanged gates before publishing aggregate results.
- [x] TASK-072-05 After first run, verify the SCB source and compare two matched first-birth controls.

Red fixtures for missing modules, the birth input and the comparison checks preceded implementation. All 257 unit tests and 16 integration tests pass. Ruff and mypy pass. [Swedish evidence](../docs/syskon-och-dodlighet.md) covers 13 arms, exact SPEC-071 primary replication and identical outputs across two final runs. The 11 earlier arms remain unchanged. Independent retirement review is open.
