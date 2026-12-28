# PLAN-033 Verify and replay the 1966–1967 age tables

Status: done
Lane: demographic replay
Milestone: archive age extension
Implements: SPEC-033#REQ-001, SPEC-033#REQ-002, SPEC-033#REQ-003
Requires: SPEC-031#REQ-001, SPEC-031#REQ-002, SPEC-031#REQ-003

Transcription and unit fixtures can proceed independently using the column schemas in ADR-010. The execution and roadmap follow after the archived inputs pass the balance controls.

- [x] TASK-033-01 Verify the archive fixture and deliver the replay command, deterministic tests and operator notes.

Controller verification: the focused archive test failed before implementation. Then 33 unit tests, Ruff, mypy and Specks check passed. All four archived sex balances and both national balances match by component. Both continuous gross age replays reach 1999.

Changed files: ["nativity/historical_archive.py","tests/test_historical_archive.py"]

Review follow-up. Exercise each independent control, an invalid bound at the open age, and both outcomes of the command using in-memory files and distinct adjusted and gross residuals.

Review follow-up. Perturb the actual 1965 stock and independently exercise group placement and continuous closure failures. The operator documentation and Swedish roadmap are separate deliverables and are checked against the real run by the controller.

Review follow-up. Invalid count checks cover both printed transfer directions. Compare both complete gross reports with different register inputs while confirming that the register groups do reflect the changed observations.

Review follow-up. Exercise blank archive counts at the command entry point and verify that the original command still defaults to the 1968 replay.

Review follow-up. Run the independent component perturbations for each archive year and check blank values in both sets of controls.

Contract review follow-up. Include the unchanged 1968 replay result as an explicit control in the same JSON report and compare it with the original command.

Contract review follow-up. Reject a missing or duplicate printed register band even when the count is zero. Name the affected fixture fields in the governing requirements.

Review follow-up. Check missing register keys and ensure unreconciled register totals stop group reporting before inferring zero counts for uncovered ages.

Contract review follow-up. Include the shared age reader, age transitions and replay stopping rules as direct evidence for the archive requirements that use them.

Contract review follow-up. Require stock-only 1965 rows at the archive boundary and point the per-file mappings to the governing column descriptions.

Review follow-up. Exercise blank stocks in all three years, published bounds through 89 including 5–8, and a mismatch at the 1967 join for either sex.

Question: Unavailable requirement SPEC-033#REQ-001

Decision: Reproduced the Windows separator mismatch in the Specks evidence index. A temporary package copy normalizes the spec path at lookup. The archive data, tests and acceptance criteria are unchanged.

Question: FAIL: tests FAIL SPEC-033#REQ-001 / ADR-010#DEC-001: tests/test_historical_archive.py::HistoricalArchiveTests.test_ages_and_adjusts_both_years_against_separate_controls exercises complete controls but never mutates or omits deaths, immigration, registry_in, or registry_out; an implementation that validates only births and emigration would pass every supplied test while accepting a mismatched death or missing registry_out value. SPEC-033#REQ-002 / ADR-010#DEC-002: tests/test_historical_archive.py::HistoricalArchiveTests.test_compares_at_common_bounds_and_retains_published_bounds and ::test_rejects_overlap_within_one_direction do not cover rejecting a transfer bound that splits the open age; accepting a 80–84 transfer when the open age begins at 80 would pass all supplied tests. SPEC-033#REQ-003 / ADR-010#DEC-003: tests/test_historical_archive.py::HistoricalArchiveTests.test_join_preserves_archived_flows_and_checks_cells tests only join_series cell equality and identity, not a 1966–1999 replay, exclusion of archive register transfers, uncertain-1966 comparison reporting, residuals, or completion/stop reporting; an implementation with a correct join_series but no extended replay/report would pass all supplied tests.

Decision: Each of the eight independent counts is now perturbed in the sex and national controls. Added bad open-age support and exercised the full report on completed and stopped runs. All 37 unit tests, Ruff, mypy and Specks check pass.

