# PLAN-043 Name histories

Status: active
Epic: Inspect family life
Lane: Name histories
Milestone: Name histories in verified runs
Implements: SPEC-043#REQ-001, SPEC-043#REQ-002

Specks seed and npx @lbsa71/specks@0.11.1 --version reported 0.11.1. Controller owns this lane. Use deterministic fixtures before real resource checks. The second task consumes the first task's outputs.

- [x] TASK-043-01 Verify deterministic source weighting and optional traditions in naming.py.
- [x] TASK-043-02 Test dated family names in explore, SQLite and viewer.

Observed missing naming module and unsupported book argument before implementation. Verified both viewer modes, dated search, old archives and parity across 338,793 saved states. [Evidence](../docs/namn.md). Passed 127 unit tests, 9 integration tests, Ruff and mypy. Independent retirement review remains open.
