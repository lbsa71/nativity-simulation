# SPEC-057 Swedish birth counts and age structure

Status: active

## REQ-001 Inputs

Retain national live births by mother's age and corresponding female birth-cohort exposure for 1968–2024. Reconcile all years, keep open age groups and unknowns as residuals and disclose reporting changes.

Report published national discrepancies separately from age residuals and never silently repair them.

[ADR-031#DEC-001](../adrs/ADR-031.md#dec-001-design)

## REQ-002 Comparison

Assess whether shifts in size and age structure alone reproduce Swedish declines and rises. Show both an exact decomposition and a baseline-rate counterfactual. Keep all-order births distinct from first motherhood. No causal inference or model tuning.

[ADR-031#DEC-002](../adrs/ADR-031.md#dec-002-evaluation)