Question: FAIL: tests FAIL SPEC-033#REQ-001: `tests/test_historical_archive.py::test_ages_and_adjusts_both_years_against_separate_controls` only supplies controls for 1966–1967; it never perturbs or independently closes the required 1965 opening stock. Counterexample: an implementation accepting any 1965 stock while validating only 1966/1967 controls passes these tests. SPEC-033#REQ-002: no test independently corrupts a transfer-group placement while preserving its aggregate, or corrupts aggregate closure while retaining printed bounds; `test_compares_at_common_bounds_and_retains_published_bounds` merely asserts a returned nonzero residual. Counterexample: implementation can retain 5–8/5–9 bounds yet omit the independent aggregate-closure check and pass. SPEC-033#REQ-003: no test covers the required roadmap evidence and next backward milestone. Counterexample: `main` can omit both roadmap records while producing both replay reports and passing `test_command_reports_both_completed_trajectories_and_residuals`.

Decision: Changed the actual 1965 opening cells and verified the independent stock check. Moved a complete published group without changing the aggregate, then separately corrupted closure with intact bounds. Verified the documentation milestones against the real report. All 37 local tests and static gates pass.

Question: FAIL: tests FAIL SPEC-033#REQ-001 requires documentation of source tables and age definitions, but tests/test_historical_archive.py:test_command_reports_both_completed_trajectories_and_residuals only asserts a 1966 migration-age-basis message and never asserts documented source tables or age definitions. An implementation that emits all asserted balances and replay fields while omitting that documentation passes every supplied test.

Decision: Source tables and age definitions are verified in the operator notes. The task explicitly owns that documentation while the runtime requirement governs only observations and their independently checked balances.

Question: FAIL: tests FAIL SPEC-033#REQ-001: tests/test_historical_archive.py::test_missing_transfer_count_is_an_input_error tests only a blank registry_in count; a parser that accepts a blank registry_out count still passes every supplied test, despite the requirement that missing values stop the archive check. SPEC-033#REQ-002: tests/test_historical_archive.py::test_compares_at_common_bounds_and_retains_published_bounds verifies reported bounds and group totals, but an implementation that internally assigns the 5–8 inflow wholly to age 5 while retaining the original Transfer object in its report produces the asserted 5–9 aggregate residual and passes; this contradicts the prohibition on placing interval transfers into a single-age cell.

Decision: Both missing transfer fields are tested in both directions. The end-to-end command compares both gross age trajectories after changing the separately controlled register counts. The register report keeps the changed counts and group balance.

Question: FAIL: tests FAIL SPEC-033#REQ-001: tests/test_historical_archive.py::HistoricalArchiveTests.test_control_reader_requires_every_count and ::test_missing_transfer_count_is_an_input_error cover missing control/register counts, but no test makes a required archived age-flow value missing. Counterexample: a parser that converts blank 1966 deaths to 0 accepts `1966,1,0,2,3,,0,0`; the supplied fixtures use zero deaths, so all tests can pass although a missing archived value does not stop the check. SPEC-033#REQ-003: tests/test_historical_archive.py::HistoricalArchiveTests.run_command exercises nativity.historical_archive.main only; it does not exercise or preserve the existing 1968 replay entry point. Counterexample: changing the existing historical replay command to begin in 1969 while archive main retains its tested in-process trajectory passes these tests but violates the required preservation of the 1968 entry point.

Decision: Tested each blank archived stock and gross-flow field in the real archive entry point. The same fixture now runs the unchanged original command with default arguments and asserts its 1968 start. All 40 tests pass.

Question: FAIL: tests FAIL SPEC-033#REQ-001: tests/test_historical_archive.py::test_ages_and_adjusts_both_years_against_separate_controls perturbs controls only for 1967; an implementation that skips every 1966 sex/control comparison while validating 1967 passes all supplied tests. tests/test_historical_archive.py::test_control_reader_requires_every_count exercises only by_sex=True; an implementation accepting blank required fields in the national control reader passes, despite REQ-001 requiring missing control values to stop. REQ-002 and REQ-003 have representative tests for their scoped outcomes.

Decision: Every independent count is now perturbed in both archive years and both control levels. The blank count test exercises both readers. All 40 tests and static gates pass.

Question: FAIL: contract FAIL SPEC-033#REQ-003 requires preserving and reporting the default 1968 entry point. In nativity/historical_archive.py main(), replay is invoked only with starts 1966 and 1967, and the JSON contains only gross_replay and 1967_start_gross_replay. Counterexample: a successful run emits no 1968-start result, so the promised default entry point is not reported.

