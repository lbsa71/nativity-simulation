# SPEC-041 Inspect a synthetic population offline

Status: active

## REQ-001 Replayable local archive

Export a synthetic flow to self-contained local HTML with starting states, dated changes, exits, family links and inspectable scenario. Export MUST preserve simulation outcomes and avoid displaying future states as current. Keep existing batch commands usable without a server.

[ADR-016#DEC-003](../adrs/ADR-016.md#dec-003-inspect-a-completed-run-locally)

## REQ-002 Browse from population to an individual

The Swedish viewer MUST support moving through time, filtering residents, selecting a person, following dated highlights and navigating to relatives. Distinguish missing history from zero, include economic state, and handle empty selections. Verify the generated page with a local browser.

[ADR-016#DEC-003](../adrs/ADR-016.md#dec-003-inspect-a-completed-run-locally)
