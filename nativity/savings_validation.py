"""Matched saving histories and held-out Swedish transaction comparisons."""

import argparse
import csv
import json
from collections.abc import Iterable
from dataclasses import asdict, dataclass, replace
from decimal import Decimal
from itertools import product
from pathlib import Path
from statistics import mean, median
from typing import Final

from nativity.household_economy import (
    Adult,
    ChildMonth,
    Education,
    Employment,
    LeaveMonth,
    PersonState,
    simulate_household_year,
)
from nativity.household_policy import reference_child_costs
from nativity.housing_costs import (
    HousingProfile,
    freehold_area,
    income_weight,
    rental_rooms,
    room_after_housing_weight,
)
from nativity.housing_price_benchmark import compare_region
from nativity.savings_market import (
    Balance,
    Budget,
    BudgetYear,
    CreditRules,
    advance_budget,
    clear_market,
    eligible_offer,
    minimum_deposit,
    settle,
    whole_sek,
)

# @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
_REFERENCE: Final = (
    Path(__file__).resolve().parents[1] / "docs" / "scb-savings-market-reference.csv"
)
_CITIES = {"0180": ("Stockholm", 14_000), "1480": ("Göteborg", 12_500), "1280": ("Malmö", 11_500)}
_GROUPS = ("SBUB64", "SBMB1", "SBMB2", "SBMB3+")
_TRAINING = range(2015, 2020)
_HOLDOUT = range(2020, 2026)
_YEARS = range(2019, 2026)
_END = 2034
_START = 2020
_BIRTHS = ((2020, 7), (2022, 7), (2022, 7), (2024, 7), (2024, 7), (2026, 7), (2028, 7))
_SLOT_RATES = {"preschool": (3, 2, 1), "school": (2, 1, 1)}
_PUBLISHED_LIMITS = {
    ("Uppsala", 2024): {"preschool": [1688, 1125, 563, 0], "school": [1125, 563, 563, 0]},
    ("Arboga", 2024): {"preschool": [1688, 1125, 563, 0], "school": [1125, 563, 563, 0]},
}
_WEEKDAY_FOOD = ((12, 750), (24, 910), (72, 1260), (120, 1850), (168, 2320), (216, 2800))
# @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
# @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
_TAX_RATE = Decimal("0.30")
_OTHER_PER_MONTH = 14_000
_OWNER_COST_PER_MONTH = 4_500
_MATCHED_OPENING_CASH = 150_000
_RESERVE_SHARE = Decimal("0.80")
_INFANT_FOOD = 500
_PRESCHOOL_FEE_FACTOR = Decimal("0.75")
_ANNUAL_ENTRANTS = 12
# @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
_EVIDENCE_LIMITS = {
    "published_budget_groups": ("0", "1", "2", "3+"),
    "saving_paths_by_exact_parity_observed": False,
    "mortgage_access_by_exact_parity_observed": False,
    "mortgage_observation_population": "Swedish borrowers with new mortgages for home purchases",
}

type Key = tuple[str, str, int, str]
type Reference = dict[Key, Decimal]


@dataclass(frozen=True)
class Conditions:
    year: int
    wage_a: int
    wage_b: int
    price_scale: Decimal
    new_rate: Decimal
    stock_rate: Decimal

    def nominal(self, amount_2024: Decimal | int) -> int:
        # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
        return whole_sek(amount_2024 * self.price_scale)


@dataclass(frozen=True)
class Family:
    name: str
    births: tuple[tuple[int, int], ...]
    wage_factor: Decimal = Decimal("1")

    def children_at(self, year: int, month: int) -> int:
        # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
        return len(self.child_ages_at(year, month))

    def child_ages_at(self, year: int, month: int) -> tuple[int, ...]:
        # @spec SPEC-037#REQ-001 @adr ADR-014#DEC-001
        return tuple(age for y, m in self.births if 0 <= (age := (year - y) * 12 + month - m) < 216)


def matched_families(top_group_births: int = 7) -> tuple[Family, ...]:
    # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
    if not 6 <= top_group_births <= len(_BIRTHS):
        raise ValueError("the top-group sample requires six or seven dated births")
    return tuple(
        Family(str(count) if count < 6 else "6+", _BIRTHS[:count])
        for count in (*range(6), top_group_births)
    )


