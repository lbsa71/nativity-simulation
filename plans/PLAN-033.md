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

Question: Unavailable requirement SPEC-033#REQ-001

Decision: Reproduced the Windows separator mismatch in the Specks evidence index. A temporary package copy normalizes the spec path at lookup. The archive data, tests and acceptance criteria are unchanged.

Question: FAIL: tests FAIL SPEC-033#REQ-001 / ADR-010#DEC-001: tests/test_historical_archive.py::HistoricalArchiveTests.test_ages_and_adjusts_both_years_against_separate_controls exercises complete controls but never mutates or omits deaths, immigration, registry_in, or registry_out; an implementation that validates only births and emigration would pass every supplied test while accepting a mismatched death or missing registry_out value. SPEC-033#REQ-002 / ADR-010#DEC-002: tests/test_historical_archive.py::HistoricalArchiveTests.test_compares_at_common_bounds_and_retains_published_bounds and ::test_rejects_overlap_within_one_direction do not cover rejecting a transfer bound that splits the open age; accepting a 80–84 transfer when the open age begins at 80 would pass all supplied tests. SPEC-033#REQ-003 / ADR-010#DEC-003: tests/test_historical_archive.py::HistoricalArchiveTests.test_join_preserves_archived_flows_and_checks_cells tests only join_series cell equality and identity, not a 1966–1999 replay, exclusion of archive register transfers, uncertain-1966 comparison reporting, residuals, or completion/stop reporting; an implementation with a correct join_series but no extended replay/report would pass all supplied tests.

Decision: Each of the eight independent counts is now perturbed in the sex and national controls. Added bad open-age support and exercised the full report on completed and stopped runs. All 37 unit tests, Ruff, mypy and Specks check pass.
