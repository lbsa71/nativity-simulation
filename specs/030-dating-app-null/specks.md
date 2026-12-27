---
specks: 1
import: ./spec.md
sha256: 94a47f7d7aeef3fd568b23de82e9d4f4483225b61c1fb8af72585b2da962807b
---
# SPEC-030 Synthetic dating-app selection null test

Status: done

## REQ-001 Build the controlled cohort

From: FR-001

The fixture's cell fields, support levels and relationship outcome values belong to this requirement. Every fixture record, including the records in the positive control, represents a supported branch with positive exact weight.

[ADR-008#DEC-001](../../adrs/ADR-008.md#dec-001-enumerate-the-synthetic-cohort-exactly)

## REQ-002 Measure both stages of selection

From: FR-002

The exact comparison record and its exposure denominators and gaps belong to this requirement.

[ADR-008#DEC-002](../../adrs/ADR-008.md#dec-002-standardize-each-comparison-to-the-initial-cohort)

## REQ-003 Report and verify the null

From: FR-003

[ADR-008#DEC-001](../../adrs/ADR-008.md#dec-001-enumerate-the-synthetic-cohort-exactly) · [ADR-008#DEC-003](../../adrs/ADR-008.md#dec-003-keep-the-diagnostic-a-separate-command)

Review: PLAN-030 (REQ-001, REQ-002, REQ-003) Blind PASS eb03af11613756c7e6603e5fb9dd68756ca8028f1651cc728bf7bfab7a0e7b17 SPEC-030 pin and reciprocal ADR-008 links are valid; implementation and tests cover exact positive cohort branches, all three starting-cohort-standardized comparisons, full JSON dispatch, positive control, and failure on any nonzero joint gap, with local authority citations and controller-confirmed passing checks.
