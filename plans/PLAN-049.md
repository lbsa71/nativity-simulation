# PLAN-049 External events and population pyramids

Status: active
Epic: Swedish individual model
Lane: Dated population changes
Milestone: Inspect age structure across external shocks
Implements: SPEC-049#REQ-001, SPEC-049#REQ-002

Controller owns shock settings and tests, then comparison data and viewer. Both share scenario times. Check deterministic exposure, stock aggregation, real SCB coverage and a local archive.

- [x] TASK-049-01 Apply shocks to exposures and run paired examples.
- [x] TASK-049-02 Compare all residents by age and sex with historical data.

Check historical stock residuals including 1861 and 2025 before rendering.

Check both year labels in the browser after the default opening changed.

Observed missing module, stock discrepancy, missing page option and incorrect final year before fixes. Tested 137 unit and 11 integration cases, Ruff, mypy, SQLite, standalone viewer, mobile width and 166 dated references. [Paired scenario evidence](../docs/chocker.md). Independent retirement review remains open.
