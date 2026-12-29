# PLAN-050 Historical household calibration

Status: active
Epic: Swedish historical calibration
Lane: Historical household calibration
Milestone: Tested Historical household calibration
Implements: SPEC-050#REQ-001, SPEC-050#REQ-002

Specks seed and version confirmed 0.11.1. Controller owns Swedish opening generator, external flow controls, simulator and comparison script. Test isolation and accounting before running the frozen controls.

- [x] TASK-050-01 Prepare observed inputs and verify boundaries.

Verify event labels and 2012 source totals against a saved archive before publishing.

Verify departure timing before training.
- [x] TASK-050-02 Run controls after locking the protocol.

Keep post hoc pooled migration separate from the locked comparison.

Observed missing modules before implementation. Checked 24 training and 32 forward simulations, then 16 supplementary profile runs. Verified same-seed 2012–15 equality, annual ledger, real SQLite timeline and 2016 and 2020 event labels. Birth and death targets failed. 143 unit tests, 12 integration tests, Ruff and mypy passed. [Evidence](../docs/historisk-kalibrering.md). Independent retirement review remains open.
