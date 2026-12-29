# PLAN-053 Opening family generations

Status: active
Epic: Swedish historical calibration
Lane: Opening family generations
Milestone: Tested Opening family generations
Implements: SPEC-053#REQ-001, SPEC-053#REQ-002

Specks seed and version confirmed 0.11.1. Controller owns ancestry and source tables, household initialization, viewer, independent checks and documentation. Verify synthetic constraints before real-data comparison.

- [x] TASK-053-01 Prepare observed inputs and verify boundaries.

Check younger adult coverage, relationship timing and cohort sensitivity before publishing.
- [x] TASK-053-02 Run controls after locking the protocol.

Confirmed missing ancestry settings, missing viewer note and inconsistent couple chronology before fixes. Tested both stocks, saved SQLite links across three generations and reviewed 16 paired follow-ups. 145 unit tests, 13 integration tests, Ruff and mypy passed. [Evidence](../docs/startfamiljer.md). Independent retirement review remains open.
