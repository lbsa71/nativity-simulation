# SPEC-029 Constant-motivation falsification milestone

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Constant-motivation falsification milestone

The first empirical milestone MUST test whether a small set of changes in downstream transitions can jointly explain Swedish period fertility, completed cohort fertility and the 2012–2021 intention change while keeping latent motivation stable.

### Acceptance criteria

- Predefine the allowed downstream changes, the ordering used to compare simpler and more complex sets, each outcome's error measure and threshold, and the fit-versus-validation split.
- For each tested set, report all three observed and simulated outcome families and the separate errors. Call a candidate jointly acceptable only when all three pass their approved criteria.
- Compare the best constant-motivation candidate with a matched alternative that can change motivation. Report which constraints failed and characterize the result as unsupported or inconclusive if evidence or identification cannot distinguish the alternatives.

### Evidence

[README §20's first milestone](../README.md) asks for a falsifiable joint test. [Phase 1 counterfactuals](../docs/phase-1-counterfactuals.md) demonstrate the experiment design with synthetic inputs.

[ADR-007#DEC-004](../adrs/ADR-007.md#dec-004-evaluate-the-constant-motivation-hypothesis-jointly)

Question: Approve the candidate mechanisms, definition of a minimal change set, benchmark windows and joint acceptance thresholds before claiming an empirical result.
