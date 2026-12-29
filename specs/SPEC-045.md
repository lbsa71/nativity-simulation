# SPEC-045 Reproductive clock

Status: active

## REQ-001 Resolve events at continuous times

Allow exact conception, loss, termination, delivery and recovery times. Unused exposure MUST remain usable in the same step. Keep legacy runs reproducible.

[ADR-019#DEC-001](../adrs/ADR-019.md#dec-001-design)

## REQ-002 Repeat the comparisons

Separate the reporting interval from model dynamics. Compare 1, 4 and 12 updates per year, controlled rounding, age and fertility cases using the previous trials.

[ADR-019#DEC-002](../adrs/ADR-019.md#dec-002-evaluation)
