# PLAN-035 Swedish housing-price reference

Status: blocked
Lane: Household budgets and local housing markets
Milestone: Freeze and compare transaction prices
Implements: SPEC-035#REQ-001

Use the frozen SCB extract independently of household mechanisms. This plan owns the price benchmark module, its tests and the traced extract. Advance an explanatory housing and savings model only with explicit flow, stock and observation definitions.

- [x] TASK-035-01 Run two price references and compare the holdout from the real SCB extract.

Controller verification: focused tests failed before implementation. Then 64 unit tests, Ruff, mypy and Specks check passed. Compared all 33 frozen cells to the raw SCB extract and recalculated both forecasts against 18 held-out cells independently.

Changed files: ["nativity/housing_price_benchmark.py","tests/test_housing_price_benchmark.py","docs/scb-small-house-price-2015-2025.csv","docs/scb-small-house-price-2015-2025.csv.specks.json"]

Verification status. Header variants are now covered. The separate real-source test verifies all 18 published holdout indices and independently checked benchmark errors. Specks 0.11.1 excludes this test from the tests packet. The plan stays open for independent retirement.

Question: FAIL: tests FAIL SPEC-035#REQ-001 (from FR-001; ADR-012#DEC-001) is not meaningfully demonstrated in full. In tests/test_housing_price_benchmark.py:HousingPriceBenchmarkTests.test_growth_uses_training_only_and_errors_are_signed (line 8), no assertion covers signed growth error: an implementation returning the negated growth_error still passes. No test covers separate, equally weighted absolute-error averages for level and growth; an implementation omitting aggregates passes. No test exercises output that keeps observations, forecast origin, geography, periods, and index units visible; a report omitting all of those passes. In tests/test_housing_price_benchmark.py:HousingPriceBenchmarkTests.test_reader_rejects_bad_cells_and_requires_complete_region_years (line 25), arbitrary region codes 0010/0020/0030 are accepted without evidence they map to Stockholm, Göteborg, and Malmö; an extract for three unrelated regions passes. Finally, no supplied evidence demonstrates ADR-012#DEC-001's separate real-source verification of the committed SCB extract; replacing the committed extract with incorrect published cells would leave both in-memory unit tests passing.

Decision: The unit tests verify signed growth errors, every report group and all four unweighted aggregates against independent calculations. The separate non-unit command test checks all 18 published holdout indices and both observed benchmark errors. Both suites and static gates pass.

Question: FAIL: tests FAIL SPEC-035#REQ-001 (from FR-001; ADR-012#DEC-001): `tests/test_housing_price_benchmark.py::test_report_contains_observations_and_unweighted_errors_for_both_references` verifies comparison-row years and observations only, not either reference’s predictions or signed index/relative errors. A `price_report` that emits each row as `{"year": year, "observed": value}` while retaining correctly calculated aggregate fields passes this test but violates the required reported alongside predictions and signed errors. `tests/test_housing_price_benchmark.py::test_reader_rejects_bad_cells_and_requires_complete_region_years` exercises zero as the sole invalid index value; a reader accepting `NaN` (or an infinite/non-numeric numeric representation) as an index passes all supplied cases yet violates ADR-012’s rejection of invalid values.

Decision: The report test recomputes both predictions and every signed index and relative error in all 18 rows. The reader tests negative, zero, blank, NaN, infinity and invalid text values. The observed SCB command test remains in the non-unit suite. All 65 unit tests and static gates pass.

Question: FAIL: tests FAIL SPEC-035#REQ-001 requires a separate real-source verification of the committed SCB extract. `tests/test_housing_price_benchmark.py::test_report_contains_observations_and_unweighted_errors_for_both_references` mocks `Path.open` with `in-memory.csv`; no supplied test reads or verifies a committed extract. A committed extract with an incorrect 2025 Stockholm index (or no extract at all) would still pass every supplied test. The frozen CSV-key boundary is also not demonstrated: `tests/test_housing_price_benchmark.py::test_reader_rejects_bad_cells_and_requires_complete_region_years` only supplies `region,year,index`; an implementation accepting arbitrary/reordered headers such as `area,period,value` could pass all tests, contrary to SPEC-035#REQ-001's frozen `region`, `year`, and `index` keys.
