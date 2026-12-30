# SPEC-073 First births and joint conditions

Status: active

## REQ-001 Swedish inputs

Measure lagged partnership, employment and housing constraints with dated Swedish series by age. Distinguish living together from union entry, employment from stable establishment, and purchasing power from household cost. Reject missing years, duplicate cells and invalid denominators. Separate given context from prospective predictions.

[ADR-047#DEC-001](../adrs/ADR-047.md#dec-001-indicators)

## REQ-002 First transition

Only childless women may enter motherhood. Apply the four channels separately and jointly. Distinguish postponement from lost births and measure older-age recovery. Follow cohorts through the control window. No Swedish fertility observations from the scoring years may determine the simulation.

[ADR-047#DEC-002](../adrs/ADR-047.md#dec-002-transition)

## REQ-003 Counterfactuals

Keep the SPEC-072 conditional reference and rerun all sixteen combinations. Report joint versus summed effects, matched exclusions, pairwise interactions and sensitivities. Hold mortality, migration and sibling rules constant. Compare to a pre-2016 first-birth trend and distinguish changes in first births from subsequent siblings.

[ADR-047#DEC-003](../adrs/ADR-047.md#dec-003-comparisons)

## REQ-006 Financing sensitivity

After detecting the missed reversal, compare the primary forecast with two lagged mortgage payment measures. Show gains and losses over the whole period and at the end. Leave the original contrasts and scores unchanged. Do not select assumptions on final-year accuracy.

[ADR-047#DEC-006](../adrs/ADR-047.md#dec-006-financing)

## REQ-005 Observed rates

Contrast 0→1 rates per childless woman with both partnership measures, employment and housing at fixed ages. Clearly distinguish national margins from conditional outcomes among couples. Keep this audit separate from fitted mechanisms.

[ADR-047#DEC-005](../adrs/ADR-047.md#dec-005-observed)

## REQ-007 Sales

Test the 2022–23 Swedish housing slowdown as an additional constraint on first births the following year. Separate longer marketing, transaction volume and nominal loss exposure by purchase vintage. Include an older-vintage control, partial exposure and a comparison without mortgage costs. Report full scoring and distinguish observed transactions from the unknown fraction of listings sold and reasons for waiting.

[ADR-047#DEC-007](../adrs/ADR-047.md#dec-007-sales)

## REQ-004 Goals

Repeat the whole-path rank test and every strict prefix goal from SPEC-071. Require exact reference replication. Report first births by attained age, remaining childlessness, annual errors, unadjusted population and limitations. Keep past hypotheses and observational decisions open.

[ADR-047#DEC-004](../adrs/ADR-047.md#dec-004-scoring)
