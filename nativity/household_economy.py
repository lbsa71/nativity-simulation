"""Monthly exposure inside one synthetic person and household year."""

from calendar import monthrange
from collections.abc import Callable, Iterable
from dataclasses import dataclass, fields, replace
from decimal import ROUND_HALF_UP, Decimal
from enum import StrEnum

from nativity.household_policy import child_transfers, parental_payment, reference_child_costs


class Education(StrEnum):
    COMPULSORY = "compulsory"
    UPPER_SECONDARY = "upper_secondary"
    TERTIARY = "tertiary"
    UNKNOWN = "unknown"


class Employment(StrEnum):
    EMPLOYED = "employed"
    UNEMPLOYED = "unemployed"
    OUTSIDE_WORKFORCE = "outside_workforce"


# @spec SPEC-034#REQ-001 @adr ADR-011#DEC-001
@dataclass(frozen=True)
class PersonState:
    education: Education
    enrolled: bool
    employment: Employment
    fte_percent: int
    full_time_monthly_sek: int


@dataclass(frozen=True)
class StateChange:
    month: int
    education: Education | None = None
    enrolled: bool | None = None
    employment: Employment | None = None
    fte_percent: int | None = None
    full_time_monthly_sek: int | None = None


# @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
@dataclass(frozen=True)
class LeaveMonth:
    month: int
    lost_work_percent: int
    income_days: Decimal = Decimal(0)
    basic_days: Decimal = Decimal(0)
    low_days: Decimal = Decimal(0)
    sgi_sek: int | None = None


@dataclass(frozen=True)
class Adult:
    person_id: str
    opening: PersonState
    changes: tuple[StateChange, ...] = ()
    leave: tuple[LeaveMonth, ...] = ()


@dataclass(frozen=True)
class ChildMonth:
    child_id: str
    month: int
    age_months: int
    allowance_eligible: bool
    food_override_sek: int | None = None
    extra_direct_cost_sek: int = 0


@dataclass(frozen=True)
class Payroll:
    scheduled_pay: Decimal
    paid_wages: Decimal
    parental_compensation: Decimal

    # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
    @property
    def forgone_wages(self) -> Decimal:
        return self.scheduled_pay - self.paid_wages

    @property
    def remaining_gross_loss(self) -> Decimal:
        # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
        return self.forgone_wages - self.parental_compensation


@dataclass(frozen=True)
class PersonMonth(Payroll):
    month: int
    state: PersonState


@dataclass(frozen=True)
class PersonYear:
    person_id: str
    opening: PersonState
    months: tuple[PersonMonth, ...]

    @property
    def closing(self) -> PersonState:
        return self.months[-1].state


@dataclass(frozen=True)
class HouseholdBudget(Payroll):
    child_allowance: int
    sibling_supplement: int
    child_food_cost: int | None
    other_reference_child_cost: int
    extra_direct_child_cost: int

    # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
    @property
    def direct_child_cost(self) -> int | None:
        if self.child_food_cost is None:
            return None
        return self.child_food_cost + self.other_reference_child_cost + self.extra_direct_child_cost

    @property
    def gross_cash_after_child_cost(self) -> Decimal | None:
        # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
        cost = self.direct_child_cost
        if cost is None:
            return None
        transfers = self.parental_compensation + self.child_allowance + self.sibling_supplement
        return self.paid_wages + transfers - cost


@dataclass(frozen=True)
class HouseholdMonth(HouseholdBudget):
    month: int
    children_present: int
    eligible_children: int


@dataclass(frozen=True)
class HouseholdYear:
    year: int
    persons: tuple[PersonYear, ...]
    children: tuple[ChildMonth, ...]
    months: tuple[HouseholdMonth, ...]
    totals: HouseholdBudget


def _validate_month(month: int) -> None:
    # @spec SPEC-034#REQ-001 @adr ADR-011#DEC-001
    # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
    if not 1 <= month <= 12:
        raise ValueError("month must be 1–12")


def _events_by_month[T](
    events: Iterable[T],
    month_of: Callable[[T], int],
    description: str,
) -> dict[int, T]:
    # @spec SPEC-034#REQ-001 @adr ADR-011#DEC-001
    # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
    index: dict[int, T] = {}
    for event in events:
        month = month_of(event)
        _validate_month(month)
        if month in index:
            raise ValueError(f"duplicate {description} in month {month}")
        index[month] = event
    return index


def _validate_state(state: PersonState) -> None:
    # @spec SPEC-034#REQ-001 @adr ADR-011#DEC-001
    if state.employment == Employment.EMPLOYED:
        consistent = 0 < state.fte_percent <= 100 and state.full_time_monthly_sek > 0
    else:
        consistent = state.fte_percent == state.full_time_monthly_sek == 0
    if not consistent:
        raise ValueError("employment, work intensity and wages are inconsistent")


