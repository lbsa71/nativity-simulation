# SPEC-054 Founder warmup and observation

Status: active

## REQ-001 Inputs

Mark the initial population permanently when warmup is requested, never inheriting the flag. Keep the whole population interacting until natural exits. Start a complete measured interval after the last flagged exit only when the chosen criterion is verified. Record founder deaths, departures, remaining stock and censoring separately.

[ADR-028#DEC-001](../adrs/ADR-028.md#dec-001-design)

## REQ-002 Comparison

Keep cumulative founder counters distinct from each tick’s flows, including deaths of later arrivals.

Separate measured outcomes from warmup records. Preserve the exact boundary regardless of stride and allow filtering by initial status and simulated birth versus immigration in both Livslopp viewers. Keep old archives readable.

[ADR-028#DEC-002](../adrs/ADR-028.md#dec-002-evaluation)
