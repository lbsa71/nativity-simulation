# SPEC-062 Time since the previous birth

Status: active

## REQ-001 Separate waits

Allow distinct minimum months after the mother's last live delivery before entering planned couple attempts for children two, three and four or later. A first child has no sibling clock. Retain the six-month floor and existing plans, treatments, pregnancy, unplanned route and ongoing attempts. Preserve events with settings omitted or neutral. Reject invalid settings.

[ADR-036#DEC-001](../adrs/ADR-036.md#dec-001-clock)

## REQ-002 Cohort checks

Compare common and separate waits to the prior panel on matching seeds. Track progression from each prior birth, including people with no next birth and multiple births. Distinguish attempts from deliveries. Report Swedish comparisons, start sensitivity and late-period errors without fitting on later outcomes.

[ADR-036#DEC-002](../adrs/ADR-036.md#dec-002-evaluation)