def _slot_fee(gross_month: Decimal, service: str, rank: int) -> int:
    if rank >= 3:
        return 0
    return whole_sek(min(gross_month, Decimal(56_250)) * _SLOT_RATES[service][rank] / 100)


def childcare_fee(gross_month: Decimal | int, placements: tuple[str, ...]) -> int:
    # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
    if gross_month < 0:
        raise ValueError("fee income must be nonnegative")
    return sum(
        _slot_fee(Decimal(gross_month), service, rank) for rank, service in enumerate(placements)
    )


def verify_tariffs() -> list[dict[str, object]]:
    # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
    result = {}
    for service in _SLOT_RATES:
        result[service] = [
            childcare_fee(80_000, (service,) * (rank + 1))
            - childcare_fee(80_000, (service,) * rank)
            for rank in range(4)
        ]
    verified = []
    for (municipality, year), published in _PUBLISHED_LIMITS.items():
        if result != published:
            raise ValueError(f"{municipality} {year} municipal maximum fee validation failed")
        verified.append({"municipality": municipality, "year": year, "maximum_sek": published})
    return verified


def _child_months(family: Family, year: int) -> tuple[ChildMonth, ...]:
    # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
    # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
    rows = []
    for month in range(1, 13):
        residents = sorted(
            (age, i)
            for i, (birth_year, birth_month) in enumerate(family.births)
            if 0 <= (age := (year - birth_year) * 12 + month - birth_month) < 216
        )
        for age, child_id in residents:
            food, _ = reference_child_costs(age)
            if food is None:
                meals = _INFANT_FOOD
            elif 12 <= age < 216:
                meals = next(cost for upper, cost in _WEEKDAY_FOOD if age < upper)
            else:
                meals = food
            rows.append(
                ChildMonth(
                    f"child-{child_id}",
                    month,
                    age,
                    0 < age < 192,
                    food_override_sek=meals,
                )
            )
    return tuple(rows)


def annual_budget(family: Family, year: int, conditions: Conditions) -> Budget:
    # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
    # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
    wage_a = whole_sek(conditions.wage_a * family.wage_factor / conditions.price_scale)
    wage_b = whole_sek(conditions.wage_b * family.wage_factor / conditions.price_scale)
    income_months = {
        birth_year * 12 + birth_month + offset
        for birth_year, birth_month in family.births
        for offset in range(6)
    }
    leaves = {
        month: LeaveMonth(month, 50, income_days=Decimal(12), sgi_sek=12 * wage_a)
        for month in range(1, 13)
        if year * 12 + month in income_months
    }
    children = _child_months(family, year)
    adults = (
        Adult(
            "a",
            PersonState(Education.TERTIARY, False, Employment.EMPLOYED, 100, wage_a),
            leave=tuple(leaves.values()),
        ),
        Adult("b", PersonState(Education.UPPER_SECONDARY, False, Employment.EMPLOYED, 100, wage_b)),
    )
    account = simulate_household_year(2024, adults, children)
    childcare = 0
    for month in account.months:
        age_months = sorted(child.age_months for child in children if child.month == month.month)
        placements = [
            ("preschool" if age < 72 else "school", age) for age in age_months if 12 <= age < 120
        ]
        gross = month.paid_wages + month.parental_compensation
        childcare += sum(
            whole_sek(
                _slot_fee(gross, service, rank)
                * (_PRESCHOOL_FEE_FACTOR if 36 <= age < 72 else Decimal(1))
            )
            for rank, (service, age) in enumerate(placements)
        )
    budget = account.totals
    if budget.direct_child_cost is None:
        raise ValueError("scenario must cover the infant food assumption")
    tax = _TAX_RATE * (budget.paid_wages + budget.parental_compensation)
    return Budget(
        conditions.nominal(budget.scheduled_pay),
        conditions.nominal(budget.paid_wages),
        conditions.nominal(budget.parental_compensation),
        conditions.nominal(tax),
        conditions.nominal(budget.child_allowance),
        conditions.nominal(budget.sibling_supplement),
        conditions.nominal(budget.direct_child_cost),
        conditions.nominal(childcare),
        conditions.nominal(12 * _OTHER_PER_MONTH),
    )


