# SPEC-019 Separate normative evaluation

Status: implemented

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Separate normative evaluation

The positive demographic model MUST produce outcomes without optimizing TFR or applying policy preference weights. Any policy evaluator must remain a consumer of simulation outputs.

### Acceptance criteria

- A Phase 1 simulation runs with scenario inputs alone and returns the demographic outcomes without requesting a target birth rate or valuation weights.
- The simulator reports births and migration through their separate physical flows and publishes no ranking or policy score.
- If a policy evaluator is commissioned, its objective terms, weights and costs are separately named inputs. Running it with different weights leaves the same demographic outputs unchanged.

### Evidence

[README §14](../README.md) places policy objectives outside the positive model. [Phase 1](../nativity/simulation.py) produces demographic outcomes without an evaluator. Commissioning a separate evaluator and choosing its objectives are future policy decisions.

[ADR-005#DEC-003](../adrs/ADR-005.md#dec-003-keep-policy-objectives-outside-the-simulator)