def _round_cash(amount: Decimal) -> Decimal:
    # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
    return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def _payroll(year: int, state: PersonState, leave: LeaveMonth) -> PersonMonth:
    # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
    if not 0 <= leave.lost_work_percent <= 100:
        raise ValueError("wage absence must be 0–100 percent")
    days = leave.income_days, leave.basic_days, leave.low_days
    if any(not day.is_finite() or day < 0 for day in days):
        raise ValueError("paid days must be finite and nonnegative")
    if sum(days) > monthrange(year, leave.month)[1]:
        raise ValueError("paid days exceed days in month")
    scheduled = Decimal(state.full_time_monthly_sek) * state.fte_percent / 100
    paid = scheduled * (100 - leave.lost_work_percent) / 100
    compensation = parental_payment(*days, leave.sgi_sek)
    return PersonMonth(
        _round_cash(scheduled),
        _round_cash(paid),
        _round_cash(compensation),
        leave.month,
        state,
    )


def _person_year(year: int, adult: Adult) -> PersonYear:
    # @spec SPEC-034#REQ-001 @adr ADR-011#DEC-001
    changes = _events_by_month(adult.changes, lambda change: change.month, "state change")
    leave = _events_by_month(adult.leave, lambda entry: entry.month, "leave")
    state = adult.opening
    _validate_state(state)
    months = []
    for month in range(1, 13):
        if change := changes.get(month):
            updates = {
                field.name: value
                for field in fields(state)
                if (value := getattr(change, field.name)) is not None
            }
            state = replace(state, **updates)
            _validate_state(state)
        months.append(_payroll(year, state, leave.get(month, LeaveMonth(month, 0))))
    return PersonYear(adult.person_id, adult.opening, tuple(months))


def _group_children(children: tuple[ChildMonth, ...]) -> dict[int, list[ChildMonth]]:
    # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
    result: dict[int, list[ChildMonth]] = {month: [] for month in range(1, 13)}
    cohorts: dict[str, int] = {}
    recorded: set[tuple[str, int]] = set()
    for entry in children:
        _validate_month(entry.month)
        key = entry.child_id, entry.month
        if key in recorded:
            raise ValueError(f"duplicate child in month {entry.month}: {entry.child_id}")
        recorded.add(key)
        cohort = entry.age_months - entry.month
        if cohorts.setdefault(entry.child_id, cohort) != cohort:
            raise ValueError(f"inconsistent child age: {entry.child_id}")
        result[entry.month].append(entry)
    return result


def _sum_complete(costs: Iterable[int | None]) -> int | None:
    # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
    total = 0
    for cost in costs:
        if cost is None:
            return None
        total += cost
    return total


def _household_month(
    month: int,
    payrolls: tuple[PersonMonth, ...],
    children: list[ChildMonth],
) -> HouseholdMonth:
    # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
    food_costs = []
    other_total = 0
    extra_total = 0
    for child in children:
        food, other = reference_child_costs(child.age_months)
        if child.food_override_sek is not None:
            food = child.food_override_sek
        if (food is not None and food < 0) or child.extra_direct_cost_sek < 0:
            raise ValueError("child costs must be nonnegative")
        food_costs.append(food)
        other_total += other
        extra_total += child.extra_direct_cost_sek
    eligible_count = sum(child.allowance_eligible for child in children)
    allowance, supplement = child_transfers(eligible_count)
    return HouseholdMonth(
        sum((pay.scheduled_pay for pay in payrolls), Decimal(0)),
        sum((pay.paid_wages for pay in payrolls), Decimal(0)),
        sum((pay.parental_compensation for pay in payrolls), Decimal(0)),
        allowance,
        supplement,
        _sum_complete(food_costs),
        other_total,
        extra_total,
        month,
        len(children),
        eligible_count,
    )


def simulate_household_year(
    year: int,
    adults: tuple[Adult, ...],
    children: tuple[ChildMonth, ...] = (),
) -> HouseholdYear:
    # @spec SPEC-034#REQ-001 @adr ADR-011#DEC-001
    # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
    if year != 2024:
        raise ValueError("Swedish household policy and reference costs are defined for 2024")
    if len({adult.person_id for adult in adults}) != len(adults):
        raise ValueError("duplicate adult in household")
    if {adult.person_id for adult in adults}.intersection(child.child_id for child in children):
        raise ValueError("a person cannot be both an adult and a child in this account")
    persons = tuple(_person_year(year, adult) for adult in adults)
    roster = _group_children(children)
    months = tuple(
        _household_month(
            month,
            tuple(person.months[month - 1] for person in persons),
            roster[month],
        )
        for month in range(1, 13)
    )
    totals = HouseholdBudget(
        sum((entry.scheduled_pay for entry in months), Decimal(0)),
        sum((entry.paid_wages for entry in months), Decimal(0)),
        sum((entry.parental_compensation for entry in months), Decimal(0)),
        sum(entry.child_allowance for entry in months),
        sum(entry.sibling_supplement for entry in months),
        _sum_complete(entry.child_food_cost for entry in months),
        sum(entry.other_reference_child_cost for entry in months),
        sum(entry.extra_direct_child_cost for entry in months),
    )
    return HouseholdYear(year, persons, children, months, totals)
