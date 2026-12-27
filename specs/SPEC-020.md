# SPEC-020 Simulation outcome ledger

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Simulation outcome ledger

Simulation reports MUST distinguish period fertility, completed cohort outcomes, intended fertility, partnership, demographic flows and age structure. Each published measure MUST have a reproducible aggregation from the simulation state or event history.

### Acceptance criteria

- For Phase 1, check that age-level live births reconcile to the annual total, that TFR equals the sum of ASFR across ages 15–49, and that age-by-sex closing stocks reconcile to annual population.
- Report cohort mean parity and childlessness by birth year for the cohort reaching 50 according to the Phase 1 exposure rules. Key period fertility separately by calendar year.
- For research outputs, specify the denominator and horizon for intention, intended family size and partnership. Keep expected yearly intention counts, intended family size and realized births distinct in reporting.

### Evidence

[README §15](../README.md) lists the output families. [Phase 1 result files](../docs/phase-1.md#resultatfiler) contain age-specific annual counts for modeled intention and partnership. Intended family size needs its own model variable and output definition.

[ADR-005#DEC-002](../adrs/ADR-005.md#dec-002-report-period-and-cohort-outcomes-separately)

Question: Approve which intended-family-size and partnership measures, horizons and subgroup breakdowns belong in the first calibrated report.
