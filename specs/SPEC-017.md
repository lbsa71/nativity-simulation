# SPEC-017 SCB observation layer

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 SCB observation layer

The observation layer SHOULD use SCB as its primary source and MUST support simultaneous comparison of TFR, ASFR, first- and subsequent-birth hazards, completed cohort fertility, cohort childlessness and mean age at first birth.

Proposed decision: Use versioned source adapters that normalize SCB series into a shared observation schema and joint calibration target.

Question: Confirm acceptance criteria and link a reciprocal ADR before resolving.
