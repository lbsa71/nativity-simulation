# SPEC-049 External events and population pyramids

Status: active

## REQ-001 Apply dated disturbances

Allow named bounded scenarios for migration waves, epidemics and war, combining temporary entry, exit, death and attempt changes. Preserve unaffected risks and unchanged simulations without disturbances. Distinguish scenarios from measured causes.

[ADR-023#DEC-001](../adrs/ADR-023.md#dec-001-exposure)

## REQ-002 Compare complete age structures

Expose discrepancies between published totals and age cells.

The range must retain its last calendar year when opening at the first saved time.

In Livslopp show the full resident population by sex and age at any stored time and compare shares with dated Swedish observations. Account for sample size, incomplete reference coverage and the difference between annual and within-year times. Preserve person navigation.

[ADR-023#DEC-002](../adrs/ADR-023.md#dec-002-comparison)
