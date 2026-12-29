# SPEC-050 Historical household calibration

Status: active

## REQ-001 Inputs

Label historical events in the SE2012 viewer as context, without adding a second shock. Include the 2016 immigration peak and 2020 pandemic. Check all source margins and archived exits.

Newborns must be available to the archive before departure.

Build SE2012 using only pre-2012 age, household and fertility information. Allow conditional migration using annual gross controls and age and sex profiles. Preserve legacy scenarios.

[ADR-024#DEC-001](../adrs/ADR-024.md#dec-001-design)

## REQ-002 Comparison

Keep a separate post hoc migration diagnostic with identical timing and allocation but repeated 2012–15 gross profiles. Preserve the two original arms.

Select a single attempt rate on 2012–15 and compare frozen free and conditional trajectories on 2016–19 and 2020–23. Record input errors separately from predictions and compare births with persistence.

[ADR-024#DEC-002](../adrs/ADR-024.md#dec-002-evaluation)
