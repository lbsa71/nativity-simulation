# SPEC-032 Individual socioeconomic and personal life-course state

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Individual socioeconomic and personal life-course state

The individual research model MUST represent education, employment and income, housing, contraceptive status, biological fertility, identity, and social-network state as distinct time-indexed variables alongside demographic and reproductive state. Each changing variable MUST have an explicit transition, while fixed variables MUST be declared immutable. This covers the agent state and update cycle proposed in README §§2 and 15 but not required by SPEC-006 through SPEC-015.

### Draft acceptance criteria

- In an approved individual history fixture, initialize each approved state variable. Record its update or explicitly retain its value at each applicable event.
- Demonstrate a change in one approved socioeconomic variable can be observed independently of partnership, reproductive and demographic states.
- Identify which state variables have data-supported transitions and which still require an observation or approved assumption.

[ADR-003#DEC-005](../adrs/ADR-003.md#dec-005-proposed-composition-of-individual-state)

Question: Approve the first individual state variables, the update rules or data governing them, and which of education, work and income, housing, contraception, biological fertility, identity and social networks are required in the first version.
