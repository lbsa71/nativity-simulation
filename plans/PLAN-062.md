# PLAN-062 Measure time to the next child

Status: active
Epic: Swedish historical calibration
Lane: Birth intervals
Milestone: Compare separate waits with fixed controls
Implements: SPEC-062#REQ-001, SPEC-062#REQ-002

Specks 0.11.1. Controller owns independent unit checks for the clock and the cohort denominator, then the combined replay after both pass. Compare stored DPB totals before interpreting new contrasts.

- [x] TASK-062-01 Verify and implement the optional clock.
- [x] TASK-062-02 Verify cohort accounting and run matched controls.

Observed missing clock, configuration and denominator checks before implementation. Completed 144 runs, checked 1,680 annual balances and reproduced 624 prior control rows. Separate waits leave the sibling increase unresolved. Passed 176 unit and 16 integration tests, Ruff and mypy. [Evidence](../docs/syskonintervall.md). Independent retirement review remains open.
