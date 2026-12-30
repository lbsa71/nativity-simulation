# PLAN-075 Sibling affordability

Status: active
Epic: Swedish historical calibration
Lane: Siblings
Milestone: Locate and challenge the 2022 reversal

Implements: SPEC-075#REQ-001, SPEC-075#REQ-002, SPEC-075#REQ-003, SPEC-075#REQ-004, SPEC-075#REQ-005

npx @lbsa71/specks@0.11.1 --version returned 0.11.1. Baseline 278 unit tests passed. SPEC-075 and ADR-049 precede this plan. Independent synthetic tests in tests/test_pressure.py cover the data, budget and paired contrasts. Integrate after agreeing on annual factors indexed by prior parity. The panel needs the frozen input tables and working controls before assessment.

- [x] TASK-075-01 Own pressure_data.py. Test missing and repeated months, housing exclusion and tenure weights. Retrieve the SCB series and check independent totals.
- [x] TASK-075-02 Own pressure_budget.py. Use synthetic monthly changes to test timing, neutrality, tenure exposure and response bounds. Verify all cells.
- [x] TASK-075-03 Own pressure_panel.py and a narrow hook in controls_panel.py. Test fixed first counts and isolated sibling changes. Replicate PEHD, then run all controls.
- [x] TASK-075-04 Own pressure_effects.py, exports and Swedish findings. Test cancellation, paired effects and exclusion of given outcomes before integration. Reconcile all published controls.
- [x] TASK-075-05 Own pressure_observed.py. Independently test budget shares and equal-age frequencies, then verify the 18 SCB comparisons and HFD trends outside the scoring process.

Red fixtures preceded implementation. All 288 unit tests and 16 integration tests pass. Ruff and mypy pass. The free baseline reproduced SPEC-073. Independently checked 27 scenarios, 8,748 household-month calculations, early equality, contrasts, rank arithmetic and cumulative goals. The 18 external household comparisons and Swedish conditional frequencies are in the [report](../docs/syskon-ekonomi.md). No model meets the joint goals. Independent retirement review remains open.
