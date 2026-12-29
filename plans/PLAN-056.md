# PLAN-056 Replicate the preference contrast

Status: active
Epic: Swedish historical calibration
Lane: Preference replication
Milestone: Separate rate from population persistence
Implements: SPEC-056#REQ-001, SPEC-056#REQ-002

Specks 0.11.1. Controller owns convergence.py, persistence.py, tests and report. Lock the contrasts and cohort entry rule before running. Scoring uses the fixed output schema and can be verified on synthetic fixtures during simulation.

- [x] TASK-056-01 Verify entry, censoring, panel and preserved defaults before the full run.
- [x] TASK-056-02 Verify midpoint conservation, report rate and cohort tests and update roadmap.

Observed missing behavior before implementation. Verified 32 pairs and 33 comparisons. Rates and cohort risk passed from year 120, population did not. All 504 original comparisons reproduced. Passed 159 unit and 15 integration tests, Ruff and mypy. [Evidence](../docs/kvarstaende-effekt.md). Independent retirement review remains open.
