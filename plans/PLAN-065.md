# PLAN-065 Progression after the first child

Status: active
Epic: Swedish historical calibration
Lane: Maternal follow-up
Milestone: Identify where progression diverges with first births fixed
Implements: SPEC-065#REQ-001, SPEC-065#REQ-002

Controller owns pathway and opening tests independently. Evaluate after both are available as both share the simulation hook. Use Specks 0.11.1.

- [x] TASK-065-01 Test event traces on synthetic mothers and follow the full live cohort.
- [x] TASK-065-02 Test opening controls, reproduce the reference and evaluate Swedish comparisons.

TASK-065-01 also follows stage-specific times in a repeat of the 24 live controls.

Observed failing tests for missing tracking, controls, reconciliation and clocks. 199 unit tests, 16 integration tests, Ruff and mypy passed. 360 paired simulations and 24 repeat controls. Verified 3,720 annual balances, reference rows, projections and paired jackknife errors. [Evidence](../docs/nastaforsok.md). Independent retirement review remains open.
