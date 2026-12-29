# SPEC-048 Bounded Swedish calibration

Status: active

## REQ-001 Separate selection from evaluation

Keep a finite candidate set, deterministic loss and distinct seeds. Select only on 2024. Freeze the winner before evaluating 2025 maternal age groups. Preserve unmodified SE2024. Separate the already inspected aggregate from new tests. Record every trial, reference and input.

[ADR-022#DEC-001](../adrs/ADR-022.md#dec-001-selection)

## REQ-002 Measure closeness

Report mean, run dispersion, uncertainty of the mean and absolute error relative to a fixed practical margin. A noisy result cannot pass just because the spread is large. Check groups and a persistence baseline before claiming predictive skill. Keep inconclusive and adverse results visible.

[ADR-022#DEC-002](../adrs/ADR-022.md#dec-002-evaluation)
