# SPEC-024 Measurement map

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Measurement map

Every calibration datum MUST map through a documented observed variable to a specific latent component, and latent parameters MUST NOT all be calibrated freely against the same TFR series.

Proposed decision: Maintain a machine-readable measurement map and validate parameter-to-observation identifiability before calibration.

Question: Confirm acceptance criteria and link a reciprocal ADR before resolving.