def read_reference(stream: Iterable[str]) -> Reference:
    # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
    reader = csv.DictReader(stream)
    if reader.fieldnames != ["series", "group", "year", "measure", "value"]:
        raise ValueError("unexpected savings reference columns")
    expected = (
        set(product(("sales",), _CITIES, range(2015, 2026), ("count", "mean_sek")))
        | set(product(("wage",), ("1", "2"), _YEARS, ("monthly_sek",)))
        | set(product(("cpi",), ("SE",), _YEARS, ("index",)))
        | set(product(("rate",), ("SE",), _YEARS, ("new_pct", "stock_pct")))
        | set(product(("mortgage",), ("SE",), (2024,), ("median_sek", "mean_ltv_pct")))
        | set(
            product(
                ("budget",),
                _GROUPS,
                (2024,),
                ("income", "income_error", "room", "room_error", "persons", "persons_error"),
            )
        )
    )
    data: Reference = {}
    for row in reader:
        key = row["series"], row["group"], int(row["year"]), row["measure"]
        if key not in expected or key in data:
            raise ValueError(f"unexpected or duplicate savings reference key: {key}")
        value = Decimal(row["value"])
        if not value.is_finite() or value <= 0:
            raise ValueError(f"savings reference value must be positive: {key}")
        data[key] = value
    if data.keys() != expected:
        raise ValueError("missing savings reference cells")
    return data


def _conditions(data: Reference, year: int) -> Conditions:
    # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
    source_year = min(year, _YEARS[-1])
    return Conditions(
        year,
        int(data["wage", "2", source_year, "monthly_sek"]),
        int(data["wage", "1", source_year, "monthly_sek"]),
        data["cpi", "SE", source_year, "index"] / data["cpi", "SE", 2024, "index"],
        data["rate", "SE", source_year, "new_pct"] / 100,
        data["rate", "SE", source_year, "stock_pct"] / 100,
    )


@dataclass(frozen=True)
class Scenario:
    listings: int = 4
    background_children: bool = True
    credit: CreditRules = CreditRules()
    top_group_births: int = 7


@dataclass(frozen=True)
class HouseholdOutcome:
    year: int
    parity: int
    children_at_home: int
    account: BudgetYear
    closing: Balance
    deposit_paid: int
    deposit_required: int
    cash_for_deposit: int
    credit_ceiling: int
    bid_ceiling: int
    price_constraint: str
    quote: int
    equity: int
    net_worth: int
    price_scale: Decimal
    housing_size_in_budget: str | None


@dataclass(frozen=True)
class CityOutcome:
    price: dict[int, int | None]
    transactions: dict[int, int]
    buyers_at_ask: dict[int, int]
    allocation: dict[int, tuple[str, ...]]
    paths: dict[str, list[HouseholdOutcome]]
    budget_cells: list[tuple[int, float, float]]
    scb_budget_cells: list[tuple[int, float, float]]
    household_costs_2024: list[tuple[int, str, int]]
    loan_sizes_2024: list[int]
    loan_to_values_2024: list[float]


def _entrants(year: int, with_children: bool) -> tuple[Family, ...]:
    # @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
    return tuple(
        Family(
            f"entrant-{year}-{i:02}",
            tuple((year - offset, 7) for offset in range(1, (i % 4) + 1)) if with_children else (),
            Decimal("0.80") + Decimal(i) * Decimal("0.055"),
        )
        for i in range(_ANNUAL_ENTRANTS)
    )


def _constraint(
    balance: Balance,
    quote: int,
    bid: int,
    cash: int,
    deposit_share: Decimal,
) -> str:
    # @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
    if balance.owner:
        return "owner"
    if balance.shortfall:
        return "unfunded"
    if cash < minimum_deposit(quote, deposit_share):
        return "deposit"
    return "credit" if bid < quote else "affordable"


def _budget_cell(
    children: int,
    account: BudgetYear,
    *,
    child_ages_for_room: tuple[int, ...] | None = None,
) -> tuple[int, float, float]:
    # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
    # @spec SPEC-037#REQ-001 @adr ADR-014#DEC-001
    weight = float(income_weight(children))
    room_weight = (
        float(room_after_housing_weight(child_ages_for_room))
        if child_ages_for_room is not None
        else weight
    )
    budget = account.budget.disposable
    housing_cash = account.housing_running_cost + account.interest + account.amortization
    return children, budget / weight / 1000, (budget - housing_cash) / room_weight / 1000


