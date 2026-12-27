# SPEC-012 Partner matching market

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Partner matching market

The individual model MUST separate partner formation and dissolution from reproductive agreement and compare a veto rule with a negotiated rule on the same eligibility and matching inputs.

### Acceptance criteria

- A matching fixture records which candidates are eligible and demonstrates formation and dissolution independently of their reproductive agreement.
- For a couple with strongly asymmetric attempts probabilities, the veto variant follows the approved minimum rule. The negotiated variant exposes its separate rule and receives the same couple states and pairing history.
- Report partnership, joint willingness and attempts separately so that changes caused by candidate access can be distinguished from changes caused by agreement.

### Evidence

[README §7](../README.md) describes matching plus couple-level decisions. [Phase 1](../nativity/fertility.py) represents partnership and joint willingness with separate expected counts and a fixed proxy for agreement.

The [research inventory](../docs/forskningssparbarhet.md#prioriterad-hypotes--upplevt-överflöd-av-möjliga-partner) records a priority hypothesis about perceived partner alternatives and a competing hypothesis about better matches. Both are proposals for testing.

[ADR-003#DEC-003](../adrs/ADR-003.md#dec-003-separate-matching-from-reproductive-agreement)

Question: Approve the eligible partner population and matching variables, the negotiated agreement rule, and which observed partnership outcomes will constrain it.
