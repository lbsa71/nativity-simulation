# PLAN-058 Swedish cohort catch-up

Status: active
Epic: Swedish historical calibration
Lane: Observed cohort recovery
Milestone: Assess later recovery against past cohorts
Implements: SPEC-058#REQ-001, SPEC-058#REQ-002

Controller owns catch_up.py, tests and report. Check the cohort diagonal and censoring before historical evaluation. Use the reconciled SCB file from PLAN-057.

- [x] TASK-058-01 Verify cohort alignment and incomplete follow-up.
- [x] TASK-058-02 Run the historical envelope against later outcomes.

Observed missing behavior before implementation. Verified 42 cohort profiles and both cutoffs for seven backtests. All seven exceeded earlier maxima at both ages. Passed 159 unit and 15 integration tests, Ruff and mypy. [Evidence](../docs/alder-och-aterhamtning.md). Independent retirement review remains open.
