# SPEC-069 Historic population paths and 95 percent diagnostics

Status: active

## REQ-001 Historical bridge

Join the archived age cells with Swedish gross flows through 2024. Preserve gross directions, published age limits, register transfer groups and residuals. Verify overlap stocks and national totals. Replay the full age path starting once from 1965.

[ADR-043#DEC-001](../adrs/ADR-043.md#dec-001-bridge)

The 1968–1999 differences MUST match the archived SPEC-031 comparison exactly. Require exact agreement outside this archive.

## REQ-002 Population emulation

Predict births and deaths from past information, compare free and supplied migration, report stock and age errors. Cover all feasible years. Keep unavailable flows missing. Include a continuous age projection without stock resets and shorter held-out horizons. Keep inherited compatibility out of the model.

[ADR-043#DEC-002](../adrs/ADR-043.md#dec-002-projections)

## REQ-005 Documented events

Test dated temporary crises and phased technological changes against zero change and displaced dates, with an explicit sign, magnitude, channel and horizon. Separate assumed effects from observed history. No outcome-based shock selection or undocumented exceptions.

[ADR-043#DEC-005](../adrs/ADR-043.md#dec-005-events)

## REQ-004 Sparse updates

Support occasional dated rate corrections without overwriting simulated people or reading the correction year's outcome. Show what changed and retain the frozen control.

[ADR-043#DEC-004](../adrs/ADR-043.md#dec-004-sparse-updates)

## REQ-006 Short memory sensitivity

After inspection of the initial scores, compare the last completed year of rates with the five-year fit. Preserve every original row, include both observed openings and carried stocks, and label this as post hoc.

[ADR-043#DEC-006](../adrs/ADR-043.md#dec-006-short-memory)

## REQ-003 Diagnostic target

Report an exploratory 95 percent target by outcome with useful error margins, counts, errors and baseline comparisons. Assess interval coverage separately with only earlier forecast errors. Reject hindsight leakage and avoid claims of independent trials, causal adequacy or accepted empirical thresholds.

[ADR-043#DEC-003](../adrs/ADR-043.md#dec-003-scoring)
