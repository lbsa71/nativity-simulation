import unittest
from unittest.mock import Mock

from nativity.age_model import biological_age, father_age, projected, risk, timing
from nativity.age_panel import scenarios
from nativity.flow_events import World
from nativity.flow_people import Config


class AgeTests(unittest.TestCase):
    def test_age(self) -> None:
        # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
        self.assertIsNone(Config().age_model)
        with self.assertRaises(ValueError):
            Config(age_model={})
        for bad in ({"retirement": 2.0}, {"partner": -1.0}, {"timing": 0.5}, {"other": 1.0}):
            with self.assertRaises(ValueError):
                Config(clock="continuous", age_model=bad)
        model = Config(clock="continuous", age_model={}).age_model
        assert model
        self.assertEqual(projected(47.25), (61, 64, 67, 73))
        self.assertEqual(father_age(model, 30, 42), 42)
        self.assertEqual(father_age(model | {"partner": 0}, 30, 42), 30)

        def effect(age: float, year: int = 2024, **changes: float) -> float:
            # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
            return timing(model | changes, year, age, True, 0)[0]

        self.assertLess(effect(23), effect(31))
        self.assertLess(effect(25), effect(25, 2007))
        self.assertLess(effect(25, extra=2), effect(25))
        self.assertGreater(effect(40), effect(40, urgency=0))
        self.assertLess(effect(42, retirement=-1), effect(42, retirement=1))
        self.assertTrue(timing(model, 2024, 49, True, 0)[1])
        self.assertEqual(timing(model | {"timing": 0}, 2024, 49, True, 0), (0, False))
        self.assertGreater(risk(43), risk(25))
        self.assertGreater(biological_age(model, 38, 38), biological_age(model, 38, 49))
        self.assertEqual(biological_age(model | {"biology": 0}, 45, 50), 1)
        self.assertEqual(len(scenarios()), 14)

    def test_private_limit_and_partner_veto(self) -> None:
        # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
        world = World(
            Config(
                population=2,
                cohorts={1983: 1},
                clock="continuous",
                rates={"conceive": 0.95, "default": 0.95, "termination": 0},
                age_model={},
            )
        )
        p, q = world.people.values()
        p.female, q.female = True, False
        p.partner, q.partner = q.id, p.id
        p.perceived_shift = q.perceived_shift = 0
        p.trying = q.trying = True
        p.menopause = 40
        world.rng = Mock()
        world.rng.random.return_value = 0.0
        world.decide(p, q)
        self.assertIsNone(p.pregnancy)
        self.assertTrue(p.trying)
        p.menopause = 48
        q.born = 1972
        world.decide(p, q)
        self.assertFalse(p.trying)
        self.assertEqual(world.events["default_conceptions"], 1)
        self.assertEqual(world.events["planned_conceptions"], 0)
        # A first conception before menopause can complete after the cutoff.
        p.pregnancy = None
        p.menopause = 41.25
        q.born = p.born
        p.trying = q.trying = True
        world.rng.random.side_effect = [0, 0.9, 0.9, 0.9, 0.9]
        world.decide(p, q)
        pregnancy = p.pregnancy
        assert pregnancy is not None
        self.assertEqual(world.events["planned_conceptions"], 1)
        self.assertEqual(pregnancy.end_at, 2024.75)

    def test_panel(self) -> None:
        # @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
        self.assertIsNone(scenarios()["legacy"])
        self.assertEqual(scenarios()["DPB"], dict(timing=1, partner=1, biology=1))