Decision: The extended report now includes 1968 as a third trajectory. The new JSON section is identical to the separate original command, and all 40 tests and static gates pass.

Question: FAIL: contract FAIL SPEC-033#REQ-001 requires missing values to stop the archive check. In nativity/historical_archive.py:read_transfers, no required transfer rows are enforced; audit_archive only checks summed counts. Counterexample: remove the zero-valued 1966/sex=2/registry_in/80–84 row from docs/scb-register-age-groups-1966-1967.csv; totals and group boundaries remain unchanged, so verification succeeds despite missing frozen input. Also, both CSV mappings cite whole files without naming affected keys/rows, leaving independent data choices without the local authority required by SPEC-033/ADR-010.

Decision: Validate the full set of printed source row keys, including zero counts. Unit tests reject omissions, duplicates and unexpected ages without relying on altered sums. Governing requirements name each frozen CSV column. All 41 unit tests and static gates pass.

Question: FAIL: tests FAIL SPEC-033#REQ-001 / ADR-010#DEC-001 lack local authority at tests/test_historical_archive.py:HistoricalArchiveTests.run_command: this shared fixture constructs the archive, register, and sex/national controls used by REQ-001 tests (including missing archive counts and published-row validation), but is cited only to REQ-002 and REQ-003. Concrete counterexample: changing its 1965 archive opening rows or its REQ-001 control construction can invalidate the opening-stock/control evidence while remaining outside its stated governing mapping.

Decision: The shared command fixture and its independent archived count construction now cite REQ-001 and DEC-001 locally.

Question: FAIL: tests FAIL SPEC-033#REQ-001: tests/test_historical_archive.py::test_missing_transfer_count_is_an_input_error covers only a blank register count; it does not demonstrate that missing register identity/bound fields (year, sex, direction, age_start, age_end) stop the check as required by “Treat missing fields ... as input errors.” Counterexample: an implementation accepting `1967,1,registry_in,,8,0` (or a blank direction) while rejecting blank count remains green. SPEC-033#REQ-002: tests/test_historical_archive.py::test_ages_and_adjusts_both_years_against_separate_controls demonstrates an uncovered group reported with zero transfers after a reconciled fixture, but no test exercises the required boundary that an uncovered span may be reported as zero only once published transfers reconcile with the closed control. Counterexample: an implementation always emits an uncovered zero-transfer group despite unreconciled published transfers remains green.

Decision: Tested all blank transfer identity and bound fields. Both invalid register directions now have a test that verifies there is no group calculation before reconciliation. All 42 tests and static gates pass.

Question: INCONCLUSIVE: contract INCONCLUSIVE SPEC-033#REQ-001 and REQ-003 cannot be fully verified: nativity/historical_archive.py main delegates archive validation to read_age_series and trajectory completion, residuals, and negative-cell stopping to replay, both imported from unsupplied nativity/historical_replay.py. Concrete unresolved counterexamples are a blank 1965 population cell and a later flow producing a negative cell; the supplied source cannot show that either stops processing or reports the required status/residuals. | contract INCONCLUSIVE SPEC-033#REQ-001 and REQ-003 cannot be fully traced: nativity/historical_archive.py imports read_age_series, _stock, _closing_flows, _advance, replay, and related types from unsupplied nativity/historical_replay.py. Their behavior governs rejection of missing archive cells/keys and the promised 1966–1999 gross replay, stops, residuals, and 1968-entry equality. Concrete unresolved counterexample: a blank births cell at docs/scb-age-sex-1965-1967.csv row 1966/sex 1/age 0 must stop under REQ-001, but whether read_age_series rejects or normalizes it is not supplied. REQ-002’s visible transfer bounds and grouping logic is consistent, but missing dependency evidence prevents a contract verdict.

Decision: Added local archive citations to the shared age reader, age-transition logic and replay comparison and stopping rules. Specks now includes those dependencies in the scoped contract evidence. All 42 tests pass.

