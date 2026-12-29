# PLAN-054 Founder warmup and observation

Status: active
Epic: Swedish historical calibration
Lane: Founder warmup and observation
Milestone: Tested Founder warmup and observation
Implements: SPEC-054#REQ-001, SPEC-054#REQ-002

Specks seed and version confirmed 0.11.1. Controller owns flow people, timing and reporting plus both archives and their viewer. Test boundary contract before wiring storage, then verify timing invariance and full generational runs.

- [x] TASK-054-01 Prepare observed inputs and verify boundaries.
- [x] TASK-054-02 Run controls after locking the protocol.

Verify each warmup tick closes and sums to the warmup totals.

Observed missing settings and a cumulative counter collision before fixing. Verified eight closed runs, strict versus resident exits in an open run, prior SQLite archive, standalone and SQLite filters, and ledger closure. 148 unit tests, 14 integration tests, Ruff and mypy passed. [Evidence](../docs/uppvarmning.md). Independent retirement review remains open.
