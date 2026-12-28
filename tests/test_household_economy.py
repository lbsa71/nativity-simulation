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
from nativity.household_policy import (
    child_transfers,
    income_based_daily_benefit,
    reference_child_costs,
)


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
        self.assertEqual(
            person.closing,
            PersonState(Education.TERTIARY, True, Employment.EMPLOYED, 100, 40_000),
        )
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
        for month in range(1, 13):
            earlier = (StateChange(1, enrolled=True),) if month > 1 else ()
            invalid = Adult("a", opening, earlier + (StateChange(month, fte_percent=1),))
            with self.subTest(month=month), self.assertRaisesRegex(ValueError, "wages"):
                simulate_household_year(2024, (invalid,))

    def test_employment_bounds_apply_to_opening_and_changed_states(self) -> None:
        # @spec SPEC-034#REQ-001 @adr ADR-011#DEC-001
        employed = PersonState(Education.TERTIARY, False, Employment.EMPLOYED, 100, 40_000)
        invalid = (
            (Employment.EMPLOYED, -1, 40_000),
            (Employment.EMPLOYED, 0, 40_000),
            (Employment.EMPLOYED, 101, 40_000),
            (Employment.EMPLOYED, 100, 0),
            (Employment.EMPLOYED, 100, -1),
            (Employment.UNEMPLOYED, 0, 40_000),
            (Employment.OUTSIDE_WORKFORCE, 1, 0),
        )
        for employment, fte, salary in invalid:
            opening = PersonState(Education.TERTIARY, False, employment, fte, salary)
            change = StateChange(
                2, employment=employment, fte_percent=fte, full_time_monthly_sek=salary
            )
            for adult in Adult("a", opening), Adult("a", employed, (change,)):
                with self.subTest(adult=adult), self.assertRaisesRegex(ValueError, "wages"):
                    simulate_household_year(2024, (adult,))

    def test_payroll_is_attributed_to_each_adult_through_employment_changes(self) -> None:
        # @spec SPEC-034#REQ-001 @adr ADR-011#DEC-001
        employed = PersonState(Education.TERTIARY, True, Employment.EMPLOYED, 50, 40_000)
        adult_a = Adult(
            "a",
            employed,
            changes=(
                StateChange(2, enrolled=False),
                StateChange(3, full_time_monthly_sek=44_000),
                StateChange(
                    4, employment=Employment.UNEMPLOYED, fte_percent=0, full_time_monthly_sek=0
                ),
            ),
        )
        adult_b = Adult(
            "b", PersonState(Education.COMPULSORY, False, Employment.EMPLOYED, 75, 36_000)
        )
        account = simulate_household_year(2024, (adult_a, adult_b))
        a, b = account.persons
        self.assertEqual((a.person_id, b.person_id), ("a", "b"))
        self.assertEqual([m.state.enrolled for m in a.months[:4]], [True, False, False, False])
        self.assertEqual(
            [m.state.employment for m in a.months[:4]],
            [Employment.EMPLOYED] * 3 + [Employment.UNEMPLOYED],
        )
        self.assertEqual([m.paid_wages for m in a.months[:4]], [20_000, 20_000, 22_000, 0])
        self.assertEqual([m.paid_wages for m in b.months], [27_000] * 12)
        self.assertEqual(
            [m.paid_wages for m in account.months[:4]], [47_000, 47_000, 49_000, 27_000]
        )
        self.assertEqual(
            a.closing,
            PersonState(Education.TERTIARY, False, Employment.UNEMPLOYED, 0, 0),
        )
        self.assertEqual(b.closing, adult_b.opening)

    def test_no_leave_reconciles_every_payroll_and_annual_cash_flow(self) -> None:
        # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
        state = PersonState(Education.TERTIARY, False, Employment.EMPLOYED, 81, 30_001)
        result = simulate_household_year(2024, (Adult("a", state),))
        for month in (*result.persons[0].months, *result.months):
            self.assertEqual(month.scheduled_pay, Decimal("24300.81"))
            self.assertEqual(month.paid_wages, month.scheduled_pay)
            self.assertEqual(month.forgone_wages, 0)
            self.assertEqual(month.parental_compensation, 0)
        self.assertEqual(result.totals.scheduled_pay, Decimal("291609.72"))
        self.assertEqual(result.totals.paid_wages, result.totals.scheduled_pay)
        self.assertEqual(result.totals.remaining_gross_loss, 0)
        self.assertEqual(result.totals.gross_cash_after_child_cost, result.totals.paid_wages)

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

    def test_uncapped_rounding_and_gross_budget_identities(self) -> None:
        # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
        self.assertEqual(income_based_daily_benefit(360_100), 766)
        state = PersonState(Education.TERTIARY, False, Employment.EMPLOYED, 100, 30_000)
        adult = Adult("a", state, leave=(LeaveMonth(1, 25, Decimal("1.125"), sgi_sek=360_000),))
        children = (
            ChildMonth("b", 1, 24, True, extra_direct_cost_sek=60),
            ChildMonth("c", 1, 12, True),
        )
        account = simulate_household_year(2024, (adult,), children)
        january = account.months[0]
        self.assertEqual(january.parental_compensation, Decimal("860.63"))
        self.assertEqual(january.remaining_gross_loss, Decimal("6639.37"))
        self.assertEqual(january.direct_child_cost, 8510)
        self.assertEqual(january.gross_cash_after_child_cost, Decimal("17500.63"))
        for period in (january, account.totals):
            self.assertEqual(period.scheduled_pay - period.paid_wages, period.forgone_wages)
            self.assertEqual(
                period.forgone_wages - period.parental_compensation,
                period.remaining_gross_loss,
            )
            cost, food = period.direct_child_cost, period.child_food_cost
            assert cost is not None and food is not None
            self.assertEqual(
                cost, food + period.other_reference_child_cost + period.extra_direct_child_cost
            )
            self.assertEqual(
                period.gross_cash_after_child_cost,
                period.paid_wages
                + period.parental_compensation
                + period.child_allowance
                + period.sibling_supplement
                - cost,
            )

    def test_simultaneous_child_arrivals_and_household_transfers(self) -> None:
        # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
        self.assertEqual(
            [child_transfers(count) for count in range(7)],
            [(0, 0), (1250, 0), (2500, 150), (3750, 730), (5000, 1740), (6250, 2990), (7500, 4240)],
        )
        for count in range(5, 25):
            prior_allowance, prior_supplement = child_transfers(count - 1)
            allowance, supplement = child_transfers(count)
            with self.subTest(eligible_children=count):
                self.assertEqual(
                    (allowance - prior_allowance, supplement - prior_supplement), (1250, 1250)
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

    def test_reference_costs_match_all_published_age_bands(self) -> None:
        # @spec SPEC-034#REQ-002 @adr ADR-011#DEC-002
        # Konsumentverket 2024, monthly food with all meals at home and other individual costs.
        food = (
            (None,) * 6
            + (1090,) * 6
            + (1220,) * 12
            + (1630,) * 48
            + (2380,) * 48
            + (2990,) * 48
            + (3600,) * 48
        )
        other = (
            (2860,) * 12 + (2800,) * 36 + (2000,) * 36 + (2160,) * 48 + (2270,) * 48 + (2720,) * 36
        )
        expected = list(zip(food, other, strict=True))
        self.assertEqual(len(expected), 216)
        self.assertEqual([reference_child_costs(age) for age in range(216)], expected)
        for invalid_age in (-1, 216):
            with self.subTest(age=invalid_age), self.assertRaisesRegex(ValueError, "child age"):
                reference_child_costs(invalid_age)
