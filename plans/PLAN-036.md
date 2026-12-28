# PLAN-036 Linked savings and small-house affordability

Status: done
Lane: Household budgets and local housing markets
Milestone: Linked savings and municipal transaction validation
Implements: SPEC-036#REQ-001, SPEC-036#REQ-002, SPEC-036#REQ-003

The annual engine accepts precomputed monthly-account-derived budgets and market terms. The empirical adapter freezes source rows and feeds the engine, which has no access to holdout prices during endogenous price formation.

- [x] TASK-036-01 Build and test the ledger, market allocation, liquidity and credit interfaces. Own `nativity/savings_market.py` and its unit tests.
- [x] TASK-036-02 Wire the existing household budget, dated tariffs, matched paths, actual reference data and operator report. Own `nativity/savings_validation.py`, its fixtures and tests, and the documentation. Source retrieval is independent of task 01. The integrated run then exercises both tasks together.

Controller verification: new focused tests failed before implementation. Then 72 unit tests, four non-unit tests, Ruff, mypy and Specks check passed. All 111 API-derived rows were checked against raw published responses. All 18 held-out municipal prices, the SCB household-level diagnostics and both municipal fee lists were compared. The empirical file tests are separate from isolated unit evidence per ADR-000.

Changed files: ["nativity/savings_market.py","nativity/savings_validation.py","tests/test_savings_market.py","tests/test_savings_validation.py","docs/scb-savings-market-reference.csv"]
