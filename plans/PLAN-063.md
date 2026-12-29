# PLAN-063 Swedish first births held fixed

Status: active
Epic: Swedish historical calibration
Lane: Conditional sibling replay
Milestone: Separate first birth cohorts from later births
Implements: SPEC-063#REQ-001, SPEC-063#REQ-002

Specks 0.11.1. Controller owns independent unit checks of cohort mass and live scheduling. Verify both before the frozen comparison and arithmetic audit.

- [x] TASK-063-01 Track and lock Swedish first births by year and age.
- [x] TASK-063-02 Repeat controls and quantify residual siblings.

Observed missing replay, cohort transfer and paired uncertainty code before implementation. Completed 336 runs and checked 3,600 annual balances, reproduced 1,800 stored control rows, independently verified 2,775 target cells, later orders and endpoint errors. Passed 183 unit tests, 16 integration tests, Ruff and mypy. [Evidence](../docs/forstfodda.md). Independent retirement review remains open.
