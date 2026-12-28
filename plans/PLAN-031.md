# PLAN-031 Extend the observed Swedish replay to 1968

Status: done

Implements: SPEC-031#REQ-001, SPEC-031#REQ-002, SPEC-031#REQ-003

Deliver a replay command, two frozen SCB inputs, and Swedish notes for the three backward checkpoints. The model uses the finest common age resolution in each window and preserves discrepancies between editions. Run the pre-RTB transition at 95+ and check the long 100+ run from 1969 for an invalid trajectory. This work does not select data for empirical calibration. Specks 0.11.0.

- [x] TASK-031-01 Implement the observed replay and reproduce the historical checkpoints.

Controller verification: focused suite failed before implementation, then unit and static checks passed. Three fixtures ran successfully and the 100+ countercheck stopped as expected.

Review follow-up. Verify the complete aged cell map, reject blanks in each required stock field, and assert both annual comparison metrics and source differences in the command's later-year report.

Check each gross-flow column with its field present and blank, and reject a replay-year row with all flow counts blank.

Check each required header on both CSV inputs and blank codes in replay-year rows. Cite all three obligations asserted by the module dispatch test.

Remove the last delimiter together with its value in the omitted-field fixture, so the CSV reader receives a short row.

Contract review follow-up. Cite the signed closing-age balance and the national check directly at the shared flow equation.

Changed files: ["nativity/historical_replay.py","tests/test_historical_replay.py"]

Question: specs/SPEC-032.md: SPEC-032#REQ-001 needs a decision reference.

Decision: The additional README draft now links a reciprocal proposed ADR while remaining blocked for the operator. Repository check passes and the historical replay requirements and implementation are unchanged.

Question: FAIL: tests FAIL SPEC-031#REQ-001 / ADR-009#DEC-001: tests/test_historical_replay.py::HistoricalReplayTests.test_coarsens_open_age_and_separates_replay_modes asserts only aggregate populations, so an implementation that pools stock totals but assigns a pooled 3+ flow to the wrong closing-age cell passes; its observable counterexample is a changed age-specific closing distribution with identical reported totals. It also never supplies blanks for required year, sex, age, or population fields, so a parser accepting a blank population passes test_rejects_duplicate_and_missing_cells_and_flow_values. SPEC-031#REQ-002 / ADR-009#DEC-001 / ADR-009#DEC-002: test_coarsens_open_age_and_separates_replay_modes and test_stops_continuous_replay_on_negative_cell_and_keeps_diagnostics do not assert normal per-cell placement of births, deaths, immigration, and emigration; an implementation placing births at age 1 rather than age 0 preserves every asserted total and passes. SPEC-031#REQ-003 / ADR-009#DEC-002: tests/test_historical_replay.py::HistoricalReplayTests.test_compares_each_gross_flow_and_national_balance_separately checks only the first replay year, and test_module_writes_the_report_on_both_exit_paths never checks cell_mae; an implementation emitting an incorrect or absent mean absolute residual for 2002 passes despite the required annual reporting.

Decision: Added exact pooled cell and aged population assertions, blank field checks, and complete second-year report assertions. Independent mutations misplacing a coarse flow, accepting blank stock, or dropping the last year cell MAE each failed the new checks. All 24 unit tests and static checks pass.

Question: FAIL: tests FAIL SPEC-031#REQ-001 requires explicit rejection of blank required flow counts, but tests/test_historical_replay.py::HistoricalReplayTests.test_rejects_duplicate_and_missing_cells_and_flow_values only tests an omitted final CSV field, not a present blank flow cell. Counterexample: a replay-year row `2001,1,1,12,,0,0,0` with blank births could be accepted as zero or ignored while every supplied test still passes. REQ-002 and REQ-003 have representative tests for cell placement, replay modes/stopping, and multi-year residual/MAE reporting.

Decision: The tests provide each gross-flow field explicitly with an empty value and check an all-blank flow row in a replay year. Mutations interpreting empty fields as zero or skipping the entire required row both failed the new tests. The 26 unit tests and static gates pass.

Question: FAIL: tests FAIL SPEC-031#REQ-001 is not meaningfully covered for omitted CSV fields or blank replay-row codes: tests/test_historical_replay.py::HistoricalReplayTests.test_rejects_duplicate_and_missing_cells_and_flow_values only truncates a final row/cell, not a required header; an otherwise valid CSV lacking the `emigration` header can be accepted while all tests pass. tests/test_historical_replay.py::HistoricalReplayTests.test_rejects_blank_opening_stock_fields only blanks codes in an opening-stock row; `2002,,3+,36,0,0,0,0` is an untested blank required replay-row code. Additionally, tests/test_historical_replay.py::HistoricalReplayTests.test_module_writes_the_report_on_both_exit_paths is cited only to SPEC-031#REQ-003 and ADR-009#DEC-002, but its `open_age`, `one_year`, and `stopped` assertions govern SPEC-031#REQ-001/ADR-009#DEC-001 and SPEC-031#REQ-002/ADR-009#DEC-001/DEC-002; the local authority is missing for those distinct asserted behaviors.

Decision: The readers now validate every required header before parsing data. A test removing each heading failed before this change and passes now for both CSV inputs. Blank-code tests cover both opening and later rows. The module-dispatch test includes the citations for all three requirements. All 27 unit tests, static checks and the main historical run pass.

Question: FAIL: tests FAIL SPEC-031#REQ-001 requires exercising omitted row fields distinctly from present blank fields. tests/test_historical_replay.py::HistoricalReplayTests.test_rejects_duplicate_and_missing_cells_and_flow_values uses complete[-1][:-1], which turns the final field into an empty CSV field (a trailing comma) rather than omitting it; test_rejects_present_but_blank_required_flow_cells likewise covers blanks only. No test supplies a seven-column replay row such as `2002,2,3+,36,0,0,0` with the emigration field omitted, so an implementation accepting omitted required fields while rejecting blank present fields would pass.

Decision: The omitted-field test now removes the delimiter as well as the value, so DictReader yields None for emigration. A mutation defaulting actual omitted fields to zero fails the test. Present blank fields and missing headers remain covered independently. The 27 unit tests and static checks pass.

Question: FAIL: contract FAIL SPEC-031#REQ-002: nativity/historical_replay.py `_net` defines the consequential flow application signs (`births - deaths + immigration - emigration`) but cites only @adr ADR-009#DEC-002; the governing aging/flow-application authority ADR-009#DEC-001 is missing. Counterexample: reversing emigration’s sign would change every implied cell while the local citations would still appear valid.

Decision: The existing shared flow sign equation now cites both ADR-009 decisions and the two relevant requirements locally. The spec and ADR record the explicit signs. Added local citations for window preparation and the stop status as well. All 27 unit tests and static checks still pass.
