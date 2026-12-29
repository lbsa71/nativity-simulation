# PLAN-040 Family pathways and budgets

Status: active
Epic: Inspect family life
Lane: Family transitions
Milestone: Balanced solo and separated households
Implements: SPEC-040#REQ-001, SPEC-040#REQ-002, SPEC-040#REQ-003

Specks 0.11.1. Controller owns flow*.py and test_families.py. Preserve tick logs with event, person, tick and related IDs. Implement relationships before allocating costs.

- [x] TASK-040-01 Test union and reproductive transitions.
- [x] TASK-040-02 Reconcile household budgets and run counterfactuals.

Observed failing constructor tests for missing family support. Checked marriage, remarriage, pregnancy across separation, treatment failure, twins, pregnancy balance, space charges and maintenance. [Seven scenarios across ten seeds](../docs/familjeliv.md). 119 unit tests, 6 integration tests, Ruff and mypy passed. Independent retirement review remains open.
