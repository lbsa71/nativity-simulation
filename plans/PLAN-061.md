# PLAN-061 Separate parity transitions and restart controls

Status: active
Epic: Swedish historical calibration
Lane: Maternal parity and initial conditions
Milestone: Replayed by order with independently timed openings
Implements: SPEC-061#REQ-001, SPEC-061#REQ-002

Specks 0.11.1. Controller owns matched data extraction, simulation, independent arithmetic checks and report. Fit the opening trajectory first. Later years are used only for evaluation. Fresh opening construction and comparison checks are independent of fitting.

- [x] TASK-061-01 Check Swedish controls, test separate transition settings and lock the training run.
- [x] TASK-061-02 Test opening effects and rerun counterfactuals, compare with observed outcomes.

Observed missing parity and report modules, rejected calendar and absent restart tables before implementation. Checked 442 maternal-age cells, 13 national totals, 72 training runs, 480 controls and 5,664 annual balances. The new settings fail all four late holdouts. Passed 170 unit and 16 integration tests, Ruff and mypy. [Evidence](../docs/paritet.md). Independent retirement review remains open.
