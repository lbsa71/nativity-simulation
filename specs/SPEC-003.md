# SPEC-003 Phase 1 run filtering

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Phase 1 run filtering

The CLI MUST accept repeated scenario selections and an end-year override, and MUST limit execution to the requested scenarios and horizon.

Proposed decision: Parse CLI options into a validated run configuration before dispatching scenario simulations.

Question: Confirm acceptance criteria and link a reciprocal ADR before resolving.
