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

Question: Unavailable requirement SPEC-033#REQ-001

Decision: Reproduced the Windows separator mismatch in the Specks evidence index. A temporary package copy normalizes the spec path at lookup. The archive data, tests and acceptance criteria are unchanged.
