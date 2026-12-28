# PLAN-035 Swedish housing-price reference

Status: done
Lane: Household budgets and local housing markets
Milestone: Freeze and compare transaction prices
Implements: SPEC-035#REQ-001

Use the frozen SCB extract independently of household mechanisms. This plan owns the price benchmark module, its tests and the traced extract. Advance an explanatory housing and savings model only with explicit flow, stock and observation definitions.

- [x] TASK-035-01 Run two price references and compare the holdout from the real SCB extract.

Controller verification: focused tests failed before implementation. Then 64 unit tests, Ruff, mypy and Specks check passed. Compared all 33 frozen cells to the raw SCB extract and recalculated both forecasts against 18 held-out cells independently.

Changed files: ["nativity/housing_price_benchmark.py","tests/test_housing_price_benchmark.py","docs/scb-small-house-price-2015-2025.csv","docs/scb-small-house-price-2015-2025.csv.specks.json"]
