# SPEC-075 Swedish sibling transitions under cost pressure

Status: active

## REQ-001 Household evidence

Build dated Swedish monthly inputs for mortgage interest, non-housing inflation and housing expenses. Separate observed household resources, coverage gaps and assumed margins. Avoid double counting interest or electricity. Reject missing periods, duplicated cells and invalid weights.

[ADR-049#DEC-001](../adrs/ADR-049.md#dec-001-evidence)

## REQ-002 Decision windows

Compare conditions before birth for each parity and tenure. Quantify separate and combined effects on remaining resources and subsequent sibling risk. Include sensitivity to initial margins, lag, debt and housing price reference. Keep an intentionally mistimed comparison separate.

[ADR-049#DEC-002](../adrs/ADR-049.md#dec-002-budget)

## REQ-003 Conditional controls

Fix first births by attained age and year to Swedish counts in conditional trials. Verify that only eligible women progress and first births never count as forecast hits there. Compare against free first births. Change only sibling rates from 2022 and keep earlier paths matched within each design.

[ADR-049#DEC-003](../adrs/ADR-049.md#dec-003-controls)

## REQ-005 External diagnostics

Check predicted housing shares by household type and tenure against later independent observations. Compare Swedish order-specific birth frequencies at fixed age weights around 2022. Keep these retrospective checks outside the pressure inputs.

[ADR-049#DEC-005](../adrs/ADR-049.md#dec-005-diagnostics)

## REQ-004 Goals and interactions

Report annual and cumulative sibling errors for second, third and higher orders, matched interaction contrasts and timing controls. Rerun the original statistical and practical goals without refitting. Report uncertainty, failures and alternative explanations.

[ADR-049#DEC-004](../adrs/ADR-049.md#dec-004-assessment)
