# PLAN-064 Swedish age, parity and recency at start

Status: active
Epic: Swedish historical calibration
Lane: Maternal histories
Milestone: Evaluate independent second and third births
Implements: SPEC-064#REQ-001, SPEC-064#REQ-002

Specks 0.11.1. Controller owns independent unit checks for pre-start information, duration matching and scoring. Run locked birth controls after verifying the opening. Audit against the previous results.

- [x] TASK-064-01 Reconstruct and verify HFD-constrained maternal histories and resident links.
- [x] TASK-064-02 Run conditional second and third birth controls and report evidence.

TASK-064-02 includes a descriptive comparison of pooled rates by preceding parity.

TASK-064-02 will report the exposure denominator check with the rates.

Observed missing reconstruction, comparison and exposure functions in the red tests. 191 unit tests, 16 integration tests, Ruff and mypy passed. 216 simulations, 2,424 annual balances and independent checks of projections and sibling jackknife errors. [Evidence](../docs/starthistorik.md). Independent retirement review remains open.
