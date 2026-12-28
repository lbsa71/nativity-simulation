# PLAN-037 Swedish housing-cost and budget audit

Status: blocked
Lane: Household budgets and local housing markets
Milestone: Correct budget measurement and test observed housing profiles
Implements: SPEC-037#REQ-001, SPEC-037#REQ-002, SPEC-037#REQ-003

Correct the output measurement independently of the cash and housing model. Run the prior and stratified paths on the same population and compare their outcomes. Preserve documentary sources separately.

- [x] TASK-037-01 Correct and test the two reporting scales and the fixed-cost attribution.
- [x] TASK-037-02 Freeze Swedish housing profiles and holdouts, run housing and saving comparisons, and update the roadmap.
- [x] TASK-037-03 Download and document the independent normative household-cost sources.

Controller verification: observed red for the missing housing audit and for the old scale in the savings CLI. Ruff, mypy, 86 unit tests, the real-resource suite and Specks check pass. Independently compared all 324 extract cells, including suppression, to the six SCB JSON-stat results. Reconciled the 2024 and 2025 consumer CSV rows to page five in both downloaded brochures and verified their hashes. The 2026 and 2027 entries were checked against the published summary tables. The direct PDF requests for those years returned HTTP 403. The report retains 18 matched holdout sale cells and all 21 savings paths per market mode.

Reproduce the observed results with `python -m nativity.housing_cost_audit` and `specks test-non-unit`. The research roadmap records the remaining gaps in household composition, condominium purchases and observed saving paths. The documentation and provenance index record where the consumer reference figures can be retrieved.

Verification status. After adding the archive command, both public brochures were fetched again into an empty folder and matched the pinned copies. The 88 unit tests, real-resource suite, Ruff, mypy and repository checks passed. The independent Specks test lens still requests evidence for report outputs and tracked source artifacts. The integration suite exercises both commands with the frozen Swedish data, and the archive figures and source notes were checked separately. Independent retirement remains open.

Changed files: ["nativity/housing_cost_audit.py","nativity/housing_costs.py","nativity/savings_validation.py","nativity/consumer_budget_archive.py","tests/test_housing_cost_audit.py","tests/test_savings_validation.py","tests/test_consumer_budget_archive.py","tests/integration/test_socioeconomic_reference.py","docs/hushallssparande-bostadspriser.md","docs/forskningsplan.md","docs/forskningssparbarhet.md","docs/scb-boendeutgifter-uttag.md","docs/scb-housing-costs-2020-2024.csv","docs/scb-housing-costs-2020-2024.csv.specks.json","docs/konsumentverkets-referensbudget.md","docs/konsumentverket-hushallskostnader-2024-2027.csv","docs/konsumentverket-hushallskostnader-2024-2027.csv.specks.json"]

Question: Missing test evidence for SPEC-037#REQ-003

Decision: Added a dedicated archive command and two isolated tests for downloading, cache reuse, checksum mismatch and non-PDF responses. Both PDFs were downloaded into an empty staging directory and verified against their pinned digests. Both test suites, Ruff, mypy and Specks check pass.

Question: FAIL: tests FAIL SPEC-037#REQ-001 (FR-001; ADR-014#DEC-001): tests/test_housing_cost_audit.py::HousingCostAuditTests.test_room_after_housing_has_its_own_age_dependent_weights checks selected weight totals only. Counterexample: a report can use those functions yet omit signed residuals, household-cost comparison, corrected budget_diagnostic_2024, and legacy_budget_diagnostic_2024; no selected-scope test observes any of those promised outputs. SPEC-037#REQ-002 (FR-002; ADR-014#DEC-002): tests/test_housing_cost_audit.py::HousingCostAuditTests.test_training_costs_ignore_holdout_and_bin_size and ::test_profile_is_independent_of_holdout_and_pools_only_suppressed_component establish some 2020-only/profile behavior, but no test demonstrates the required held-out 2024 comparisons by rent, freehold, and condominium across regional-tenure and size-tenure margins, unavailable joint-cell identification, transaction-price comparison, or retained matched parity paths. Counterexample: implementation may emit no 2024 housing audit or only rental rows while all cited tests pass. SPEC-037#REQ-003 (FR-003; ADR-014#DEC-003): tests/test_consumer_budget_archive.py::ConsumerBudgetArchiveTests.test_saves_verified_download_and_reuses_identical_cache and ::test_rejects_an_error_page_or_an_unexpected_pdf_before_writing cover byte validation/cache reuse, but do not demonstrate the required tracked source index (URL, year, contents, verification status) or the separate published-summary CSV with year/category/group/basis/monthly_sek and distinct publication years. Counterexample: archive_brochures can pass both tests while writing no provenance index or budget-reference CSV.
