# PLAN-076 Sibling timing

Status: active
Epic: Swedish historical calibration
Lane: Siblings
Milestone: Assess the pandemic timing hypothesis

Implements: SPEC-076#REQ-001, SPEC-076#REQ-002, SPEC-076#REQ-003

npx @lbsa71/specks@0.11.1 --version returned 0.11.1. Baseline 288 unit tests passed. SPEC-076 and ADR-050 precede this plan. Independent timing and work tests in tests/test_pandemic.py share an annual schedule and sibling multiplier interface. Integrate both before running the panel.

- [x] TASK-076-01 Own pandemic.py and the optional sibling_risk.py duration hook. Use synthetic two-year cohorts to verify conservation, age, timing, parity and pulse controls.
- [x] TASK-076-02 Own pandemic_work.py. Test missing months, dated workplace gaps and monthly SCB totals. Verify calendar coverage.
- [x] TASK-076-03 Own pandemic_panel.py and a shared pressure_panel.py scoring entry. Test paired contrasts. Replicate baselines and compare changes with the original goals in a Swedish report.

After the initial 21 scenarios, cross the existing half-strength sensitivity with the same workplace term. Label this extra comparison exploratory. Keep the primary case unchanged.

Failing fixtures preceded implementation. All 294 unit tests and 16 integration tests pass, as do Ruff and mypy. Replicated the 21 initial scenarios with the added sensitivity. Checked all paired means, summed orders, pre-intervention matches, rank arithmetic, cumulative errors and monthly totals. All 22 scenarios miss the joint goals. See the [Swedish report](../docs/pandemi-syskon.md). Independent retirement review remains open.
