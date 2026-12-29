# PLAN-051 Long national backtests

Status: active
Epic: Swedish historical calibration
Lane: Long national backtests
Milestone: Tested Long national backtests
Implements: SPEC-051#REQ-001, SPEC-051#REQ-002

Specks seed and version confirmed 0.11.1. Controller owns national data, deterministic reference model, tests and docs. Verify no training overlap and missing data behavior before interpreting event periods.

- [x] TASK-051-01 Prepare observed inputs and verify boundaries.
- [x] TASK-051-02 Run controls after locking the protocol.

Observed missing modules before implementation. Verified missing flows, disjoint fit and control years and recursive projections. Supplied migration improved five of seven terminal errors. 143 unit tests, 12 integration tests, Ruff and mypy passed. [Evidence](../docs/historisk-kalibrering.md). Independent retirement review remains open.