def run_city(
    data: Reference,
    city: str,
    scenario: Scenario,
    *,
    observed: dict[int, int] | None = None,
    housing_profile: HousingProfile | None = None,
    end: int = _END,
) -> CityOutcome:
    # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
    # @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
    # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
    rule = scenario.credit
    rent_2024 = _CITIES[city][1]
    anchor = int(data["sales", city, 2019, "mean_sek"])
    origin_scale = _conditions(data, 2019).price_scale
    first = _conditions(data, _START)
    matched = matched_families(scenario.top_group_births)
    families = {family.name: family for family in matched}
    balances = {
        family.name: Balance(cash=first.nominal(_MATCHED_OPENING_CASH)) for family in matched
    }
    paths: dict[str, list[HouseholdOutcome]] = {family.name: [] for family in matched}
    price: dict[int, int | None] = {}
    transactions, buyers_at_ask = {}, {}
    allocation = {}
    budget_cells: list[tuple[int, float, float]] = []
    scb_budget_cells: list[tuple[int, float, float]] = []
    household_costs_2024: list[tuple[int, str, int]] = []
    owner_sizes: dict[str, str] = {}
    loan_sizes_2024: list[int] = []
    loan_to_values_2024: list[float] = []
    quote = anchor
    for year in range(_START, end + 1):
        terms = _conditions(data, year)
        ratio = terms.price_scale / origin_scale
        rent, running = terms.nominal(12 * rent_2024), terms.nominal(12 * _OWNER_COST_PER_MONTH)
        reserve = whole_sek(anchor * ratio * _RESERVE_SHARE)
        for entrant_i, family in enumerate(_entrants(year, scenario.background_children)):
            families[family.name] = family
            start_cash_share = Decimal("0.05") + Decimal(entrant_i % 6) * Decimal("0.025")
            balances[family.name] = Balance(cash=whole_sek(anchor * ratio * start_cash_share))
        # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
        opening_children = {name: family.children_at(year, 1) for name, family in families.items()}
        house_sizes = {
            name: owner_sizes.get(name, freehold_area(family.children_at(year, 12)))
            for name, family in families.items()
        }
        rents = dict.fromkeys(families, rent)
        operating = dict.fromkeys(families, running)
        if housing_profile is not None:
            rents = {
                name: housing_profile.rent(city, count, terms.price_scale)
                for name, count in opening_children.items()
            }
            operating = {
                name: housing_profile.running_cost(city, size, terms.price_scale)
                for name, size in house_sizes.items()
            }
        accounts = {
            name: advance_budget(
                balances[name],
                annual_budget(family, year, terms),
                rents[name],
                operating[name],
                terms.stock_rate,
                rule.principal_rate,
            )
            for name, family in families.items()
        }
        offers = {
            name: eligible_offer(
                book.closing,
                book.budget,
                operating[name],
                terms.new_rate,
                replace(rule, liquid_reserve=terms.nominal(rule.liquid_reserve)),
            )
            for name, book in accounts.items()
        }
        ask = reserve if observed is None else observed[min(year, _HOLDOUT[-1])]
        sale = clear_market(
            offers, scenario.listings, ask, rule.deposit_share, fixed_price=observed is not None
        )
        price[year] = sale.price
        transactions[year], buyers_at_ask[year] = len(sale.winners), sale.bidders_at_ask
        allocation[year] = sale.winners
        quote = ask if observed is not None else (sale.price or quote)
        balances = {name: book.closing for name, book in accounts.items()}
        deposits: dict[str, int] = {}
        if sale.price is not None:
            for winner in sale.winners:
                purchase = settle(balances[winner], offers[winner], sale.price, rule.deposit_share)
                balances[winner], deposits[winner] = purchase.balance, purchase.deposit
                owner_sizes[winner] = house_sizes[winner]
                if year == 2024 and purchase.balance.mortgage:
                    loan_sizes_2024.append(purchase.balance.mortgage)
                    loan_to_values_2024.append(100 * purchase.balance.mortgage / sale.price)
        for family in matched:
            name = family.name
            book, balance, offer = accounts[name], balances[name], offers[name]
            residents = family.children_at(year, 12)
            parity = sum(birth_year <= year for birth_year, _ in family.births)
            bid = offer.ceiling(rule.deposit_share)
            paths[name].append(
                HouseholdOutcome(
                    year,
                    parity,
                    residents,
                    book,
                    balance,
                    deposits.get(name, 0),
                    minimum_deposit(quote, rule.deposit_share),
                    offer.cash,
                    offer.credit,
                    bid,
                    _constraint(book.closing, quote, bid, offer.cash, rule.deposit_share),
                    quote,
                    balance.housing_equity(quote),
                    balance.net_worth(quote),
                    terms.price_scale,
                    (
                        house_sizes[name]
                        if book.opening.owner
                        else rental_rooms(opening_children[name])
                    )
                    if housing_profile is not None
                    else None,
                )
            )
        if year == 2024:
            # @spec SPEC-037#REQ-001 @adr ADR-014#DEC-001
            for name, family in families.items():
                ages = family.child_ages_at(year, 12)
                book = accounts[name]
                budget_cells.append(_budget_cell(len(ages), book))
                scb_budget_cells.append(_budget_cell(len(ages), book, child_ages_for_room=ages))
                cost = book.housing_running_cost + book.interest + book.amortization
                household_costs_2024.append((len(ages), "3" if book.opening.owner else "1", cost))
    return CityOutcome(
        price,
        transactions,
        buyers_at_ask,
        allocation,
        paths,
        budget_cells,
        scb_budget_cells,
        household_costs_2024,
        loan_sizes_2024,
        loan_to_values_2024,
    )


