# PLAN-055 Convergence across initial conditions

Status: active
Epic: Swedish historical calibration
Lane: Convergence across initial conditions
Milestone: Tested Convergence across initial conditions
Implements: SPEC-055#REQ-001, SPEC-055#REQ-002

Specks seed and version confirmed 0.11.1. Controller owns comparison runner, initial controls, independent tests and documentation. Run the fixed panel after checking perturbations and scoring logic.

- [x] TASK-055-01 Prepare observed inputs and verify boundaries.
- [x] TASK-055-02 Run controls after locking the protocol.

Observed missing modules and opening variant before implementation. Completed 112 closed trials and independently recomputed 504 comparisons. Only the two age shares passed from year 120. All 151 unit tests, 15 integration tests, Ruff and mypy passed. [Evidence](../docs/konvergens.md). Independent retirement review remains open.
