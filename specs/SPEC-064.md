# SPEC-064 Swedish histories before the opening date

Status: active

## REQ-001 Opening histories

Reconstruct previous live children and elapsed time since last birth jointly by maternal age for the Swedish 2012 and 2020 openings using only pre-opening observations. Mark imputed orders and intervals, check margins and available links, preserve the stock of residents and report uncovered histories. Include a duration sensitivity with the same parity margins. Preserve defaults.

[ADR-038#DEC-001](../adrs/ADR-038.md#dec-001-design)

Use HFD register counts from SWEparity.txt as opening constraints and Swedish HFD births by cohort for the interval reconstruction. Never commit private input data.

## REQ-002 Conditional second and third births

Keep SPEC-063 first births locked, test second and third births separately, and check errors and residuals against the stored original opening. Distinguish initial women at risk from later births. Repeat spacing, rate and start controls. Document uncertainty and limits.

[ADR-038#DEC-002](../adrs/ADR-038.md#dec-002-evaluation)

Report exposure-based diagnostics alongside counts, without fitting to the checks.

Compare exposure separately so a correct total cannot mask compensating errors.