def _summary(path: list[HouseholdOutcome], childless: list[HouseholdOutcome]) -> dict[str, object]:
    # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
    purchase = next((row for row in path if row.deposit_paid), None)
    affordable = next((row.year for row in path if row.price_constraint == "affordable"), None)
    deposit_ready = next(
        (row.year for row in path if row.cash_for_deposit >= row.deposit_required), None
    )
    after_flow = sum(row.account.cash_flow for row in path)
    real_flow = sum((Decimal(row.account.cash_flow) / row.price_scale for row in path), Decimal(0))
    real_childless_flow = sum(
        (Decimal(row.account.cash_flow) / row.price_scale for row in childless), Decimal(0)
    )
    net_leave_loss = sum(
        row.account.budget.forgone_wages - row.account.budget.parental_compensation for row in path
    )
    last = path[-1]
    return {
        "first_purchase_year": purchase.year if purchase else None,
        "first_affordable_year": affordable,
        "first_deposit_ready_year": deposit_ready,
        "first_deposit_paid_sek": purchase.deposit_paid if purchase else None,
        "last_children_at_home": last.children_at_home,
        "last_parity": last.parity,
        "closing_cash": last.closing.cash,
        "closing_shortfall": last.closing.shortfall,
        "closing_mortgage": last.closing.mortgage,
        "closing_equity": last.equity,
        "closing_net_worth": last.net_worth,
        "cumulative_cash_flow_before_home_purchase": after_flow,
        "cumulative_cash_flow_2024_sek": whole_sek(real_flow),
        "cash_flow_difference_vs_childless_2024_sek": whole_sek(real_flow - real_childless_flow),
        "cash_flow_difference_vs_childless": after_flow
        - sum(row.account.cash_flow for row in childless),
        "net_worth_difference_vs_childless": last.net_worth - childless[-1].net_worth,
        "cumulative_gross_leave_loss_after_compensation": net_leave_loss,
        "cumulative_childcare": sum(row.account.budget.childcare for row in path),
    }


