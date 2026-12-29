# SPEC-061 Swedish parity calibration and restart experiment

Status: active

## REQ-001 Separate transitions

Calibrate four independently adjustable transition parameters against observed Swedish first, second, third and fourth-or-later births. Record maternal person-time at risk separately from observed birth-order counts and do not claim conditional validation without an observed denominator. Verify against national totals. Preserve missing orders and count twins as two ordered births. Default scenarios MUST retain their original behavior.

[ADR-035#DEC-001](../adrs/ADR-035.md#dec-001-design)

## REQ-002 Start sensitivity and controls

Test the sibling increase with multiple calendar starts, change only opening attempts as an additional control and distinguish births following a simulated delivery from births following pre-existing children. Rerun the frozen age panel with the selected four parameters. Evaluate time paths and errors by order on later years and document the residuals and uncertainty.

[ADR-035#DEC-002](../adrs/ADR-035.md#dec-002-evaluation)
