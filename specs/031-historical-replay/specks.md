---
specks: 1
import: ./spec.md
sha256: f21fb115e34b09e26f506757854b1f67baf5d9c14375bae120ff054ed65d6746
---
# SPEC-031 Historical demographic replay

Status: done

## REQ-001 Harmonize the observation window

From: FR-001

Verify per-cell pooling and explicit rejection of blank required codes and counts in opening and replay-year rows. Exercise missing required CSV headers, a short row with fewer fields than the header, and full-width rows with blank values.

[ADR-009#DEC-001](../../adrs/ADR-009.md#dec-001-harmonize-at-the-coarsest-observed-open-age)

## REQ-002 Replay observed flows

From: FR-002

Verify cell placement after aging and flow application in addition to the resulting population totals. Births and immigration add to the stock. Deaths and emigration subtract.

[ADR-009#DEC-001](../../adrs/ADR-009.md#dec-001-harmonize-at-the-coarsest-observed-open-age) · [ADR-009#DEC-002](../../adrs/ADR-009.md#dec-002-keep-replay-modes-and-source-residuals-visible)

## REQ-003 Report source disagreements

From: FR-003

Verify the reported residual and mean absolute cell error for each year of a multi-year fixture.

[ADR-009#DEC-002](../../adrs/ADR-009.md#dec-002-keep-replay-modes-and-source-residuals-visible)

Review: PLAN-031 (REQ-001, REQ-002, REQ-003) Blind PASS 0b63cf3c77e8a9561d11f36447303aa51dd31f0036f50ff355443241a78eeebb REQ-001–003 match ADR-009, implementation, focused unit evidence, reciprocal links, pinned spec, affected docs, and the controller’s successful suite result.
