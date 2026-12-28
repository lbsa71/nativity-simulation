"""Published Swedish rates and individual reference costs for calendar year 2024."""

from decimal import ROUND_HALF_UP, Decimal

# @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
_BASIC_DAILY_SEK = 250
_LOW_DAILY_SEK = 180
_SGI_CAP = 573_000
_ALLOWANCE = 1250
_SUPPLEMENT_THROUGH_FOUR = (0, 0, 150, 730, 1740)


def income_based_daily_benefit(sgi_sek: int) -> int:
    # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
    if sgi_sek < 0:
        raise ValueError("SGI must be nonnegative")
    daily = min(sgi_sek, _SGI_CAP) * Decimal("0.776") / 365
    return max(_BASIC_DAILY_SEK, int(daily.to_integral_value(rounding=ROUND_HALF_UP)))


def parental_payment(
    income_days: Decimal,
    basic_days: Decimal,
    low_days: Decimal,
    sgi_sek: int | None,
) -> Decimal:
    # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
    if income_days and sgi_sek is None:
        raise ValueError("income-based days require supplied SGI")
    daily = income_based_daily_benefit(sgi_sek) if sgi_sek is not None else 0
    return income_days * daily + basic_days * _BASIC_DAILY_SEK + low_days * _LOW_DAILY_SEK


def child_transfers(eligible_count: int) -> tuple[int, int]:
    # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
    if eligible_count < 0:
        raise ValueError("eligible children must be nonnegative")
    supplement = _SUPPLEMENT_THROUGH_FOUR[min(eligible_count, 4)]
    return _ALLOWANCE * eligible_count, supplement + _ALLOWANCE * max(0, eligible_count - 4)


def reference_child_costs(age_months: int) -> tuple[int | None, int]:
    # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
    if not 0 <= age_months < 216:
        raise ValueError("child age must be 0–215 months for the 2024 reference")
    food_bands = (
        (6, None),
        (12, 1090),
        (24, 1220),
        (72, 1630),
        (120, 2380),
        (168, 2990),
        (216, 3600),
    )
    other_bands = ((12, 2860), (48, 2800), (84, 2000), (132, 2160), (180, 2270), (216, 2720))
    food = next(cost for upper, cost in food_bands if age_months < upper)
    other = next(cost for upper, cost in other_bands if age_months < upper)
    return food, other
