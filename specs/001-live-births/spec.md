# Total live births by age

## Scenario

An age with 2.5 planned and 1.125 default-path live births reports 3.625 live births. If both pathways yield zero live births, the total is zero. Reading the total after either component changes reflects the new counts.

The uppercase keyword follows [RFC 8174](https://www.rfc-editor.org/info/rfc8174/).

### Functional Requirements

- **FR-001**: For each modeled maternal age in a scenario-year, the reported expected total of live births MUST equal the sum of expected live births through the planned and default pathways, preserving fractional expected counts.

## Success criteria

Unit tests verify the total with both pathways, either pathway alone, two zero counts, and revised counts. The [Phase 1 model description](../../docs/phase-1.md) documents the two pathways and the birth counts by age.