Question: FAIL: contract FAIL SPEC-033#REQ-001 / ADR-010#DEC-001 require a stock-only opening row to be distinguished: nativity/historical_replay.py read_age_series accepts nonblank 1965 flows, while nativity/historical_archive.py audit_archive uses only its stock; counterexample: set valid births/deaths/immigration/emigration on a 1965 row—the archive check succeeds and silently ignores them. Also read_age_series and _closing_flows implement REQ-003’s population/gross-flow trajectory fields without local SPEC-033#REQ-003 / ADR-010#DEC-003 authority. The docs/*.csv mappings list whole-file IDs but name no affected keys, contrary the required adjacent key mapping.

Decision: The archive now rejects any populated 1965 flow fields, including zeros. Shared readers cite the gross replay role. The pinned Specks mapping schema accepts exactly spec and adr arrays, so affected columns are named in the linked requirements and traced readers. All 43 tests pass and the real replay reached 1999.

Question: FAIL: tests FAIL SPEC-033#REQ-001 is not meaningfully demonstrated for transfer-direction disagreements in both replay years: tests/test_historical_archive.py::HistoricalArchiveTests.test_ages_and_adjusts_both_years_against_separate_controls perturbs registry_in and registry_out only for (1966, "1"). A checker that skips reconciliation of either 1967 transfer direction while accepting the unchanged fixture would pass all supplied tests, despite violating REQ-001.

Decision: Mutate the actual register inflow and outflow rows in both years with unchanged closed control totals, and verify that no groups are calculated for the failing balance.

Question: FAIL: tests FAIL SPEC-033#REQ-001 is not fully demonstrated. In tests/test_historical_archive.py::HistoricalArchiveTests.test_command_rejects_flow_counts_in_the_archive_opening_stock, the sole 1965 failure fixture populates all four flow columns; it does not independently prove each 1965 flow must be blank. Counterexample: an implementation that rejects a nonblank 1965 births field but silently accepts `1965,1,0,5,,1,,` passes this test while violating the requirement that all four fields be blank. Also, tests/test_historical_archive.py::HistoricalArchiveTests.test_ages_and_adjusts_both_years_against_separate_controls perturbs transfer rows only for sex 1 in its `unreconciled_direction` loop. Counterexample: a checker that reconciles `registry_in` and `registry_out` only for sex 1 accepts a changed 1967 sex-2 `registry_out` count despite SPEC-033#REQ-001 requiring each direction to be verified by year and sex.

Decision: Each individual opening flow and all eight actual year-sex transfer directions are now exercised. All 43 tests pass.

Question: FAIL: tests FAIL @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001: tests/test_historical_archive.py::test_command_rejects_a_blank_required_archive_count tests only a 1966 row; an implementation that accepts a blank 1965 opening `population` while rejecting later blanks passes, despite required complete archived stock cells. tests/test_historical_archive.py::test_command_rejects_missing_duplicate_and_unprinted_zero_register_rows patches the published bounds to only `(0,0)`; an implementation that validates only that key and omits actual published age groups passes. @spec SPEC-033#REQ-002 @adr ADR-010#DEC-002: tests/test_historical_archive.py::test_compares_at_common_bounds_and_retains_published_bounds constructs `Transfer` objects directly, so a `read_transfers` implementation that rewrites CSV inflow `5–8` to `5–9` passes while violating preservation of printed bounds. @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003: tests/test_historical_archive.py::test_join_preserves_archived_flows_and_checks_cells supplies only sex `1`; an implementation that compares 1967 archive/later stock only for sex `1` passes although a mismatching sex `2` stock cell must reject the join.

Decision: Tested blank age stock counts in 1965, 1966 and 1967; the full 144 published register keys and preservation of inflow 5–8 in the actual reader; and unchanged-total age stock mismatches for both sexes at the join. All 45 tests pass.

Question: FAIL: contract FAIL SPEC-033#REQ-001 requires rejection of absent archive CSV keys, but nativity/historical_replay.py::_read_rows (the `if missing:` branch) is cited only to SPEC-031/ADR-009, with no SPEC-033#REQ-001 or ADR-010#DEC-001 authority. Concrete counterexample: remove the `population` header from the archive CSV; this consequential rejection executes an uncovered branch. ULTRA-SDD rejects the missing local authority even though the check behaves correctly.

Decision: Cited the actual shared CSV header error branch and the other shared archive validation choices. Added an archive invocation test with a missing population header. All 46 tests pass.

