import unittest
from decimal import Decimal

from nativity.household_economy import (
    Adult,
    ChildMonth,
    Education,
    Employment,
    LeaveMonth,
    PersonState,
    StateChange,
    simulate_household_year,
)
from nativity.household_policy import child_transfers, income_based_daily_benefit


class HouseholdEconomyTests(unittest.TestCase):
    def test_partial_changes_and_calendar_month_pay(self) -> None:
        # @spec SPEC-034#REQ-001 @adr ADR-011#DEC-001
        adult = Adult(
            "a",
            PersonState(Education.UPPER_SECONDARY, True, Employment.EMPLOYED, 80, 40_000),
            changes=(StateChange(9, fte_percent=100), StateChange(6, education=Education.TERTIARY)),
            leave=(LeaveMonth(6, 50, income_days=Decimal("10.5"), sgi_sek=360_000),),
        )
        result = simulate_household_year(2024, (adult,))
        person = result.persons[0]
        self.assertEqual(len(person.months), 12)
        self.assertEqual(person.months[4].state.education, Education.UPPER_SECONDARY)
        june = person.months[5]
        self.assertEqual(june.state.education, Education.TERTIARY)
        self.assertTrue(june.state.enrolled)
        self.assertEqual(june.state.employment, Employment.EMPLOYED)
        self.assertEqual(june.state.fte_percent, 80)
        self.assertEqual(june.scheduled_pay, 32_000)
        self.assertEqual(june.paid_wages, 16_000)
        self.assertEqual(june.forgone_wages, 16_000)
        self.assertEqual(june.parental_compensation, Decimal("8032.50"))
        self.assertEqual(june.remaining_gross_loss, Decimal("7967.50"))
        self.assertEqual(person.closing.fte_percent, 100)
        self.assertEqual(person.closing.education, Education.TERTIARY)
        self.assertEqual(result.totals.scheduled_pay, 416_000)
        self.assertEqual(result.totals.paid_wages, 400_000)

    def test_invalid_or_ambiguous_events_are_rejected(self) -> None:
        # @spec SPEC-034#REQ-001 @adr ADR-011#DEC-001
        opening = PersonState(Education.COMPULSORY, False, Employment.UNEMPLOYED, 0, 0)
        adult = Adult("a", opening)
        with self.assertRaisesRegex(ValueError, "duplicate adult"):
            simulate_household_year(2024, (adult, adult))
        with self.assertRaisesRegex(ValueError, "month"):
            simulate_household_year(2024, (Adult("a", opening, (StateChange(13),)),))
        with self.assertRaisesRegex(ValueError, "duplicate .*month"):
            simulate_household_year(2024, (Adult("a", opening, (StateChange(1), StateChange(1))),))
        with self.assertRaisesRegex(ValueError, "wages"):
            simulate_household_year(2024, (Adult("a", opening, (StateChange(1, fte_percent=1),)),))

    def test_parental_policy_and_paid_days_are_distinct_from_absence(self) -> None:
        # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
        self.assertEqual(income_based_daily_benefit(800_000), 1218)
        self.assertEqual(income_based_daily_benefit(573_000), 1218)
        self.assertEqual(income_based_daily_benefit(20_000), 250)
        opening = PersonState(Education.UNKNOWN, True, Employment.OUTSIDE_WORKFORCE, 0, 0)
        adult = Adult(
            "a",
            opening,
            leave=(
                LeaveMonth(1, 0, basic_days=Decimal(2), low_days=Decimal(1)),
                LeaveMonth(2, 0, basic_days=Decimal(29)),
            ),
        )
        result = simulate_household_year(2024, (adult,))
        self.assertEqual(result.months[0].parental_compensation, 680)
        self.assertEqual(result.months[0].remaining_gross_loss, -680)
        self.assertEqual(result.months[1].parental_compensation, 7250)
        with self.assertRaisesRegex(ValueError, "paid days"):
            invalid = Adult("a", opening, leave=(LeaveMonth(2, 0, basic_days=Decimal(30)),))
            simulate_household_year(2024, (invalid,))
        with self.assertRaisesRegex(ValueError, "SGI"):
            invalid = Adult("a", opening, leave=(LeaveMonth(1, 0, income_days=Decimal(1)),))
            simulate_household_year(2024, (invalid,))
        with self.assertRaisesRegex(ValueError, "2024"):
            simulate_household_year(2025, (adult,))

    def test_simultaneous_child_arrivals_and_household_transfers(self) -> None:
        # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
        self.assertEqual(
            [child_transfers(count) for count in range(7)],
            [(0, 0), (1250, 0), (2500, 150), (3750, 730), (5000, 1740), (6250, 2990), (7500, 4240)],
        )
        children = (
            ChildMonth("a", 9, 0, False, food_override_sek=500, extra_direct_cost_sek=30),
            ChildMonth("b", 9, 0, False, food_override_sek=500),
            ChildMonth("a", 10, 1, True, food_override_sek=500),
            ChildMonth("b", 10, 1, True, food_override_sek=500),
        )
        result = simulate_household_year(2024, (), children)
        self.assertEqual(result.months[7].children_present, 0)
        september, october = result.months[8:10]
        self.assertEqual(september.children_present, 2)
        self.assertEqual(september.eligible_children, 0)
        self.assertEqual(september.child_food_cost, 1_000)
        self.assertEqual(september.other_reference_child_cost, 5_720)
        self.assertEqual(september.extra_direct_child_cost, 30)
        self.assertEqual(september.direct_child_cost, 6_750)
        self.assertEqual(october.child_allowance, 2_500)
        self.assertEqual(october.sibling_supplement, 150)
        self.assertEqual(result.totals.gross_cash_after_child_cost, -10_820)
        with self.assertRaisesRegex(ValueError, "duplicate child"):
            simulate_household_year(2024, (), (children[0], children[0]))
        with self.assertRaisesRegex(ValueError, "age"):
            simulate_household_year(2024, (), (children[0], ChildMonth("a", 10, 3, True)))

    def test_unknown_food_stays_unknown_through_annual_totals(self) -> None:
        # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
        children = (ChildMonth("a", 1, 5, True), ChildMonth("a", 2, 6, True))
        result = simulate_household_year(2024, (), children)
        self.assertEqual(result.months[1].child_food_cost, 1090)
        self.assertIsNone(result.months[0].child_food_cost)
        self.assertIsNone(result.totals.direct_child_cost)
        self.assertIsNone(result.totals.gross_cash_after_child_cost)
        self.assertEqual(result.totals.other_reference_child_cost, 5720)
        self.assertEqual(result.totals.child_allowance, 2500)
