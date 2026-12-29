# PLAN-044 Population diagnostics

Status: active
Epic: Inspect family life
Lane: Population diagnostics
Milestone: Population diagnostics in verified runs
Implements: SPEC-044#REQ-001, SPEC-044#REQ-002

Specks seed and npx @lbsa71/specks@0.11.1 --version reported 0.11.1. Controller owns this lane. Use deterministic fixtures before real resource checks. The second task consumes the first task's outputs.

- [x] TASK-044-01 Reconcile flows and cohort outcomes in diagnostics.py.
- [x] TASK-044-02 Compare clock assumptions and publish replicated sensitivity runs.

Observed missing diagnostics module and shared-clock control before implementation. [Results](../docs/tillvaxt-tidssteg.md) cover six seeds, eight cases, exact balances and identical waits. Passed 127 unit tests, 9 integration tests, Ruff and mypy. Independent retirement review remains open.