Question: FAIL: tests FAIL SPEC-033#REQ-001 / ADR-010#DEC-001: tests/test_historical_archive.py::HistoricalArchiveTests.test_command_rejects_a_blank_required_archive_count exercises blank gross-flow fields only on a 1966 row; it never exercises a missing 1967 births, deaths, immigration, or emigration cell, despite requiring flows on every 1966 and 1967 row. Counterexample: a reader that accepts `1967,1,0,2,,0,0,0` (blank births) while rejecting the tested 1966 equivalent passes the supplied tests but violates the required complete 1967 archive flow cells.

Decision: Blank archive stock and each gross-flow column are tested in both years and both sexes. All-blank flow rows are rejected in both replay years separately from 1965 opening rows. All 46 tests pass.

Question: FAIL: tests FAIL SPEC-033#REQ-001 (@adr ADR-010#DEC-001) requires complete stock and flow cells on every archive row and blank flows on every 1965 opening row. tests/test_historical_archive.py::HistoricalArchiveTests.test_command_rejects_a_blank_required_archive_count and ::test_command_rejects_flow_counts_in_the_archive_opening_stock mutate only age 0; no test covers the existing `1+` opening row. Counterexample: an implementation that validates `population` and 1965 blank-flow fields only for finite-age rows would accept `1966,1,1+,,0,0,0,0` or `1965,1,1+,10,0,,,` while all supplied tests still pass, violating the required complete/blank archive-row behavior.

Decision: Blank archive stock and flows are tested for finite-age and open-age cells, both sexes, both replay years, and stock-only 1965. Populated 1965 flows are challenged at both zero and nonzero counts. All 46 tests pass.

Question: FAIL: tests FAIL SPEC-033#REQ-001 requires distinct disagreements for each archived stock and gross flow in both replay years. `tests/test_historical_archive.py::test_ages_and_adjusts_both_years_against_separate_controls` perturbs controls, while `test_command_rejects_a_blank_required_archive_count` tests blanks only; neither mutates a populated 1966 or 1967 archive stock/flow cell against unchanged controls. Counterexample: change the 1966 sex-1 age-0 archive `births` from 3 to 4 (or its `population` from 2 to 3) while retaining the closed controls; the check must stop, but this suite would not detect an implementation that validates controls without comparing those archive values. The same uncovered case exists for 1967.

Decision: Every populated archived stock and gross-flow field is now perturbed against unchanged controls, independently of the blank-input cases, across both years, sexes and age group types. All 46 tests pass.

Question: FAIL: contract FAIL SPEC-033#REQ-003 requires preserving the existing 1968 entry point, but nativity/historical_replay.py `main()` (`--start-year`, default 1968) and its `__main__` branch cite only SPEC-031/ADR-009, with no local SPEC-033#REQ-003 or ADR-010#DEC-003 authority. Counterexample: changing that default to 1969 would violate the selected promise while all citations at the affected command-entry branches remain satisfied.

Decision: Cited the existing command dispatcher and its default 1968 argument locally to the requirement preserving that entry point. Runtime behavior is unchanged.

Question: FAIL: contract FAIL SPEC-033#REQ-003 requires the reported stop and exit status. In nativity/historical_replay.py, main(), the distinct `return int(result.stopped is not None)` branch cites only SPEC-031#REQ-002/ADR-009#DEC-002, missing SPEC-033#REQ-003 and ADR-010#DEC-003. Concrete counterexample: a later negative cell makes this selected-scope behavior return exit status 1 without local governing authority; the function header cannot cover this independent choice. The equivalent exit-status choice in nativity/historical_archive.py main() also lacks a citation at its return branch.

Decision: Both return branches reference the selected stop and exit-status requirement locally. The report and archive input error branch also carry their selected references.

Question: FAIL: contract FAIL SPEC-033#REQ-003/ADR-010#DEC-003 lack local authority at nativity/historical_replay.py:read_national_series: it parses the national population and four gross-flow columns used by historical_archive.main’s extended trajectory but cites only SPEC-031. Counterexample: a blank 1968 immigration cell is rejected by _flows/_count during this scoped replay, yet no named in-scope requirement or decision is traced at read_national_series.

Decision: Cited the national series reader, its required value checks, and the shared gross flow and reporting branches to the archive replay requirement. All 46 tests pass.