def _household_output(outcome: CityOutcome) -> dict[str, object]:
    # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
    def row(entry: HouseholdOutcome) -> dict[str, object]:
        data = asdict(entry)
        data["price_scale"] = str(entry.price_scale)
        data["rent_sek"] = 0 if entry.account.opening.owner else entry.account.housing_running_cost
        data["owner_running_cost_sek"] = (
            entry.account.housing_running_cost if entry.account.opening.owner else 0
        )
        data["disposable_income"] = entry.account.budget.disposable
        data["remaining_gross_leave_loss"] = (
            entry.account.budget.forgone_wages - entry.account.budget.parental_compensation
        )
        data["cash_flow_before_purchase"] = entry.account.cash_flow
        return data

    return {
        name: {
            "summary": _summary(path, outcome.paths["0"]),
            "yearly": [row(entry) for entry in path],
        }
        for name, path in outcome.paths.items()
    }


def _housing_holdout(data: Reference, central: dict[str, CityOutcome]) -> dict[str, object]:
    # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
    rows = []
    absolute_errors: list[tuple[float, float, float]] = []
    for city, city_outcome in central.items():
        history = {y: int(data["sales", city, y, "mean_sek"]) for y in _TRAINING}
        holdout = {y: int(data["sales", city, y, "mean_sek"]) for y in _HOLDOUT}
        for reference in compare_region(history, holdout):
            year, observed = reference.year, reference.observed
            modeled = city_outcome.price[year]
            price_error = modeled - observed if modeled is not None else None
            relative_error = 100 * price_error / observed if price_error is not None else None
            if relative_error is not None:
                absolute_errors.append(
                    (
                        abs(relative_error),
                        abs(reference.level_error_pct),
                        abs(reference.growth_error_pct),
                    )
                )
            rows.append(
                asdict(reference)
                | {
                    "municipality": _CITIES[city][0],
                    "model_price": modeled,
                    "model_error": price_error,
                    "model_error_pct": relative_error,
                    "actual_sales": int(data["sales", city, year, "count"]),
                    "simulated_sales": city_outcome.transactions[year],
                }
            )
    # Use common observed cells for model and both price-only references.
    metrics = {
        name: mean(row[index] for row in absolute_errors) if absolute_errors else None
        for index, name in enumerate(("model", "level", "growth"))
    }
    return {
        "rows": rows,
        "coverage": [len(absolute_errors), len(rows)],
        "mape_common_cells": metrics,
    }


def _person_weighted_budget_cells(
    cities: Iterable[CityOutcome],
    *,
    scb_scale: bool,
) -> dict[str, list[tuple[float, float]]]:
    # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
    # @spec SPEC-037#REQ-001 @adr ADR-014#DEC-001
    cells: dict[str, list[tuple[float, float]]] = {group: [] for group in _GROUPS}
    for city_outcome in cities:
        rows = city_outcome.scb_budget_cells if scb_scale else city_outcome.budget_cells
        for count, income, room in rows:
            cells[_GROUPS[min(count, 3)]].extend([(income, room)] * (count + 2))
    return cells


def _budget_comparison(
    data: Reference,
    cities: dict[str, CityOutcome],
    *,
    scb_scale: bool = True,
) -> dict[str, object]:
    # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
    # @spec SPEC-037#REQ-001 @adr ADR-014#DEC-001
    cells = _person_weighted_budget_cells(cities.values(), scb_scale=scb_scale)
    comparison: dict[str, object] = {}
    for group, values in cells.items():
        result: dict[str, object] = {
            "synthetic_persons": len(values),
            "swedish_observed_persons": int(data["budget", group, 2024, "persons"]),
            "swedish_observed_persons_error": int(data["budget", group, 2024, "persons_error"]),
        }
        for index, measure in enumerate(("income", "room")):
            actual = float(data["budget", group, 2024, measure])
            estimate = median(value[index] for value in values) if values else None
            result[measure] = {
                "observed_tsek_per_unit": actual,
                "published_margin_tsek": float(data["budget", group, 2024, f"{measure}_error"]),
                "simulated_tsek_per_unit": estimate,
                "error_tsek_per_unit": estimate - actual if estimate is not None else None,
            }
        comparison[group] = result
    return comparison


def _mortgage_comparison(data: Reference, cities: dict[str, CityOutcome]) -> dict[str, object]:
    # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
    loans = [amount for result in cities.values() for amount in result.loan_sizes_2024]
    ltvs = [ratio for result in cities.values() for ratio in result.loan_to_values_2024]
    return {
        "sample_note": "First buyers of small houses in three model cities; FI covers new "
        "mortgages for home purchases in Sweden.",
        "observed_median_mortgage_sek": int(data["mortgage", "SE", 2024, "median_sek"]),
        "simulated_median_mortgage_sek": median(loans) if loans else None,
        "observed_mean_ltv_pct": float(data["mortgage", "SE", 2024, "mean_ltv_pct"]),
        "simulated_mean_ltv_pct": mean(ltvs) if ltvs else None,
        "simulated_mortgages": len(loans),
    }


