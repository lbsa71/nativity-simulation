# SPEC-063 Swedish first births as external input

Status: active

## REQ-001 Conditional replay

Lock the first live child of each mother by year and maternal age reached using the Swedish first-order cells, preserving both tails. Keep unknown order separate and never use observed siblings for assignment or fitting. Carry the subsequent trajectory with the mother, including additional babies in a first multiple delivery. Leave pre-existing maternal histories unchanged in the conditional contrast. Check every assigned cell and disclose sparse support. Include a separate dynamic sensitivity with live scaled first deliveries.

[ADR-037#DEC-001](../adrs/ADR-037.md#dec-001-design)

## REQ-002 Residual wave

Repeat SPEC-062 arms and the 2020 restart reference, retaining paired seeds. Contrast free, annual-only and annual-by-age inputs, and the live intervention. Report observed and simulated sibling changes at endpoints and triennia, late absolute errors, residual by order and uncertainty. Only later births are independent outcomes in this exercise.

[ADR-037#DEC-002](../adrs/ADR-037.md#dec-002-evaluation)
