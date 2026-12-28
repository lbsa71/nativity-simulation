"""Reproduce the old budget comparison, correct its scales and test housing profiles."""

import argparse
import json
from collections.abc import Iterable
from decimal import Decimal
from pathlib import Path
from statistics import mean, median
from typing import Final

from nativity.housing_costs import (
    CITY_REGIONS,
    HOLDOUT_YEAR,
    PROFILE_YEAR,
    HousingReference,
    build_profile,
    frozen_component,
    read_housing_reference,
    regional_factor,
)
from nativity.savings_validation import (
    _GROUPS,
    _HOLDOUT,
    _REFERENCE,
    CityOutcome,
    Reference,
    Scenario,
    _conditions,
    _household_output,
    _housing_holdout,
    _person_weighted_budget_cells,
    read_reference,
    run_city,
)

# @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
_HOUSING_REFERENCE: Final = (
    Path(__file__).resolve().parents[1] / "docs" / ("scb-housing-costs-2020-2024.csv")
)


def _medians(
    outcomes: Iterable[CityOutcome],
    *,
    corrected: bool,
) -> dict[str, tuple[float, float]]:
    # @spec SPEC-037#REQ-001 @adr ADR-014#DEC-001
    weighted = _person_weighted_budget_cells(outcomes, scb_scale=corrected)
    return {
        group: (median(i for i, _ in rows), median(r for _, r in rows))
        for group, rows in weighted.items()
        if rows
    }


def budget_audit(
    data: Reference,
    old: dict[str, CityOutcome],
    revised: dict[str, CityOutcome],
) -> dict[str, dict[str, float]]:
    # @spec SPEC-037#REQ-001 @adr ADR-014#DEC-001
    original = _medians(old.values(), corrected=False)
    correct_scale = _medians(old.values(), corrected=True)
    correct_cost = _medians(revised.values(), corrected=True)
    result = {}
    for group in _GROUPS:
        actual = float(data["budget", group, HOLDOUT_YEAR, "room"])
        income, revised_room = correct_cost[group]
        original_room, corrected_room = original[group][1], correct_scale[group][1]
        result[group] = {
            "observed_room": actual,
            "observed_room_margin": float(data["budget", group, HOLDOUT_YEAR, "room_error"]),
            "observed_income": float(data["budget", group, HOLDOUT_YEAR, "income"]),
            "observed_income_margin": float(data["budget", group, HOLDOUT_YEAR, "income_error"]),
            "simulated_income": income,
            "original_room": original_room,
            "correct_scale_fixed_cost_room": corrected_room,
            "correct_scale_and_cost_room": revised_room,
            "scale_effect": corrected_room - original_room,
            "cost_and_tenure_effect": revised_room - corrected_room,
            "original_residual": original_room - actual,
            "corrected_scale_residual": corrected_room - actual,
            "revised_residual": revised_room - actual,
        }
    return result


def cost_benchmarks(data: HousingReference, scale: Decimal) -> dict[str, object]:
    # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
    cells = []
    for key, observed in data.items():
        series, year, geography, tenure, size, measure = key
        if year != HOLDOUT_YEAR or series == "family" or measure.endswith("margin"):
            continue
        base: Decimal | None
        if series == "components":
            component, pooled = frozen_component(data, tenure, size, measure)
            base = component
            margin_key = f"{measure}_margin"
        else:
            base_value = data.get((series, PROFILE_YEAR, geography, tenure, size, "cost"))
            base, pooled = base_value, False
            margin_key = "margin"
        error = base * scale - observed if base is not None and observed is not None else None
        margin = data.get((series, year, geography, tenure, size, margin_key))
        cells.append(
            {
                "series": series,
                "region": geography,
                "tenure": tenure,
                "size": size,
                "measure": measure,
                "observed_sek": float(observed) if observed is not None else None,
                "observed_margin_sek": float(margin) if margin is not None else None,
                "prediction_sek": float(base * scale) if base is not None else None,
                "error_sek": float(error) if error is not None else None,
                "pooled_training_component": pooled,
            }
        )
    scores = {}
    for series in ("rent", "regional", "rooms", "components"):
        subset = [row for row in cells if row["series"] == series]
        errors = [abs(value) for row in subset if isinstance(value := row["error_sek"], float)]
        scores[series] = {
            "coverage": [len(errors), len(subset)],
            "mae_sek": mean(errors) if errors else None,
        }
    return {"cells": cells, "metrics": scores}


def modeled_joint_costs(data: HousingReference, scale: Decimal) -> list[dict[str, object]]:
    # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
    rows: list[dict[str, object]] = []
    for (series, year, geography, tenure, size, measure), cost in data.items():
        if (series, year, geography, measure) != (
            "rooms",
            PROFILE_YEAR,
            "00",
            "cost",
        ) or size == "TOTALT":
            continue
        for region in CITY_REGIONS.values():
            estimated = (
                cost * regional_factor(data, region, tenure) * scale if cost is not None else None
            )
            rows.append(
                {
                    "region": region,
                    "tenure": tenure,
                    "rooms": size,
                    "estimated_sek": float(estimated) if estimated is not None else None,
                    "observed_joint": False,
                }
            )
    return rows


