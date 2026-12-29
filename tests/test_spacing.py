import unittest
from unittest.mock import Mock, patch

from nativity.flow_events import World
from nativity.flow_people import Config


class IntervalTests(unittest.TestCase):
    def test_check_denominator(self) -> None:
        # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
        from nativity.spacing_report import apart

        self.assertAlmostEqual(apart(4, 2, 1), 100 / 3)
        with self.assertRaises(ValueError):
            apart(4, 5, 1)
        with self.assertRaises(ValueError):
            apart(3, 0, 1)

    def test_existing_attempt(self) -> None:
        # @spec SPEC-062#REQ-001 @adr ADR-036#DEC-001
        world = World(
            Config(
                population=2,
                ticks=4,
                clock="continuous",
                sibling_wait_months={"third": 60.0},
                rates={"conceive": 0.95},
            )
        )
        a, b = world.people.values()
        a.female, b.female = True, False
        a.partner, b.partner = b.id, a.id
        a.relation_since = b.relation_since = 2020
        a.last_birth = 2023.0
        a.parity = 2
        a.trying = b.trying = True
        world.rng = Mock()
        world.rng.random.return_value = 0.0
        world.decide(a, b)
        self.assertEqual(world.events["planned_conceptions"], 1)
        self.assertEqual(world.events["attempts"], 0)

    def test_settings(self) -> None:
        # @spec SPEC-062#REQ-001 @adr ADR-036#DEC-001
        for settings in (
            {"first": 12.0},
            {"third": 5.0},
            {"fourth_plus": 121.0},
            {"second": float("nan")},
        ):
            with self.assertRaises(ValueError):
                Config(clock="continuous", sibling_wait_months=settings)
        with self.assertRaises(ValueError):
            Config(sibling_wait_months={"second": 12.0})

    def test_wait(self) -> None:
        # @spec SPEC-062#REQ-001 @adr ADR-036#DEC-001
        from nativity.spacing import eligible_offset

        rule = {"second": 12.0, "third": 24.0, "fourth_plus": 18.0}
        self.assertEqual(eligible_offset(rule, 0, 2024.0, 2024.0, 0.0), 0)
        self.assertEqual(eligible_offset(rule, 1, 2023.25, 2024.0, 0.0), 0.25)
        self.assertEqual(eligible_offset(rule, 2, 2023.25, 2024.0, 0.0), 1.25)
        self.assertEqual(eligible_offset(rule, 5, 2023.25, 2024.0, 0.0), 0.75)
        self.assertEqual(eligible_offset(rule, 1, 2023.25, 2024.0, 0.4), 0.4)
        self.assertEqual(eligible_offset({}, 1, 2023.75, 2024.0, 0.25), 0.25)

    def test_exact_time(self) -> None:
        # @spec SPEC-062#REQ-001 @adr ADR-036#DEC-001
        w = World(
            Config(
                population=2,
                ticks=4,
                clock="continuous",
                sibling_wait_months={"second": 12.0, "third": 24.0},
                rates={"conceive": 0.0},
            )
        )
        w.record = True
        a, b = w.people.values()
        a.female, b.female = True, False
        a.partner, b.partner = b.id, a.id
        a.relation_since = b.relation_since = 2020
        a.last_birth = 2023.125
        w.rng = Mock()
        w.rng.random.return_value = 0.0
        with patch.object(w, "readiness", return_value=1.0):
            a.parity = 2
            w.decide(a, b)
            self.assertFalse(a.trying)
            a.parity = 1
            w.decide(a, b)
            self.assertTrue(a.trying)
            self.assertEqual(w.log[-1]["at"], 2024.125)

    def test_spells(self) -> None:
        # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
        from nativity.spacing import Spells, quantile

        book = Spells()
        book.birth(1, 0, 2, 2012.5)
        book.attempt(1, 2014.0)
        book.attempt(1, 2014.25)
        book.birth(1, 2, 1, 2016.5)
        book.birth(2, 0, 1, 2013.0)
        book.birth(3, 0, 1, 2017.0)
        rows = book.summary()
        self.assertEqual(rows[0]["n"], 2)
        self.assertEqual(rows[0]["m0"], 1)
        self.assertEqual(rows[1]["m36"], 0)
        self.assertEqual(rows[1]["m48"], 1)
        self.assertEqual(rows[1]["try24"], 1)
        self.assertEqual(rows[2]["m96"], 0)
        self.assertEqual(rows[2]["early_n"], 0)
        self.assertEqual(rows[1]["early_next"], 1)
        self.assertIsNone(quantile([24, None, None], 0.5))
        self.assertEqual(quantile([24, None, None], 0.25), 24)
