# SPEC-026 Empirical transition hazards

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Empirical transition hazards

Transition hazards SHOULD be empirically estimated for events with suitable, authorized microdata. The analysis MUST identify gaps where a hazard cannot be estimated from the available observations.

### Acceptance criteria

- For a supported transition, document data provenance, exclusions, event definition, time origin, exposure, risk set, censoring or competing events, and the fitted estimate with uncertainty.
- For a fixture with known events and exposures, demonstrate that the hazard uses the eligible risk set. Map the estimate to the simulator's time scale and transition.
- Mark unsupported events and record whether a sensitivity range, an external prior or a stronger data source is needed.

### Evidence

[README §20 Phase 2](../README.md) proposes hazard estimation where microdata exist. [Phase 1](../docs/phase-1.md) has assumed transitions and a candidate source catalogue.

[ADR-006#DEC-005](../adrs/ADR-006.md#dec-005-estimate-each-event-on-its-own-risk-set)

Question: Approve the first transitions to estimate, data access and cohorts, and the estimation assumptions for events with competing risks or censoring.
