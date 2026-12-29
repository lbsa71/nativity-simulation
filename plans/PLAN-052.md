# PLAN-052 Female exposure benchmark

Status: active
Epic: Swedish historical calibration
Lane: Female exposure benchmark
Milestone: Tested Female exposure benchmark
Implements: SPEC-052#REQ-001, SPEC-052#REQ-002

Specks seed and version confirmed 0.11.1. Controller owns benchmark, synthetic controls and documentation. Verify earlier inputs and exposure timing first.

- [x] TASK-052-01 Prepare observed inputs and verify boundaries.
- [x] TASK-052-02 Run controls after locking the protocol.

Observed missing modules before implementation. Verified lagged exposures and compared 11 five-year blocks plus the aligned household controls. Two blocks met both criteria. 143 unit tests, 12 integration tests, Ruff and mypy passed. [Evidence](../docs/historisk-kalibrering.md). Independent retirement review remains open.
