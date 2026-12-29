# PLAN-057 Swedish age structure check

Status: active
Epic: Swedish historical calibration
Lane: Observed age decomposition
Milestone: Account for births in national data
Implements: SPEC-057#REQ-001, SPEC-057#REQ-002

Controller owns swedish_counts.py, fixtures and Swedish report. Verify identities independently. Use the same midpoint identity as the replication. Reconcile inputs before interpreting outcomes.

- [x] TASK-057-01 Check national inputs, record differences between series and preserve residuals.
- [x] TASK-057-02 Compare the frozen windows and historical reversals.

Observed missing behavior before implementation. Verified 57 national totals by maternal age, 348 stock comparisons, 62 decompositions and the distinct historical differences against annual.csv. Passed 159 unit and 15 integration tests, Ruff and mypy. [Evidence](../docs/alder-och-aterhamtning.md). Independent retirement review remains open.
