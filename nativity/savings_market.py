"""Annual household cash books and a uniform-price first-buyer market."""

from dataclasses import dataclass
from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal


def whole_sek(value: Decimal) -> int:
    # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
    return int(value.to_integral_value(rounding=ROUND_HALF_UP))


@dataclass(frozen=True)
class Budget:
    scheduled_wages: int
    paid_wages: int
    parental_compensation: int
    taxes: int
    child_allowance: int
    sibling_supplement: int
    child_expenses: int
    childcare: int
    other_consumption: int

    @property
    def forgone_wages(self) -> int:
        # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
        return self.scheduled_wages - self.paid_wages

    @property
    def disposable(self) -> int:
        # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
        return (
            self.paid_wages
            + self.parental_compensation
            + self.child_allowance
            + self.sibling_supplement
            - self.taxes
        )

    @property
    def after_nonhousing(self) -> int:
        return self.disposable - self.child_expenses - self.childcare - self.other_consumption


@dataclass(frozen=True)
class Balance:
    cash: int = 0
    shortfall: int = 0
    mortgage: int = 0
    purchase_price: int = 0
    original_mortgage: int = 0

    @property
    def owner(self) -> bool:
        return self.purchase_price > 0

    def housing_equity(self, quote: int) -> int:
        # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
        return quote - self.mortgage if self.owner else 0

    def net_worth(self, quote: int) -> int:
        # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
        return self.cash - self.shortfall + self.housing_equity(quote)


@dataclass(frozen=True)
class BudgetYear:
    budget: Budget
    opening: Balance
    closing: Balance
    housing_running_cost: int
    interest: int
    amortization: int

    @property
    def cash_flow(self) -> int:
        # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
        return (
            self.budget.after_nonhousing
            - self.housing_running_cost
            - self.interest
            - self.amortization
        )


def advance_budget(
    opening: Balance,
    budget: Budget,
    rent: int,
    owner_running_cost: int,
    mortgage_rate: Decimal,
    amortization_rate: Decimal,
) -> BudgetYear:
    # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
    cost = owner_running_cost if opening.owner else rent
    interest = whole_sek(opening.mortgage * mortgage_rate)
    amortization = min(opening.mortgage, whole_sek(opening.original_mortgage * amortization_rate))
    available = (
        opening.cash - opening.shortfall + budget.after_nonhousing - cost - interest - amortization
    )
    closing = Balance(
        cash=max(available, 0),
        shortfall=max(-available, 0),
        mortgage=opening.mortgage - amortization,
        purchase_price=opening.purchase_price,
        original_mortgage=opening.original_mortgage,
    )
    return BudgetYear(budget, opening, closing, cost, interest, amortization)


@dataclass(frozen=True)
class CreditRules:
    deposit_share: Decimal = Decimal("0.15")
    liquid_reserve: int = 50_000
    minimum_stress_rate: Decimal = Decimal("0.06")
    stress_margin: Decimal = Decimal("0.02")
    principal_rate: Decimal = Decimal("0.02")
    income_multiple: Decimal = Decimal("4.5")


@dataclass(frozen=True)
class Offer:
    cash: int
    credit: int

    def ceiling(self, deposit_share: Decimal) -> int:
        # @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
        if not 0 < deposit_share <= 1:
            raise ValueError("deposit share must be in (0, 1]")
        return min(int(self.cash / deposit_share), self.cash + self.credit)


def eligible_offer(
    balance: Balance,
    budget: Budget,
    owner_running_cost: int,
    new_rate: Decimal,
    rules: CreditRules,
) -> Offer:
    # @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
    if balance.owner or balance.shortfall:
        return Offer(0, 0)
    available = max(0, balance.cash - rules.liquid_reserve)
    remaining = budget.after_nonhousing - owner_running_cost
    if remaining < 0:
        return Offer(0, 0)
    stressed_payment = max(new_rate + rules.stress_margin, rules.minimum_stress_rate)
    credit = min(
        int(remaining / (stressed_payment + rules.principal_rate)),
        int(budget.paid_wages * rules.income_multiple),
    )
    return Offer(available, credit)


@dataclass(frozen=True)
class MarketResult:
    price: int | None
    winners: tuple[str, ...]
    bidders_at_ask: int


def clear_market(
    offers: dict[str, Offer],
    listings: int,
    ask: int,
    deposit_share: Decimal,
    *,
    fixed_price: bool = False,
) -> MarketResult:
    # @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
    if listings < 0 or ask <= 0:
        raise ValueError("listings must be nonnegative and ask must be positive")
    bids = sorted(
        ((-offer.ceiling(deposit_share), buyer) for buyer, offer in offers.items()),
    )
    eligible = [(bid, buyer) for bid, buyer in bids if -bid >= ask]
    if not eligible or not listings:
        return MarketResult(None, (), len(eligible))
    price = ask
    if not fixed_price and len(eligible) > listings:
        price = -eligible[listings][0]
    return MarketResult(price, tuple(buyer for _, buyer in eligible[:listings]), len(eligible))


@dataclass(frozen=True)
class Purchase:
    balance: Balance
    deposit: int


def minimum_deposit(price: int, share: Decimal) -> int:
    # @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
    return int((price * share).to_integral_value(rounding=ROUND_CEILING))


def settle(balance: Balance, offer: Offer, price: int, deposit_share: Decimal) -> Purchase:
    # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
    # @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
    deposit = max(minimum_deposit(price, deposit_share), price - offer.credit)
    if (
        price <= 0
        or balance.owner
        or balance.shortfall
        or deposit > min(offer.cash, balance.cash)
        or price > offer.ceiling(deposit_share)
    ):
        raise ValueError("purchase is outside the funded offer")
    mortgage = price - deposit
    return Purchase(Balance(balance.cash - deposit, 0, mortgage, price, mortgage), deposit)
