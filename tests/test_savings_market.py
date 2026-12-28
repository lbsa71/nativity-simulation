import unittest
from decimal import Decimal

from nativity.savings_market import (
    Balance,
    Budget,
    CreditRules,
    Offer,
    advance_budget,
    clear_market,
    eligible_offer,
    settle,
)


class SavingsMarketTests(unittest.TestCase):
    def test_purchase_conserves_net_worth_and_ownership_changes_next_budget(self) -> None:
        # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
        opening = Balance(cash=300_000)
        purchase = settle(opening, Offer(300_000, 900_000), 1_000_000, Decimal("0.15"))
        self.assertEqual(purchase.deposit, 150_000)
        self.assertEqual(purchase.balance.mortgage, 850_000)
        self.assertEqual(opening.net_worth(0), purchase.balance.net_worth(1_000_000))
        budget = Budget(450_000, 400_000, 32_000, 85_000, 30_000, 150, 43_000, 9_000, 120_000)
        year = advance_budget(
            purchase.balance,
            budget,
            90_000,
            25_000,
            Decimal("0.04"),
            Decimal("0.02"),
        )
        self.assertEqual(year.budget.forgone_wages, 50_000)
        self.assertEqual(year.budget.disposable, 377_150)
        self.assertEqual(year.interest, 34_000)
        self.assertEqual(year.amortization, 17_000)
        self.assertEqual(year.closing.mortgage, 833_000)
        self.assertEqual(year.closing.cash, 279_150)
        self.assertEqual(year.closing.net_worth(1_000_000), 446_150)

    def test_shortfall_is_carried_and_repaid_before_building_cash(self) -> None:
        # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
        budget = Budget(100_000, 100_000, 0, 0, 0, 0, 0, 0, 80_000)
        year = advance_budget(Balance(cash=10_000), budget, 40_000, 0, Decimal(0), Decimal(0))
        self.assertEqual(year.closing, Balance(shortfall=10_000))
        recovery = advance_budget(year.closing, budget, 5_000, 0, Decimal(0), Decimal(0))
        self.assertEqual(recovery.closing, Balance(cash=5_000))

    def test_cash_credit_supply_and_other_bids_constrain_purchase(self) -> None:
        # @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
        rules = CreditRules()
        budget = Budget(440_000, 440_000, 0, 110_000, 0, 0, 0, 0, 150_000)
        offer = eligible_offer(Balance(cash=200_000), budget, 12_000, Decimal("0.03"), rules)
        self.assertEqual(offer.cash, 150_000)
        self.assertEqual(offer.ceiling(rules.deposit_share), 1_000_000)
        offers = {"a": offer, "b": Offer(220_000, 1_200_000), "c": Offer(180_000, 1_000_000)}
        first = clear_market(offers, 1, 900_000, rules.deposit_share)
        self.assertEqual((first.price, first.winners), (1_180_000, ("b",)))
        self.assertEqual(clear_market(offers, 2, 900_000, rules.deposit_share).price, 1_000_000)
        self.assertEqual(clear_market({"a": offer}, 1, 900_000, rules.deposit_share).price, 900_000)
        self.assertIsNone(clear_market(offers, 0, 900_000, rules.deposit_share).price)
        replay = clear_market(offers, 2, 1_050_000, rules.deposit_share, fixed_price=True)
        self.assertEqual((replay.price, replay.winners), (1_050_000, ("b", "c")))
        with self.assertRaises(ValueError):
            settle(Balance(cash=200_000), offer, 1_050_000, rules.deposit_share)

    def test_credit_limit_can_require_more_cash_than_the_minimum(self) -> None:
        # @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
        balance = Balance(cash=350_000)
        offer = Offer(300_000, 700_000)
        purchase = settle(balance, offer, 1_000_000, Decimal("0.15"))
        self.assertEqual(purchase.deposit, 300_000)
        self.assertEqual(purchase.balance.cash, 50_000)
        self.assertEqual(purchase.balance.mortgage, 700_000)
        self.assertEqual(purchase.balance.net_worth(1_000_000), 350_000)
        self.assertEqual(
            clear_market({"b": offer, "a": offer}, 1, 900_000, Decimal("0.15")).winners,
            ("a",),
        )

    def test_existing_owners_and_unfunded_households_cannot_bid(self) -> None:
        # @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
        book = Budget(440_000, 440_000, 0, 110_000, 0, 0, 0, 0, 100_000)
        owner = Balance(
            cash=400_000, mortgage=700_000, purchase_price=950_000, original_mortgage=750_000
        )
        unfunded = Balance(shortfall=1_000)
        for balance in (owner, unfunded):
            with self.subTest(balance=balance):
                self.assertEqual(
                    eligible_offer(balance, book, 35_000, Decimal("0.04"), CreditRules()),
                    Offer(0, 0),
                )

    def test_payment_capacity_can_bind_before_the_income_multiple(self) -> None:
        # @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
        book = Budget(440_000, 440_000, 0, 110_000, 0, 0, 0, 0, 315_000)
        rules = CreditRules()
        balance = Balance(cash=200_000)
        affordable = eligible_offer(balance, book, 12_000, Decimal("0.03"), rules)
        self.assertEqual(affordable.credit, 37_500)
        self.assertEqual(affordable.ceiling(rules.deposit_share), 187_500)
        self.assertEqual(eligible_offer(balance, book, 16_000, Decimal("0.03"), rules), Offer(0, 0))
