# SPEC-024 Measurement map

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Measurement map

Each datum used in calibration MUST map through a documented observed variable to a specific outcome or transition. Calibration MUST prevent all latent mechanisms from being freely identified from the same TFR series.

### Acceptance criteria

- For every included measurement, record the study or table, observed variable, population and horizon, compatible simulated outcome or transition, and its role in fitting, checking or informing a prior.
- Map the GGS intention response to an intention or timing measurement conditional on earlier stages. Treat TFR as an aggregate outcome check with no direct interpretation as latent motivation.
- Show controlled cases for a valid measurement map and for an invalid calibration configuration in which TFR is the only evidence offered for all latent mechanisms. The latter must be flagged as underidentified.

### Evidence

[README §19](../README.md) defines the measurement chain and gives intention and TFR examples. [Phase 1 data catalogue](../docs/phase-1.md#datakatalog-för-kommande-kalibrering) is the source inventory rather than an executable map.

[ADR-006#DEC-001](../adrs/ADR-006.md#dec-001-map-observations-to-eligible-model-targets)

Question: Approve the source-to-parameter assignments for the first empirical model, including which outcomes are held out and which latent components may be informed indirectly.
