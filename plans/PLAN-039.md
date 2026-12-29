# PLAN-039 Test local norms and language against alternatives

Status: active
Lane: Synthetic exploratory models
Milestone: Separate both justification pressures in replayable decisions
Implements: SPEC-039#REQ-001, SPEC-039#REQ-002

Controller work log. Specks seed and npx @lbsa71/specks@0.11.1 --version reported 0.11.1. Existing coverage holds remain unchanged. The graph interface precedes decision tests. Newspaper evidence is independent and sets no weights.

- [x] TASK-039-01 Verify the local graph and its connection to decisions.
- [x] TASK-039-02 Document press comparisons and paired simulations.

Observed missing norm controls and a 50/69 topology before implementation. The sibling counterexample separately failed on missing norm.T. Passed 110 unit tests, 6 integration tests, Ruff and mypy. [Press evidence](../docs/dagspress.md) and [50 runs](../docs/normforsok.md) remain exploratory. Independent retirement review is open.
