# PLAN-059 Age mechanisms and attribution

Status: active
Epic: Swedish historical calibration
Lane: Age mechanisms
Milestone: Quantified timing and biological sensitivity
Implements: SPEC-059#REQ-001, SPEC-059#REQ-002

Controller owns the age module, flow integration, Swedish profile, comparison runner, tests and report. Check the migration and transition contracts before running. Test attribution separately on artificial panels while running the frozen experiment.

- [x] TASK-059-01 Implement opt-in mechanisms and verify 2024 gross profiles.
- [x] TASK-059-02 Run the paired panel, check decomposition and publish findings.

Observed missing modules, calendar rejection and missing 2024 migration cells before implementation. Completed 336 runs and checked 4,368 annual balances, paired attribution and age bands. The full model fails the 2024 level and reverses the decline. Passed 165 unit and 15 integration tests, Ruff and mypy. [Evidence](../docs/aldersprov.md). Independent retirement review remains open.
