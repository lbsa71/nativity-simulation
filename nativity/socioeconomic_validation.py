"""Reproduce the first Swedish cross-section and household-policy checks."""

import argparse
import csv
import json
from dataclasses import asdict, dataclass
from decimal import Decimal
from itertools import product
from pathlib import Path
from statistics import mean

from nativity.household_economy import (
    Adult,
    ChildMonth,
    Education,
    Employment,
    LeaveMonth,
    PersonState,
    simulate_household_year,
)
from nativity.household_policy import (
    child_transfers,
    income_based_daily_benefit,
    parental_payment,
)

# @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
_REFERENCE = Path(__file__).resolve().parents[1] / "docs" / "scb-socioeconomic-2022-2024.csv"
_EXIT_SCENARIOS = {"exit_06": 0.06, "exit_12": 0.12}
_SEXES = ("1", "2")
_WAGE_AGES = ("25-34", "35-44")


@dataclass(frozen=True)
class BasCell:
    year: int
    sex: str
    education: Education
    employed: int
    population: int
    sex_population: int

    @property
    def employment_rate(self) -> float:
        return self.employed / self.population

    @property
    def education_share(self) -> float:
        return self.population / self.sex_population


@dataclass(frozen=True)
class WageCell:
    year: int
    sex: str
    age: str
    monthly_sek: int


@dataclass(frozen=True)
class BasComparison:
    training: tuple[BasCell, BasCell]
    holdout: BasCell
    inferred_entry: dict[str, float]
    reproduced_2023_rates: dict[str, float]
    predictions: dict[str, float]
    employment_errors_pp: dict[str, float]
    education_prediction: float
    education_error_pp: float


def _advance(rate: float, exit_rate: float, entry_rate: float) -> float:
    return rate * (1 - exit_rate) + (1 - rate) * entry_rate


def infer_entry_rate(previous: float, target: float, exit_rate: float) -> float:
    # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
    if not (0 <= previous < 1 and 0 <= target <= 1 and 0 <= exit_rate <= 1):
        raise ValueError("infeasible or unidentified employment margins")
    entry = (target - previous * (1 - exit_rate)) / (1 - previous)
    if not 0 <= entry <= 1:
        raise ValueError("infeasible employment scenario")
    return entry


def compare_bas_cell(start: BasCell, middle: BasCell, holdout: BasCell) -> BasComparison:
    # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
    previous, recent = start.employment_rate, middle.employment_rate
    inferred = {
        name: infer_entry_rate(previous, recent, exit_rate)
        for name, exit_rate in _EXIT_SCENARIOS.items()
    }
    reproduced = {
        name: _advance(previous, exit_rate, inferred[name])
        for name, exit_rate in _EXIT_SCENARIOS.items()
    }
    predictions = {"persistence": recent}
    predictions.update(
        {
            name: _advance(recent, exit_rate, inferred[name])
            for name, exit_rate in _EXIT_SCENARIOS.items()
        }
    )
    return BasComparison(
        (start, middle),
        holdout,
        inferred,
        reproduced,
        predictions,
        {
            name: 100 * (estimate - holdout.employment_rate)
            for name, estimate in predictions.items()
        },
        middle.education_share,
        100 * (middle.education_share - holdout.education_share),
    )


def compare_wage_cell(training: WageCell, holdout: WageCell) -> int:
    # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
    return training.monthly_sek - holdout.monthly_sek


def load_reference(
    path: Path,
) -> tuple[dict[tuple[int, str, Education], BasCell], dict[tuple[int, str, str], WageCell]]:
    # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
    bas_keys = list(product((2022, 2023, 2024), _SEXES, Education))
    wage_keys = list(product((2023, 2024), _SEXES, _WAGE_AGES))
    expected = {
        ("bas_december", year, sex, group, measure)
        for (year, sex, group), measure in product(bas_keys, ("employed", "population"))
    } | {("monthly_wage", year, sex, age, "monthly_wage") for year, sex, age in wage_keys}
    values: dict[tuple[str, int, str, str, str], int] = {}
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != ["series", "year", "sex", "group", "measure", "value"]:
            raise ValueError("unexpected socioeconomic reference columns")
        for row in reader:
            key = row["series"], int(row["year"]), row["sex"], row["group"], row["measure"]
            if key not in expected or key in values:
                raise ValueError(f"unexpected or duplicate reference key: {key}")
            values[key] = int(row["value"])
    if values.keys() != expected:
        raise ValueError("incomplete socioeconomic reference")
    bas = {}
    for year, sex, group in bas_keys:
        population = values["bas_december", year, sex, group, "population"]
        employed = values["bas_december", year, sex, group, "employed"]
        denominator = sum(
            values["bas_december", year, sex, code, "population"] for code in Education
        )
        if population <= 0 or not 0 <= employed <= population:
            raise ValueError(f"invalid Swedish employment counts: {year}, {sex}, {group}")
        bas[year, sex, group] = BasCell(year, sex, group, employed, population, denominator)
    wages = {
        (year, sex, age): WageCell(
            year, sex, age, values["monthly_wage", year, sex, age, "monthly_wage"]
        )
        for year, sex, age in wage_keys
    }
    if any(wage.monthly_sek <= 0 for wage in wages.values()):
        raise ValueError("wage references must be positive")
    return bas, wages


