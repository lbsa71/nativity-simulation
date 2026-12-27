# PLAN-030 Verify the dating-app selection null

Status: active

Implements: SPEC-030#REQ-001, SPEC-030#REQ-002, SPEC-030#REQ-003

The outcome is a runnable synthetic diagnostic that recovers a known zero desire effect despite both pre-app self-selection and post-exposure selection into surviving couples. One task owns the fixture, comparisons and entry point because the unit tests establish the interface before the model is implemented. No blocked demographic spec is a prerequisite.

- [ ] TASK-030-01 Build the exact cohort, standardize the three comparisons, and verify the null and positive control.

Question: No usable Python interpreter is available; `python.exe -m unittest discover -s tests -v` fails with “The file cannot be accessed by the system,” preventing the required baseline and red-failure verification for TASK-030-01.

Decision: The same Python 3.12 build is available on PATH from a temporary worker-readable directory. A workspace-write Codex probe used it successfully to execute a Python command. Keep the existing test command and phase permissions.
