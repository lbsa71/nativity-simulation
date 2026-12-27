# PLAN-030 Verify the dating-app selection null

Status: done

Implements: SPEC-030#REQ-001, SPEC-030#REQ-002, SPEC-030#REQ-003

The outcome is a runnable synthetic diagnostic that recovers a known zero desire effect despite both pre-app self-selection and post-exposure selection into surviving couples. One task owns the fixture, comparisons and entry point because the unit tests establish the interface before the model is implemented. No blocked demographic spec is a prerequisite.

- [x] TASK-030-01 Build the exact cohort, standardize the three comparisons, and verify the null and positive control.

Review follow-up for TASK-030-01. The controller will verify the module dispatch in-process and rerun the CLI smoke. In an isolated checkout, remove the dispatch and confirm the new test fails while the existing direct-call tests pass. Restore delivery of the original implementation by leaving the tracked module unchanged. Cite the applicable diagnostic decisions in the tests.

Verify joint fixture weights across baseline desire, practical support, app use and each of the three relationship outcomes. Use a test-only perturbation that preserves the previous marginal checks but changes how desire is allocated between relationship outcomes. Check the positive-control shift within each joint stratum.

Verify dispatch of both exit statuses. Move the diagnostic implementation to the same-name package and leave the module command and imported API in place. Add the package dispatcher and use it in the failure test with the positive fixture substituted in memory. Confirm the failure case detects exit status zero forced by an isolated mutation.

Check the full JSON contract through the runnable module in both dispatch cases. Check that one nonzero joint gap is sufficient to signal failure. Test the common weighting target using an effect injected into a single baseline stratum and verify the check rejects reuse of each selected sample's own target weights.

Assert calls to the package-level entry and substituted dependencies after the module command runs. This records that the failure cases use the intended injection point.

Attach local requirement and decision citations to the fixture and comparison representations and their distinct selection and reporting steps. Drop the unused duplicate list of relationship outcomes after checking for callers.

Check that every fixture record represents an allowed, positive branch, so an invalid record with zero weight cannot be concealed by correct stratum totals.

Question: No usable Python interpreter is available; `python.exe -m unittest discover -s tests -v` fails with “The file cannot be accessed by the system,” preventing the required baseline and red-failure verification for TASK-030-01.

Decision: The same Python 3.12 build is available on PATH from a temporary worker-readable directory. A workspace-write Codex probe used it successfully to execute a Python command. Keep the existing test command and phase permissions.

Question: TASK-030-01 implementation passes all 13 unit tests and the CLI exits 0, but required Ruff/mypy verification cannot run: `requirements-dev.txt` pins `ruff==0.17.8` and `mypy==2.5.0`; neither is installed or cached, and installation fails because network access is denied (`WinError 10013`). Can the controller provide these pinned tools and rerun both checks?

Decision: The controller provisioned the project-pinned Ruff 0.17.8 and mypy 2.5.0 with dependencies in the same worker-readable Python 3.12 runtime. Run python -m ruff and python -m mypy directly with no installation or network needed. After verified red, a read-only copy of the preceding candidate implementation can be reused from C:\Users\lbsa7\AppData\Local\Temp\nativity-specks-1jcdb5ne.sh4\candidate-dating_null.py if it fits the tests. Keep all existing tests and phase permissions. The preceding red-phase test can be reused as-is from C:\Users\lbsa7\AppData\Local\Temp\nativity-specks-1jcdb5ne.sh4\red-test-evidence.py and must still fail before implementation.

Changed files: ["nativity/dating_null/__init__.py","nativity/dating_null/__main__.py","tests/test_dating_null.py"]

Question: FAIL: tests FAIL SPEC-030#REQ-003 is not meaningfully demonstrated for the required `python -m nativity.dating_null` entry point: tests/test_dating_null.py::DatingNullCommandTests calls `diagnostic.main()` directly, so an implementation with a correct `main` but no `if __name__ == "__main__": ...` invocation passes every supplied test while `python -m nativity.dating_null` emits no JSON report. Additionally, every cited test method includes `@adr ADR-000#DEC-001` (for example tests/test_dating_null.py::DatingNullFixtureTests.test_fixture_enumerates_baseline_and_both_selection_stages_exactly), but ADR-000 is neither supplied nor a From-mapped authority for SPEC-030#REQ-001, SPEC-030#REQ-002, or SPEC-030#REQ-003; this is an unrelated, unverifiable authority citation.

Decision: Fixed both test-review findings. The unit test executes the installed module as __main__ with in-memory stdout and checks JSON plus the exit status. Removing module dispatch in an isolated copy fails exactly that test while the direct-call tests pass. Each scoped method cites its applicable ADR-008 decision. All 14 unit tests and static checks pass on the delivered module.

Question: FAIL: tests FAIL SPEC-030#REQ-001 / ADR-008#DEC-001 requires both follow-up-desire outcomes in every supported relationship stratum, but tests/test_dating_null.py::DatingNullFixtureTests.test_null_outcomes_follow_declared_probabilities_in_every_stratum checks only each baseline/exposure marginal, while test_fixture_enumerates_baseline_and_both_selection_stages_exactly checks only relationship marginals. Counterexample: allocate all follow-up-desire=True weight within each formed/stayed relationship stratum and compensate with follow-up-desire=False weight among never-formed people within the same baseline/exposure stratum; all asserted baseline outcome probabilities and relationship totals can still pass, despite violating the required independent allocation and missing desire outcomes in supported relationship strata.

