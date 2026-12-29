# PLAN-048 Bounded calibration

Status: active
Epic: Swedish individual model
Lane: Calibration
Milestone: Frozen forward comparison
Implements: SPEC-048#REQ-001, SPEC-048#REQ-002

Specks seed and version confirmed 0.11.1. Controller owns calibration.py, opening options, deterministic unit tests and docs. Run the tests before the parameter trials. Record the frozen choice before obtaining the withheld age table.

- [x] TASK-048-01 Run bounded selection on 2024.
- [x] TASK-048-02 Report new runs against 2025 after selection.

Confirmed missing calibration module before implementation. Ran 84 selection and 48 forward trials. [Three measures passed, three uncertain, one miss](../docs/kalibrering.md). 135 unit tests, 11 integration tests, Ruff and mypy passed. Independent retirement review remains open.
