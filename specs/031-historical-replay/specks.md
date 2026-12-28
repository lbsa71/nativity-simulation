---
specks: 1
import: ./spec.md
sha256: f21fb115e34b09e26f506757854b1f67baf5d9c14375bae120ff054ed65d6746
---
# SPEC-031 Historical demographic replay

Status: active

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
