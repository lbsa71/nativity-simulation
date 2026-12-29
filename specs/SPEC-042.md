# SPEC-042 Follow multi-generation runs in SQLite

Status: active

## REQ-001 Stream a complete archive

A batch MUST optionally save a fresh SQLite file without retaining historical frames in memory. Preserve event order, person IDs, family links, exits, scenario, stride, initial and final states, and existing numerical results. Reject collisions and unfinished archives.

[ADR-017#DEC-001](../adrs/ADR-017.md#dec-001-stream-the-shared-projection)

## REQ-002 Browse a bounded selection

Livslopp MUST support read-only loopback access to one completed file. Preserve the standalone viewer, names, time controls, cohort and event filters, economic history and navigation to relatives. Page residents and load only requested histories. Do not present future events as current.

[ADR-017#DEC-002](../adrs/ADR-017.md#dec-002-serve-selected-records)

## REQ-003 Measure local capacity

Report measured runtime, peak process memory, storage, actual population and family depth, lookup cost and limitations. Separate estimates from observed runs.

[ADR-017#DEC-003](../adrs/ADR-017.md#dec-003-measure-the-whole-run)
