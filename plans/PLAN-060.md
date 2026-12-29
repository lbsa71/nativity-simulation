# PLAN-060 Swedish timing diagnostic

Status: active
Epic: Swedish historical calibration
Lane: Timing diagnostic
Milestone: Checked whether schedule shifts recover observed counts
Implements: SPEC-060#REQ-001, SPEC-060#REQ-002

Controller owns the observational comparison, tests and report. Check ages before interpreting historical sensitivity. Results are excluded from parameter selection.

- [x] TASK-060-01 Verify age observations and curve translation.
- [x] TASK-060-02 Check timing and previous-trend scenarios and document limitations.

Observed missing module before implementation. Checked the 52 SCB parent age cells and independently reproduced all 100 timing projections. All 165 unit and 15 integration tests, Ruff and mypy passed. [Evidence](../docs/tidsforskjutning.md). Independent retirement review remains open.
