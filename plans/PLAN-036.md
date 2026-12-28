# PLAN-036 Linked savings and small-house affordability

Status: ready
Lane: Household budgets and local housing markets
Milestone: Linked savings and municipal transaction validation
Implements: SPEC-036#REQ-001, SPEC-036#REQ-002, SPEC-036#REQ-003

The annual engine accepts precomputed monthly-account-derived budgets and market terms. The empirical adapter freezes source rows and feeds the engine, which has no access to holdout prices during endogenous price formation.

- [ ] TASK-036-01 Build and test the ledger, market allocation, liquidity and credit interfaces. Own `nativity/savings_market.py` and its unit tests.
- [ ] TASK-036-02 Wire the existing household budget, dated tariffs, matched paths, actual reference data and operator report. Own `nativity/savings_validation.py`, its fixtures and tests, and the documentation. Source retrieval is independent of task 01. The integrated run then exercises both tasks together.