Decision: The fixture tests now check exposure and each relationship weight at each baseline combination and both follow-up desire weights in every joint stratum. The positive control checks the same joint strata. A mutation redistributing desire between never formed and separated preserves all three previous fixture tests and fails the new joint-stratum check in both affected strata. All 14 unit tests and static checks pass on the delivered module.

Question: FAIL: tests FAIL SPEC-030#REQ-003 (FR-003) requires a nonzero process exit on null-check failure. tests/test_dating_null.py::DatingNullCommandTests.test_main_returns_failure_when_a_joint_standardized_gap_is_nonzero verifies only main() returning 1; test_module_dispatch_writes_the_null_report_and_exits_successfully verifies __main__ only for the successful null. Counterexample: a module dispatch branch that always raises SystemExit(0) after calling main() would pass every supplied test while a positive-control/nonzero-gap invocation exits 0, violating the required process behavior.

Decision: The same-name package dispatcher is exercised as __main__ with both the normal fixture and the test-injected nonzero fixture. The command reports JSON and forwards status 0 or 1. Removing dispatch fails both tests in an isolated copy. Forcing exit 0 preserves the success test and fails the nonzero-gap case. The real CLI emits identical null JSON, all 14 unit tests and static checks pass, and the CLI smoke passes.

Question: FAIL: tests FAIL Scope frozen to SPEC-030#REQ-001–003. REQ-003 is not meaningfully demonstrated for the runnable module’s required report content: tests/test_dating_null.py::DatingNullCommandTests.test_module_dispatch_writes_the_null_report_and_exits_successfully only asserts null_recovered and three comparison entries, while test_main_writes_the_null_report_as_percentage_points validates denominators and gaps only through direct main() invocation. This leaves FR-003 under SPEC-030#REQ-003 and ADR-008#DEC-003 uncovered at the python -m nativity.dating_null boundary. Counterexample: __main__.py can invoke main(stdout=StringIO()), then emit {"null_recovered": true, "comparisons": [{}, {}, {}]} and exit using main’s status; every supplied dispatch assertion passes, but the command omits required app-user/non-user denominators and percentage-point gaps.

Decision: Both __main__ dispatch tests now verify the complete JSON report and each population denominator and gap, including the injected failure. A dispatcher producing three empty comparison rows passed the previous command tests and fails the current tests. Single nonzero-gap cases detect failure regardless of which row differs. A one-stratum effect verifies the common target and rejects selected-sample weighting. Fifteen unit tests and static checks pass.

Question: FAIL: tests FAIL SPEC-030#REQ-003 / ADR-008#DEC-003: `tests/test_dating_null.py::DatingNullCommandTests.test_module_dispatch_reports_the_nonzero_gap_and_exits_with_failure` and `test_module_dispatch_fails_for_a_small_gap_in_any_one_population` patch functions on the already imported `nativity.dating_null`, then execute a separate `__main__` module via `runpy.run_module`. A normal dispatcher calling its locally defined `build_fixture`/`analyze` receives neither patch, so it emits the null report and exits 0; thus these tests do not demonstrate the required injected-nonzero dispatch behavior or that one nonzero joint gap fails the command.

Decision: ADR-008 now states that the separate __main__ dispatcher imports main from the same package whose dependencies the tests patch. The tests assert calls to that main and each injected dependency before checking the report and status. A scratch dispatcher importing a detached copy instead fails the explicit call assertions, while all fifteen unit tests and static checks pass on the delivered dispatcher.

Question: FAIL: contract FAIL SPEC-030#REQ-001 / ADR-008#DEC-001 governs distinct cohort variables and the three-state relationship outcome, but nativity/dating_null/__init__.py:CohortCell and RELATIONSHIPS lack local @spec/@adr authority; the module header is insufficient. SPEC-030#REQ-002 / ADR-008#DEC-002 governs every reported denominator and gap, but __init__.py:Comparison likewise lacks local authority. Concrete counterexample: changing CohortCell.relationship to a boolean or omitting Comparison.desire_adjusted_gap would alter governed behavior while leaving every cited function unchanged.

Decision: Added local SPEC-030 and ADR-008 citations to CohortCell, Comparison, support and relationship types, and the distinct selection, target and reporting decisions. Removed the unused duplicate RELATIONSHIPS list after confirming no callers. The unit suite, Specks check, static checks and unchanged CLI result were verified.

Question: FAIL: tests FAIL SPEC-030#REQ-001 / ADR-008#DEC-001 is not fully demonstrated: `tests/test_dating_null.py::DatingNullFixtureTests.test_fixture_enumerates_baseline_and_both_selection_stages_exactly` only totals recognized weighted strata and never validates every fixture cell's allowed `support` and `relationship` values. Counterexample: `build_fixture()` can append a zero-weight cell with `support="medium"` or `relationship="divorced"`; all supplied assertions still pass although the controlled cohort contains an unauthorized value.

Decision: The null and positive fixture tests now assert the multiset of every possible valid branch, strict boolean flags and positive rational weights. Adding a zero-weight record with support medium passes the previous fixture tests and is rejected by both current fixtures. All fifteen tests and static checks still pass.

Question: plans\README.md: resolve catalogue ownership for plans\PLAN-030.md before continuing.

Decision: Confirmed the Specks 0.11.0 Windows retirement bug using the original catalogue matcher and the existing plan guide. A disposable package copy normalizes catalogue paths at the retirement call only. The unmodified package records the existing PASS rating, and the same reviewer gates and digest are used for retirement.
