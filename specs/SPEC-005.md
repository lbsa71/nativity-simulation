# SPEC-005 Standard-library runtime

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Standard-library runtime

The production simulation runtime MUST depend only on the Python standard library.

Proposed decision: Keep runtime dependencies empty and isolate testing, linting and typing tools as development-only dependencies.

Question: Confirm acceptance criteria and link a reciprocal ADR before resolving.
