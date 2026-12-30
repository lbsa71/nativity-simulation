# SPEC-071 Statistical compatibility of Swedish population paths

Status: active

## REQ-001 Conditional paths

The historical test MUST carry each simulation's own fertility, sex split, mortality and age structure across 2016–2024. Only migration and dated scenario assumptions may enter during the comparison. Reconcile births by order and sex, deaths and stocks at national scale. Retain the previous practical scores separately.

[ADR-045#DEC-001](../adrs/ADR-045.md#dec-001-recursion)

## REQ-002 Alternative uncertainty

Compare demographic draws alone with an explicitly wider alternative calibrated exclusively through 2015. Test a simpler model as a control. Repeatable simulations MUST preserve the distinction between individual variation and shared forecast errors.

[ADR-045#DEC-002](../adrs/ADR-045.md#dec-002-controls)

## REQ-003 Statistical target

When all pilot turn patterns agree, one extra timing mismatch MUST count as one unit. Record the degenerate pilot. No artificial precision from division by a near-zero constant.

At 5% significance the primary decision MUST compare one Swedish path with at least 1,000 whole paths under the declared null. Include annual and persistent deviations, birth order, deaths and timing. Report 95% pointwise prediction intervals, secondary pyramid and population checks and synthetic false rejection counts. With zero equally or more extreme runs among 1,000, report 1/1001. Never interpret non-rejection as model probability or count years as replicates.

[ADR-045#DEC-003](../adrs/ADR-045.md#dec-003-ranks)

## REQ-004 Parity and evidence

Report a separate cohort comparison for zero through four or more children, preserving distinctions between birth order, exposure and persons. Publish reproducible aggregate results, seed scheme, assumptions, register discrepancies and prior use of the control period. No retuning or acceptance of unapproved empirical parameters.

[ADR-045#DEC-004](../adrs/ADR-045.md#dec-004-exposure)

## REQ-005 Accumulated accuracy

Independently of statistical compatibility, require a strict provisional goal over all years for annual and cumulative births and deaths, population and pyramid. Show worst deviations and when they occur, forecast and realized cumulative differences, signed and absolute accumulation, and the share of paths meeting the goals. Opposing annual errors MUST NOT erase earlier failures.

[ADR-045#DEC-005](../adrs/ADR-045.md#dec-005-accuracy)
