# PLAN-047 Next child decisions

Status: active
Epic: Swedish individual model
Lane: Next child decisions
Milestone: Tested Next child decisions
Implements: SPEC-047#REQ-001, SPEC-047#REQ-002

Specks seed and npx @lbsa71/specks@0.11.1 --version both reported 0.11.1. Controller owns this increment in flow, tests and docs. Run deterministic tests before comparison experiments, using the same seeds.

- [x] TASK-047-01 Model stopping and reconsideration.
- [x] TASK-047-02 Evaluate choices and fertility.

Observed the missing stopping configuration before implementation. Verified both partners, reconsideration and solo treatment, inspected individual timelines in Livslopp and ran paired comparisons. 133 unit tests, 11 integration tests, Ruff and mypy passed. [Evidence and limitations](../docs/sverigestart.md). Independent retirement review remains open.
