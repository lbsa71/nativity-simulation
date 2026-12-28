import unittest
from decimal import Decimal

from nativity.savings_validation import (
    Conditions,
    Family,
    Reference,
    Scenario,
    annual_budget,
    childcare_fee,
    matched_families,
    run_city,
    verify_tariffs,
)


class SavingsValidationTests(unittest.TestCase):
    def test_full_charge_fee_uses_rank_and_public_rounding(self) -> None:
        # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
        self.assertEqual(childcare_fee(80_000, ("preschool",) * 4), 3376)
        self.assertEqual(childcare_fee(80_000, ("school",) * 4), 2251)
        self.assertEqual(childcare_fee(40_000, ("preschool", "school", "school")), 2000)
        self.assertEqual(
            verify_tariffs(), {"preschool": [1688, 1125, 563, 0], "school": [1125, 563, 563, 0]}
        )

    def test_matched_histories_and_twins_share_one_leave_schedule(self) -> None:
        # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
        conditions = Conditions(2024, 38000, 45000, Decimal("1"), Decimal("0.04"), Decimal("0.04"))
        families = matched_families()
        self.assertEqual([len(family.births) for family in families], [0, 1, 2, 3, 4, 5, 7])
        self.assertEqual(len(matched_families(6)[-1].births), 6)
        single = annual_budget(Family("single", ((2024, 7),)), 2024, conditions)
        twins = annual_budget(Family("twins", ((2024, 7), (2024, 7))), 2024, conditions)
        self.assertEqual(single.forgone_wages, twins.forgone_wages)
        self.assertEqual(single.parental_compensation, twins.parental_compensation)
        self.assertGreater(twins.child_expenses, single.child_expenses)
        self.assertGreater(twins.child_allowance, single.child_allowance)
        self.assertEqual(Family("older", ((2006, 12),)).children_at(2024, 12), 0)

    def test_held_out_prices_only_change_the_observed_price_run(self) -> None:
        # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
        data: Reference = {}
        city = "0180"
        for year in range(2019, 2025):
            data["cpi", "SE", year, "index"] = Decimal(100)
            data["wage", "2", year, "monthly_sek"] = Decimal(38_000)
            data["wage", "1", year, "monthly_sek"] = Decimal(45_000)
            data["rate", "SE", year, "new_pct"] = Decimal("2.50")
            data["rate", "SE", year, "stock_pct"] = Decimal("2.50")
            data["sales", city, year, "mean_sek"] = Decimal(2_000_000)
        changed = data | {("sales", city, 2020, "mean_sek"): Decimal(5_000_000)}
        first = run_city(data, city, Scenario(), end=2021)
        second = run_city(changed, city, Scenario(), end=2021)
        self.assertEqual(first, second)
        low = run_city(data, city, Scenario(), observed={2020: 2_000_000}, end=2020)
        high = run_city(changed, city, Scenario(), observed={2020: 5_000_000}, end=2020)
        self.assertLess(low.paths["0"][0].deposit_required, high.paths["0"][0].deposit_required)
        self.assertEqual(first.paths["2"][1].account.opening, first.paths["2"][0].closing)
