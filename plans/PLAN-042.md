# PLAN-042 SQLite for Livslopp

Status: active
Epic: Inspect family life
Lane: Local persistence
Milestone: Browse a measured multi-generation run
Implements: SPEC-042#REQ-001, SPEC-042#REQ-002, SPEC-042#REQ-003

Specks seed and npx @lbsa71/specks@0.11.1 --version both reported 0.11.1. Controller owns flow, explore, SQLite adapter, viewer, tests and docs. Project the same events and fields to both outputs. Browser checks depend on populated data. Benchmark recording can proceed during reader work.

- [x] TASK-042-01 Compare streaming storage against a seeded in-memory archive.
- [x] TASK-042-02 Check paging, filters, family navigation and local performance.

The initial regression failed to import the missing projection. Verified numeric and event parity with the offline archive, incomplete archive rejection and read-only access. Exercised both modes in Chromium including five linked generations on the local reader. Passed 121 unit tests, 8 integration tests, Ruff and mypy. [Benchmarks and limitations](../docs/livslopp.md). Independent retirement review remains open.
