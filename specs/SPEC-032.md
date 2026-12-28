# SPEC-032 Individual socioeconomic and personal life-course state

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Individual socioeconomic and personal life-course state

The individual research model MUST represent education, employment and income, housing, contraceptive status, biological fertility, identity, and social-network state as distinct time-indexed variables alongside demographic and reproductive state. Each changing variable MUST have an explicit transition, while fixed variables MUST be declared immutable. This covers the agent state and update cycle proposed in README §§2 and 15 but not required by SPEC-006 through SPEC-015.

Proposed decision: Add a compositional AgentState with separate demographic, socioeconomic, relationship, reproductive, biological, and network components. Transition modules consume the previous state and societal environment, emit explicit state changes and events, and remain separate from the existing deterministic Phase 1 aggregate model.

Question: Confirm acceptance criteria and link a reciprocal ADR before resolving.
