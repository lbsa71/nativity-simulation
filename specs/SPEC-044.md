# SPEC-044 Explain population growth and time steps

Status: active

## REQ-001 Reconcile populations and cohorts

Account for entries and exits, births by generation and parity, adult age exposure and start composition. Verify closed balances and test alternative migration, initial age and fertility scenarios.

[ADR-018#DEC-003](../adrs/ADR-018.md#dec-003-separate-clock-tests-from-estimation)

## REQ-002 Isolate tick effects

Compare several seeds across resolutions. Check time at risk, rounding and a controlled clock with shared draws. Report uncertainty and mechanisms without changing production rates.

[ADR-018#DEC-003](../adrs/ADR-018.md#dec-003-separate-clock-tests-from-estimation)
