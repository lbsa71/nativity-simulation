# PLAN-071 Statistical compatibility

Status: active
Epic: Swedish historical calibration
Lane: Statistical evaluation
Milestone: Assess Sweden with whole simulated paths

Implements: SPEC-071#REQ-001, SPEC-071#REQ-002, SPEC-071#REQ-003, SPEC-071#REQ-004, SPEC-071#REQ-005

npx @lbsa71/specks@0.11.1 --version returned 0.11.1. Baseline 240 unit tests pass.
SPEC-071 and ADR-045 recorded before this plan. Tests in tests/test_chance.py use deterministic doubles. Scoring can proceed independently on in-memory annual vectors. Combine only after recursion and scoring pass.

- [x] TASK-071-01 Recursive SCB simulation in nativity/chance_path.py with synthetic counts and flow balance.
- [x] TASK-071-02 Block draws from frozen training pairs in chance_path.py with artificial year labels.
- [x] TASK-071-03 Independent pilot and rank scoring in nativity/chance_score.py with ties and sustained offsets.
- [x] TASK-071-04 Parity closure, local data isolation and exports in nativity/chance_panel.py and documentation. Verify identical outputs on rerun.
- [x] TASK-071-05 Add a separate strict accuracy target on the same simulated vectors before any Swedish scoring.
- [x] TASK-071-06 Verify the constant pilot fix against the original paths.

Missing modules first failed seven unit tests. The eighth reproduced a degenerate timing scale before the fix. All 248 unit and 16 integration tests pass, as do Ruff and mypy. [Evidence](../docs/slump-och-precision.md) covers 5,600 trajectories. Reproduction matches all five tables. Independent retirement review remains open.
