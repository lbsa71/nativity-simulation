# PLAN-067 Fertility across partnerships

Status: active
Epic: Swedish historical calibration
Lane: Fecundability
Milestone: Isolate persistent partner effects on both transitions

Implements: SPEC-067#REQ-001, SPEC-067#REQ-002, SPEC-067#REQ-003

Specks 0.11.1. Independent controlled comparison and population analysis share validated profiles. Controller integrates the event stream and runs both after the profile tests. Separate synthetic fixtures for each lane.

- [x] TASK-067-01 Implement stable profiles and partner comparisons including reunions and former couples.
- [x] TASK-067-02 Replay Swedish controls and audit progression and exposures.

TASK-067-01 includes the childless subset, with an independent opening replay for each seed.

The initial tests exposed missing profile and follow-up support. The ten new tests pass. [Evidence](../docs/partnerbyte.md) covers 360 runs, 24 opening checks, 3,720 annual balances, repeatable controls and paired uncertainty. Independent retirement review remains open.
