# PLAN-077 Third births

Status: active
Epic: Swedish historical calibration
Lane: Siblings
Milestone: Distinguish delayed third births from stopping at two

Implements: SPEC-077#REQ-001, SPEC-077#REQ-002, SPEC-077#REQ-003

npx @lbsa71/specks@0.11.1 --version returned 0.11.1. Baseline 294 unit tests passed. SPEC-077 and ADR-051 precede this plan. Independent evidence and transition tasks use an annual share and a per-trial draw callback. Both precede the matched replay. Synthetic checks in tests/test_third.py.

- [x] TASK-077-01 Own third_data.py. Test missing KI months, matching ages, exposure and delayed signals with small tables. Validate real input coverage.
- [x] TASK-077-02 Own third_queue.py and narrow hooks in sibling_risk.py, controls_panel.py and pressure_panel.py. Test conservation, age, duration, merged pools, bounded exits, releases and permanent reservations.
- [x] TASK-077-03 Own third_panel.py, results and Swedish documentation. Test matched changes and the censored comparison. Reproduce earlier controls and check every goal.

Failing fixtures preceded implementation. All 300 unit tests and 16 integration tests pass. Ruff and mypy pass. Verified 105 KI cells, 180 Swedish age-years, 120 cohort observations and 27 panels including four exact baseline replications. Checked queue balances, annual and cumulative arithmetic, matching before changes, paired means and identical stop and long-wait paths. All scenarios miss the joint goals. See the [Swedish report](../docs/tredje-barnet.md). Independent retirement review remains open.
