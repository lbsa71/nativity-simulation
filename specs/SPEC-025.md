# SPEC-025 Observable-node data catalogue

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Observable-node data catalogue

The initial state-transition model MUST publish a catalogue covering each observable model node and identifying data gaps separately from observations.

### Acceptance criteria

- Reconcile the catalogue to the inventory of observable model states, stage counts and outcome measures. Each entry gives the node definition, unit, relevant risk set or denominator, and evidence source and coverage where known.
- Classify each entry as directly observed, represented by a proxy, or lacking a verified source. For a latent construct, name an observable proxy and identify the measurement assumptions.
- Document existing gaps around attempts, conception, pregnancy outcomes and births without explicit intention. Distinguish the synthetic values from empirical data.

### Evidence

[README §20 Phase 1](../README.md) requires an observable-node catalogue. [The current catalogue](../docs/phase-1.md#datakatalog-för-kommande-kalibrering) covers sources by mechanism and marks known gaps, with several stages grouped together.

[ADR-006#DEC-001](../adrs/ADR-006.md#dec-001-map-observations-to-eligible-model-targets)

Question: Approve the catalogue's acceptance scope and priorities for source gaps, including which future observations should be required for the first calibration.
