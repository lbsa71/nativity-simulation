# PLAN-038 Run the three research maps

Status: active
Lane: Synthetic exploratory models
Milestone: Reproducible coupled life-course runs at configurable resolution
Implements: SPEC-038#REQ-001, SPEC-038#REQ-002, SPEC-038#REQ-003

Agree on diagram IDs and scenario controls first. Verify individual transitions on controlled histories before testing end-to-end CLI output. Keep the existing simulator unchanged.

- [x] TASK-038-01 Graph, directed-link checks and parameter validation.
- [x] TASK-038-02 Household, demographic and reproductive transitions.
- [x] TASK-038-03 Replay reports, CLI and sensitivity runs.

Controller observed missing modules on initial tests. Additional failing cases included split ordering, partner ID dependence, newborn cohort, within-tick delays and template replay. See [run evidence](../docs/flodesmodell.md). Independent retirement remains open.
