# SPEC-008 Reproductive event chain

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Reproductive event chain

The individual event-history model MUST distinguish latent motivation, desire, partner availability, joint willingness, timing, attempts, conception, pregnancy outcome and live birth. It MUST track the default path separately from active attempts.

### Acceptance criteria

- For a scripted sequence of state changes, the event history records the risk set, event type and time for each modeled transition. A conception without a live-birth outcome leaves parity unchanged.
- Each planned live birth traces to a planned conception. A birth on the default path carries its own route and contributes once to the total.
- Fixtures with pregnancy continuing across step boundaries, pregnancy ending without live birth, and a competing separation demonstrate that event ordering and observation dates follow the approved rules.

### Evidence

[README §3](../README.md) calls for event-history or competing-risk processes. [Phase 1](../docs/phase-1.md) exposes expected stage counts and applies the pregnancy outcome within the same year.

[ADR-003#DEC-002](../adrs/ADR-003.md#dec-002-keep-reproductive-events-distinct)

Question: Approve the individual model's time step and pregnancy states, and decide how concurrent separation, conception and pregnancy outcomes are ordered.
