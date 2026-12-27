# SPEC-001 Total live births by age

Status: implemented

## REQ-001 Sum the live-birth pathways

For each modeled maternal age in a scenario-year, the reported expected total of live births MUST equal the sum of expected live births through the planned and default pathways. Preserve fractional expected counts in the total.

An age with 2.5 planned and 1.125 default-path live births reports 3.625 live births. If both pathways yield zero live births, the total is zero.

The [Phase 1 model description](../docs/phase-1.md) documents the two pathways and the birth counts by age. [ADR-001#DEC-001](../adrs/ADR-001.md#dec-001-derive-the-total-from-pathway-counts) records the aggregation choice.