def housing_expenses_by_family(
    source: HousingReference,
    old: dict[str, CityOutcome],
    new: dict[str, CityOutcome],
) -> list[dict[str, object]]:
    # @spec SPEC-037#REQ-001 @adr ADR-014#DEC-001
    rows: list[dict[str, object]] = []
    for tenure in ("123", "1", "2", "3"):
        for group in _GROUPS:
            old_values, new_values = [
                [
                    expense
                    for city in scenarios.values()
                    for n, occupied, expense in city.household_costs_2024
                    if _GROUPS[min(n, 3)] == group and (tenure == "123" or occupied == tenure)
                ]
                for scenarios in (old, new)
            ]
            actual = source.get(("family", HOLDOUT_YEAR, "00", tenure, group, "cost"))
            margin = source.get(("family", HOLDOUT_YEAR, "00", tenure, group, "margin"))
            households = source.get(("family", HOLDOUT_YEAR, "00", tenure, group, "households"))
            rows.append(
                {
                    "tenure": tenure,
                    "group": group,
                    "observed_sek": float(actual) if actual is not None else None,
                    "observed_margin_sek": float(margin) if margin is not None else None,
                    "observed_households": int(households) if households is not None else None,
                    "old_simulated_sek": median(old_values) if old_values else None,
                    "new_simulated_sek": median(new_values) if new_values else None,
                    "simulated_households": len(new_values),
                }
            )
    return rows


def audit(data: Reference, expenses: HousingReference) -> dict[str, object]:
    # @spec SPEC-037#REQ-001 @adr ADR-014#DEC-001
    # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
    origin = _conditions(data, PROFILE_YEAR).price_scale
    profile = build_profile(expenses, origin)
    comparison_scale = _conditions(data, HOLDOUT_YEAR).price_scale / origin
    quotes = {
        city: {y: int(data["sales", city, y, "mean_sek"]) for y in _HOLDOUT}
        for city in CITY_REGIONS
    }
    fixed = {city: run_city(data, city, Scenario(), observed=quotes[city]) for city in CITY_REGIONS}
    stratified = {
        city: run_city(data, city, Scenario(), housing_profile=profile, observed=quotes[city])
        for city in CITY_REGIONS
    }
    old_market = {city: run_city(data, city, Scenario()) for city in CITY_REGIONS}
    new_market = {
        city: run_city(data, city, Scenario(), housing_profile=profile) for city in CITY_REGIONS
    }
    common = [
        (city, y)
        for city in CITY_REGIONS
        for y in _HOLDOUT
        if old_market[city].price[y] is not None and new_market[city].price[y] is not None
    ]
    paired = {}
    for name, markets in (("original", old_market), ("stratified", new_market)):
        errors = [
            abs(price - quotes[city][y]) / quotes[city][y] * 100
            for city, y in common
            if (price := markets[city].price[y]) is not None
        ]
        paired[name] = mean(errors) if errors else None
    origins = {
        city: regional_factor(expenses, region, "3") for city, region in CITY_REGIONS.items()
    }
    return {
        "housing_profile_year": PROFILE_YEAR,
        "housing_holdout_year": HOLDOUT_YEAR,
        "room_audit_tsek_per_unit": budget_audit(data, fixed, stratified),
        "housing_expenses_2024_sek_per_household": housing_expenses_by_family(
            expenses, fixed, stratified
        ),
        "cost_profile_holdout_2024": cost_benchmarks(expenses, comparison_scale),
        "modeled_joint_costs_2024": modeled_joint_costs(expenses, comparison_scale),
        "price_holdout_original": _housing_holdout(data, old_market),
        "price_holdout_stratified": _housing_holdout(data, new_market),
        "price_paired_cells": len(common),
        "price_paired_mape": paired,
        "training_regional_freehold_multipliers": {
            city: str(value) for city, value in origins.items()
        },
        "stratified_endogenous_paths": {
            city: _household_output(run) for city, run in new_market.items()
        },
        "stratified_observed_price_paths": {
            city: _household_output(run) for city, run in stratified.items()
        },
    }


def main() -> None:
    # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, default=_REFERENCE)
    parser.add_argument("--housing-reference", type=Path, default=_HOUSING_REFERENCE)
    args = parser.parse_args()
    with (
        args.reference.open(encoding="utf-8", newline="") as inputs,
        args.housing_reference.open(encoding="utf-8", newline="") as housing,
    ):
        print(json.dumps(audit(read_reference(inputs), read_housing_reference(housing)), indent=2))


if __name__ == "__main__":
    main()
