# PLAN-031 Extend the observed Swedish replay to 1968

Status: done

Implements: SPEC-031#REQ-001, SPEC-031#REQ-002, SPEC-031#REQ-003

Deliver a replay command, two frozen SCB inputs, and Swedish notes for the three backward checkpoints. The model uses the finest common age resolution in each window and preserves discrepancies between editions. Run the pre-RTB transition at 95+ and check the long 100+ run from 1969 for an invalid trajectory. This work does not select data for empirical calibration. Specks 0.11.0.

- [x] TASK-031-01 Implement the observed replay and reproduce the historical checkpoints.

Controller verification: focused suite failed before implementation, then unit and static checks passed. Three fixtures ran successfully and the 100+ countercheck stopped as expected.

Changed files: ["nativity/historical_replay.py","tests/test_historical_replay.py"]

Question: specs/SPEC-032.md: SPEC-032#REQ-001 needs a decision reference.

Decision: The additional README draft now links a reciprocal proposed ADR while remaining blocked for the operator. Repository check passes and the historical replay requirements and implementation are unchanged.
