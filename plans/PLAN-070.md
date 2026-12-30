# PLAN-070 Swedish birth turning points

Status: active
Epic: Swedish historical calibration
Lane: Birth turning points
Milestone: Reconcile historical changes and test the original 95 percent target

Implements: SPEC-070#REQ-001, SPEC-070#REQ-002, SPEC-070#REQ-003, SPEC-070#REQ-004, SPEC-070#REQ-005, SPEC-070#REQ-006

Specks 0.11.1 version confirmed. Decomposition and signal construction share year, age and order keys. Integrate their outputs into the panel only after validating their synthetic fixtures.

- [x] TASK-070-01 HFD comparison and reconciled change.
- [x] TASK-070-02 Lagged context and event controls.
- [x] TASK-070-03 Continuous and one-step comparison.
- [x] TASK-070-04 Compare direct responses after reviewing the original panel.
- [x] TASK-070-05 Countercheck benefits after the 1995 miss.
- [x] TASK-070-06 Separate turn timing from levels after direction checks.

Initial tests exposed missing decomposition, signals, forecast, direct response, benefit and timing support. Eight focused tests now pass. [Evidence](../docs/vandpunkter.md) covers 30 variants and paired modes. Earlier results were reproduced unchanged. Independent retirement review remains open.
