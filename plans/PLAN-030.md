# PLAN-030 Verify the dating-app selection null

Status: done

Implements: SPEC-030#REQ-001, SPEC-030#REQ-002, SPEC-030#REQ-003

The outcome is a runnable synthetic diagnostic that recovers a known zero desire effect despite both pre-app self-selection and post-exposure selection into surviving couples. One task owns the fixture, comparisons and entry point because the unit tests establish the interface before the model is implemented. No blocked demographic spec is a prerequisite.

- [x] TASK-030-01 Build the exact cohort, standardize the three comparisons, and verify the null and positive control.

Question: No usable Python interpreter is available; `python.exe -m unittest discover -s tests -v` fails with “The file cannot be accessed by the system,” preventing the required baseline and red-failure verification for TASK-030-01.

Decision: The same Python 3.12 build is available on PATH from a temporary worker-readable directory. A workspace-write Codex probe used it successfully to execute a Python command. Keep the existing test command and phase permissions.

Question: TASK-030-01 implementation passes all 13 unit tests and the CLI exits 0, but required Ruff/mypy verification cannot run: `requirements-dev.txt` pins `ruff==0.17.8` and `mypy==2.5.0`; neither is installed or cached, and installation fails because network access is denied (`WinError 10013`). Can the controller provide these pinned tools and rerun both checks?

Decision: The controller provisioned the project-pinned Ruff 0.17.8 and mypy 2.5.0 with dependencies in the same worker-readable Python 3.12 runtime. Run python -m ruff and python -m mypy directly with no installation or network needed. After verified red, a read-only copy of the preceding candidate implementation can be reused from C:\Users\lbsa7\AppData\Local\Temp\nativity-specks-1jcdb5ne.sh4\candidate-dating_null.py if it fits the tests. Keep all existing tests and phase permissions. The preceding red-phase test can be reused as-is from C:\Users\lbsa7\AppData\Local\Temp\nativity-specks-1jcdb5ne.sh4\red-test-evidence.py and must still fail before implementation.

Changed files: ["nativity/dating_null.py","tests/test_dating_null.py"]