def _public_rules() -> dict[str, int]:
    # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
    actual = {
        "income_based_daily_cap": income_based_daily_benefit(573_000),
        "basic_daily": int(parental_payment(Decimal(0), Decimal(1), Decimal(0), None)),
        "low_daily": int(parental_payment(Decimal(0), Decimal(0), Decimal(1), None)),
        "two_child_allowance": child_transfers(2)[0],
        "two_child_supplement": child_transfers(2)[1],
        "four_child_supplement": child_transfers(4)[1],
        "fifth_child_supplement_increment": child_transfers(5)[1] - child_transfers(4)[1],
    }
    published = {
        "income_based_daily_cap": 1218,
        "basic_daily": 250,
        "low_daily": 180,
        "two_child_allowance": 2500,
        "two_child_supplement": 150,
        "four_child_supplement": 1740,
        "fifth_child_supplement_increment": 1250,
    }
    if actual != published:
        raise ValueError("Swedish 2024 daily benefits or child allowances failed the rule check")
    return actual


def _example(wages: dict[tuple[int, str, str], WageCell]) -> dict[str, object]:
    # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
    # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
    wage_a = wages[2023, "2", "25-34"].monthly_sek
    wage_b = wages[2023, "1", "35-44"].monthly_sek
    opening_a = PersonState(Education.TERTIARY, False, Employment.EMPLOYED, 100, wage_a)
    opening_b = PersonState(Education.UPPER_SECONDARY, False, Employment.EMPLOYED, 100, wage_b)
    leave = tuple(
        LeaveMonth(month, 50, income_days=Decimal(12), sgi_sek=12 * wage_a)
        for month in range(7, 13)
    )
    couple = Adult("a", opening_a, leave=leave), Adult("b", opening_b)
    older = tuple(ChildMonth("older", month, 35 + month, True) for month in range(1, 13))
    twins = tuple(
        ChildMonth(child, month, month - 7, month > 7, food_override_sek=500)
        for child, month in product(("first", "second"), range(7, 13))
    )
    result = simulate_household_year(2024, couple, older + twins)
    budget = result.totals
    return {
        "year": result.year,
        "scenario": "one older child, two July arrivals, eligibility from August",
        "food_override_per_infant_month_sek": 500,
        "months": [asdict(month) for month in result.months],
        "totals": asdict(budget)
        | {
            "forgone_wages": budget.forgone_wages,
            "remaining_gross_loss": budget.remaining_gross_loss,
            "direct_child_cost": budget.direct_child_cost,
            "gross_cash_after_child_cost": budget.gross_cash_after_child_cost,
        },
    }


def validate(reference: Path = _REFERENCE) -> dict[str, object]:
    # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
    bas, wages = load_reference(reference)
    comparisons = [
        compare_bas_cell(bas[2022, sex, group], bas[2023, sex, group], bas[2024, sex, group])
        for sex, group in product(_SEXES, Education)
    ]
    wage_pairs = [
        (wages[2023, sex, age], wages[2024, sex, age]) for sex, age in product(_SEXES, _WAGE_AGES)
    ]
    wage_errors = [compare_wage_cell(*pair) for pair in wage_pairs]
    return {
        "bas_population": "SCB TAB6666, total origin, Sweden, ages 20–64, December",
        "wage_population": "SCB TAB5844, all sectors and occupations, full-time normalized",
        "error_direction": "prediction minus observation",
        "assumed_employment_exit": _EXIT_SCENARIOS,
        "bas_cells": [asdict(comparison) for comparison in comparisons],
        "employment_mae_pp": {
            name: mean(abs(row.employment_errors_pp[name]) for row in comparisons)
            for name in comparisons[0].employment_errors_pp
        },
        "education_mae_pp": mean(abs(row.education_error_pp) for row in comparisons),
        "wage_cells": [
            {
                "training": asdict(training),
                "holdout": asdict(holdout),
                "prediction_sek": training.monthly_sek,
                "error_sek": error,
            }
            for (training, holdout), error in zip(wage_pairs, wage_errors, strict=True)
        ],
        "wage_mae_sek": mean(abs(error) for error in wage_errors),
        "public_rule_check_sek": _public_rules(),
        "illustrative_household": _example(wages),
    }


def main() -> None:
    # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, default=_REFERENCE)
    args = parser.parse_args()
    print(json.dumps(validate(args.reference), default=str, indent=2))


if __name__ == "__main__":
    main()
