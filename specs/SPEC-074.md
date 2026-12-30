# SPEC-074 Swedish discrepancy audit

Status: active

## REQ-001 Coverage

Inventory exposed individual settings, optional families, signals, edges, recorded flows and Swedish panel inputs. Distinguish observed inputs, fitted rates, scenario choices, direct comparisons, proxy comparisons and gaps. Name evidence and limits. Never count replayed inputs as predictions.

[ADR-048#DEC-001](../adrs/ADR-048.md#dec-001-coverage)

## REQ-002 National outcomes

Compare each SPEC-073 scenario with the same Swedish outcomes. Show signed, absolute and worst errors, pointwise interval coverage and units. Preserve the SPEC-071 goals. Reject missing years, duplicates and mismatched observations.

[ADR-048#DEC-002](../adrs/ADR-048.md#dec-002-outcomes)

## REQ-003 Localization

Repeat the main run and reconcile to published annual means. Locate deviations by attained age, parity, sex and year. Separate exposure from frequency effects with sensitivity to proxy definitions. Include the population pyramid, deaths and birth sex split. No scoring measurements may change the simulation.

[ADR-048#DEC-003](../adrs/ADR-048.md#dec-003-localization)

## REQ-006 Inspection

Provide a local Swedish view of all annual scenarios, comparisons and inventory, including filters, units, missing values and evidence limits. Use aggregate tables only.

[ADR-048#DEC-006](../adrs/ADR-048.md#dec-006-inspection)

## REQ-005 Individual simulation

An optional control MUST show the effective fallback when its parent is enabled and the child key is absent.

Compare archived individual runs with SCB and HFD in the control years. Separate free and forced migration, scoring only predicted flows. Include births by first versus later order, deaths and population. List optional controls without implying they were enabled.

[ADR-048#DEC-005](../adrs/ADR-048.md#dec-005-individual)

## REQ-004 Household benchmarks

Recheck education, employment, earnings, disposable resources, housing costs, prices and credit in their original studies. Keep different populations, scales, observed price paths and tariff checks distinct. Report missing comparisons and repeatable commands.

[ADR-048#DEC-004](../adrs/ADR-048.md#dec-004-households)
