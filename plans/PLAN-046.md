# PLAN-046 Swedish opening population

Status: active
Epic: Swedish individual model
Lane: Swedish opening population
Milestone: Tested Swedish opening population
Implements: SPEC-046#REQ-001, SPEC-046#REQ-002

Specks seed and npx @lbsa71/specks@0.11.1 --version both reported 0.11.1. Controller owns this increment in flow, tests and docs. Run deterministic tests before comparison experiments, using the same seeds.

After the first check, add regression coverage for opening attempts and heterogeneous sibships before extending the stock generator. Rerun the same comparisons.

- [x] TASK-046-01 Seed Swedish families.
- [x] TASK-046-02 Check independent outcomes.

Observed the missing opening generator, then reproduced the missing attempts and tested the revised stocks. 133 unit tests, 11 integration tests, Ruff and mypy passed. [Opening checks and separate 2025 comparison](../docs/sverigestart.md). Independent retirement review remains open.
