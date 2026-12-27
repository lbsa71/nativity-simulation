# SPEC-013 Event-history timing

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Event-history timing

The event-history model MUST keep distinct hazards for relationship formation, cohabitation, desire, three-year intention, attempts, first birth, separation, second birth and third birth. Reporting MUST distinguish age and spacing effects from completed fertility.

### Acceptance criteria

- For each modeled hazard, document the time step, event and eligible risk set. Second-birth exposure includes age and time since first birth, and third-birth exposure begins after the second birth.
- On a synthetic postponed-birth schedule with unchanged final parity, period and age-at-birth measures change while completed cohort fertility stays equal. On a synthetic stopped-childbearing schedule, completed cohort fertility changes.
- The validation report provides age-specific rates or spacing and completed fertility side by side, with the cohort maturity rule recorded.

### Evidence

[README §§8 and 12](../README.md). [Phase 1](../docs/phase-1.md) has annual partnership, timing and parity flows plus period and cohort outputs. It groups cohabitation into partnered status and carries no time-since-last-birth state.

[ADR-003#DEC-004](../adrs/ADR-003.md#dec-004-use-event-specific-risk-sets-and-timing)

Question: Approve the event-history time resolution, hazard link functions, and state data for cohabitation and time since the previous birth.
