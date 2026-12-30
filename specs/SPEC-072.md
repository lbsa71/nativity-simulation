# SPEC-072 Swedish sibling, mortality and registration controls

Status: active

## REQ-001 Siblings

Forecast sibling births from age, previous parity and time since birth. Use Swedish data through 2015 only, separate measured and reconstructed history, preserve the eligible population and distinguish 1→2, 2→3 and later births. Compare against identical first-birth rules with age alone and with parity alone. New mothers MUST NOT immediately enter the next transition in the same year.

[ADR-046#DEC-001](../adrs/ADR-046.md#dec-001-families)

## REQ-002 Mortality

Estimate long-run age and sex specific mortality change from earlier exposure and deaths. Isolate the temporary crisis, a displaced date and the zero-trend case. Preserve gross migration, nonnegative stocks and exact annual balance.

[ADR-046#DEC-002](../adrs/ADR-046.md#dec-002-mortality)

## REQ-003 Registration

Verify the published national SCB adjustment components against the derived totals every year. Reject a missing, repeated or unreconciled year. Do not attribute individual residual cells to national causes.

Independently reconcile annual stock changes against reported flows by age and sex, including newborns and the open age group. Show the register residual, cumulative contribution and remaining flow error. These residuals MUST NOT update simulated stocks, hazards or precision scores.

[ADR-046#DEC-003](../adrs/ADR-046.md#dec-003-ledger)

## REQ-005 Matched first births

After seeing first-birth drift, isolate siblings by using the exact same simulated first-birth total in each paired year from the mortality-only arm. Contrast flat with weighted spacing. No observed test-year first births may enter. Retain the original primary result.

[ADR-046#DEC-005](../adrs/ADR-046.md#dec-005-matched)

## REQ-004 Evaluation

Run the frozen SPEC-071 statistical and strict accuracy tests over 2016–2024. Reproduce the original primary control, isolate changes and show the joint result, cumulative deviations, parity and age diagnostics. Keep weak or failed results visible. Use only aggregate public outputs and label assumptions and prior visibility of outcomes.

[ADR-046#DEC-004](../adrs/ADR-046.md#dec-004-comparison)