def report(data: Reference) -> dict[str, object]:
    # @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
    # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
    # @spec SPEC-037#REQ-001 @adr ADR-014#DEC-001
    central = {city: run_city(data, city, Scenario()) for city in _CITIES}
    playback = {
        city: run_city(
            data,
            city,
            Scenario(),
            observed={year: int(data["sales", city, year, "mean_sek"]) for year in _HOLDOUT},
        )
        for city in _CITIES
    }
    sensitivity = {
        name: {city: run_city(data, city, terms, end=2025).price for city in _CITIES}
        for name, terms in (
            ("half_listings", Scenario(listings=2)),
            ("double_listings", Scenario(listings=8)),
            ("background_childless", Scenario(background_children=False)),
        )
    }
    six_births = {city: run_city(data, city, Scenario(top_group_births=6)) for city in _CITIES}
    return {
        "market_names": {key: label for key, (label, _) in _CITIES.items()},
        "scenario_years": [_START, _END],
        "tariff_verified_2024": verify_tariffs(),
        "holdout": _housing_holdout(data, central),
        "budget_diagnostic_2024": _budget_comparison(data, playback),
        "legacy_budget_diagnostic_2024": _budget_comparison(data, playback, scb_scale=False),
        "mortgage_diagnostic_2024": _mortgage_comparison(data, playback),
        "evidence_limits": _EVIDENCE_LIMITS,
        "assumptions": {
            "frozen_after": _YEARS[-1],
            "matched_birth_schedules": {
                family.name: family.births for family in matched_families()
            },
            "tax_on_wages_and_parental_compensation": str(_TAX_RATE),
            "opening_cash_2024_sek": _MATCHED_OPENING_CASH,
            "real_monthly_rents_2024_sek": {code: rent for code, (_, rent) in _CITIES.items()},
            "owner_operating_cost_per_month_2024_sek": _OWNER_COST_PER_MONTH,
            "other_consumption_per_month_2024_sek": _OTHER_PER_MONTH,
            "food_under_six_months_per_month_2024_sek": _INFANT_FOOD,
            "preschool_fee_factor_ages_three_to_five": str(_PRESCHOOL_FEE_FACTOR),
            "preschool_placement_age_months": [12, 71],
            "after_school_placement_age_months": [72, 119],
            "weekday_lunch_removed_from_home_food_from_age_months": 12,
            "base_year_reserve_price_share": str(_RESERVE_SHARE),
            "annual_new_background_households_per_municipality": _ANNUAL_ENTRANTS,
            "background_opening_cash_share_of_cpi_adjusted_city_anchor": ["0.05", "0.175"],
            "background_wage_multiple_of_national_reference": ["0.80", "1.405"],
            "annual_listings_per_municipality": Scenario().listings,
            "credit": {name: str(value) for name, value in asdict(Scenario().credit).items()},
        },
        "sensitivity_prices": sensitivity,
        "sensitivity_exactly_six_births": {
            city: _summary(result.paths["6+"], result.paths["0"])
            for city, result in six_births.items()
        },
        "endogenous_prices": {city: result.price for city, result in central.items()},
        "endogenous_allocation": {city: result.allocation for city, result in central.items()},
        "observed_price_allocation": {city: result.allocation for city, result in playback.items()},
        "endogenous_buyers_at_ask": {
            city: result.buyers_at_ask for city, result in central.items()
        },
        "endogenous_paths": {city: _household_output(result) for city, result in central.items()},
        "observed_price_paths": {
            city: _household_output(result) for city, result in playback.items()
        },
    }


def main() -> None:
    # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, default=_REFERENCE)
    args = parser.parse_args()
    with args.reference.open(encoding="utf-8", newline="") as stream:
        print(json.dumps(report(read_reference(stream)), indent=2))


if __name__ == "__main__":
    main()
