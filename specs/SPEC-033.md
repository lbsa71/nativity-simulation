# SPEC-033 Archive extension to 1966

Status: done

## REQ-001 Verify the archive transcription

The 1965 opening stock and the 1966–1967 closing stocks and gross flows MUST match the independently closed balances by year and sex. Verify each gross flow and both directions of register transfer individually. Verify the sum of each sex pair against the national control. Missing values and disagreements MUST stop the archive check. The frozen inputs are `scb-age-sex-1965-1967.csv`, `scb-register-age-groups-1966-1967.csv` and the existing sex and national adjustment controls.

Exercise a distinct disagreement for each stock, gross flow and transfer direction in both replay years, including a change to the actual 1965 opening stock. Test missing values in both sets of controls, the archive stock and the archive flows.

The age CSV keys `year`, `sex` and `age` identify the stock `population` and flow columns `births`, `deaths`, `immigration` and `emigration`. The register CSV keys `year`, `sex`, `direction`, `age_start` and `age_end` identify each published row's `count`. Require every published register row, including zeros, and reject absent keys, duplicates and unprinted bounds.

Use the common age and sex reader to enforce complete stock and flow cells for the archived years. In `scb-age-sex-1965-1967.csv`, require the four gross-flow fields to be blank on the 1965 opening rows and present on every 1966 and 1967 row.

Exercise missing stock values at the 1965 opening and both later closes. Validate the register reader against the full published range, including the 1967 direction-specific bounds.

[ADR-010#DEC-001](../adrs/ADR-010.md#dec-001-check-each-archived-series)

## REQ-002 Preserve the resolution of register transfers

Keep the bounds of each published transfer direction, including 1967's printed 5–8 inflow and 5–9 outflow. Report register adjustments only in whole-group balances and in the two-year continuous balance by sex. The gross single-age report MUST be unaffected by register transfers. Report one-year balances at the finest common age resolution that leaves each transfer group whole. An uncovered age span can be reported with zero transfers only once the published transfers reconcile with the closed control. Check group placement and aggregate closure independently.

Preserve both `direction` values independently with their original `age_start`, `age_end` and `count` fields in the register CSV.

Reject an inclusive transfer range whose upper bound falls inside an open stock group. Check that moving an entire transfer group changes the corresponding age diagnostics while preserving the sex total. Check separately that a failure of continuous sex closure is reported even with valid published bounds.

[ADR-010#DEC-002](../adrs/ADR-010.md#dec-002-apply-transfers-only-at-their-observed-resolution)

## REQ-003 Run the extended gross-flow replay

Reuse the existing replay with the verified archive and later frozen series, and report a continuous run from 1966 through 1999 without the separate register transfers in the archived years. Preserve the existing 1968 entry point and include its result and the 1967 start as comparisons in the extended report. Older age groups follow SPEC-031. Report assumptions, actual stop or completion, and residuals.

Exercise the report on an in-memory archive and later series. Verify all three starts and final residuals with the transfers excluded from the age run, equality with the default 1968 entry point, and the reported stop and exit status when a later negative cell prevents propagation.

Use the `population` column for the observed opening and closing stocks, and the four gross-flow columns for the age trajectories.

[ADR-010#DEC-003](../adrs/ADR-010.md#dec-003-join-the-series-at-the-observed-1967-stock)

Review: PLAN-033 (REQ-001, REQ-002, REQ-003) Blind PASS ba7ad10d757768e0e7e544a42867caf5b0321be5c4c32606edb38af58fbea5bf SPEC-033#REQ-001–003 and ADR-010#DEC-001–003 are reciprocally linked, fully implemented with local citations, covered by deterministic in-memory tests, documented with mapped frozen inputs, and the controller reports all required gates passing.
