import unittest

from nativity.flow_events import World
from nativity.flow_people import Config


class StoppingTests(unittest.TestCase):
    def pair(self, **settings: float) -> World:
        # @spec SPEC-047#REQ-001 @adr ADR-021#DEC-001
        cfg = Config(
            population=2,
            cohorts={1994: 1},
            family={},
            clock="continuous",
            rates={"default": 0.0, "loss": 0.0, "termination": 0.0, "twins": 0.0},
            stopping={"stop0": 0.0, "pause": 0.0, "reopen": 0.0, "sensitivity": 0.0} | settings,
        )
        w = World(cfg)
        a, b = w.people.values()
        a.partner, b.partner = 2, 1
        a.female, b.female = True, False
        a.trying = b.trying = True
        w.record = True
        w.index = 1
        return w

    def test_one_person_can_stop_without_erasing_wish_or_default(self) -> None:
        # @spec SPEC-047#REQ-001 @adr ADR-021#DEC-001
        w = self.pair(stop2=1)
        p, q = w.people.values()
        q.parity = 2
        old = q.wish.copy()
        w.review(q)
        self.assertEqual(q.plan, "stop")
        w.decide(p, q)
        self.assertFalse(p.trying or q.trying or p.intention)
        self.assertEqual(old, q.wish)
        w.review(q)
        self.assertEqual(w.events["plan_stop"], 1)
        w.cfg.rates["default"] = 1
        w.decide(p, q)
        assert p.pregnancy
        self.assertEqual(p.pregnancy.route, "default")

    def test_pause_and_reconsideration(self) -> None:
        # @spec SPEC-047#REQ-001 @adr ADR-021#DEC-001
        for settings in (dict(pause=1.0), dict(stop0=1.0, reopen=1.0)):
            w = self.pair(**settings)
            p = w.people[1]
            w.review(p)
            self.assertNotEqual(p.plan, "open")
            w.time += 2
            w.review(p)
            self.assertEqual(p.plan, "open")
            self.assertEqual(w.events["plan_resume"], 1)

    def test_new_parity_and_solo(self) -> None:
        # @spec SPEC-047#REQ-001 @adr ADR-021#DEC-001
        w = self.pair(stop1=1)
        p, q = w.people.values()
        w.conceive(p, q, "planned", 0.0)
        assert p.pregnancy
        w.time += 0.75
        w.resolve(p, p.pregnancy)
        self.assertEqual((p.plan, q.plan), ("stop", "stop"))
        w.disconnect(p)
        w.time += 1
        assert w.cfg.family
        w.cfg.family["solo"] = 1.0
        w.solo_treatments()
        self.assertEqual(w.events["ivf_starts"] + w.events["iui_starts"], 0)
        self.assertEqual(w.events["born"], 1)
        with self.assertRaises(ValueError):
            Config(stopping={"stop1": 1.01})
