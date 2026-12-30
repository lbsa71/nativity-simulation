import unittest
from unittest.mock import Mock, patch


class WaitingTests(unittest.TestCase):
    def test_intervals(self) -> None:
        # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
        from nativity.waiting_response import Waiting

        w = Waiting()
        w.add(0.2, 1)
        self.assertFalse(w.due())
        w.add(0, 0.25)
        self.assertTrue(w.due())
        self.assertTrue(w.review(2014, 0.5, 0.2))
        self.assertAlmostEqual(w.elapsed, 0.05)
        self.assertTrue(w.paused(2014.49))
        self.assertFalse(w.paused(2014.5))
        self.assertAlmostEqual(w.risk(0.1, 2014.75, 2), 0.19)
        self.assertLess(w.risk(0.1, 2014.75, 0.5), 0.1)
        self.assertEqual(w.risk(0.1, 2015, 2), 0.1)
        w.add(0, 0.95)
        self.assertFalse(w.review(2016, 0.5, 0.6))
        self.assertFalse(w.due())

    def test_parameters(self) -> None:
        # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
        from nativity.flow_people import Config

        self.assertIsNone(Config().waiting_response)
        invalid: tuple[dict[str, float], ...] = (
            {"pause": 1.1},
            {"split": -1.0},
            {"x": 1.0},
            {"split": True},
        )
        for setting in invalid:
            with self.assertRaises(ValueError):
                Config(waiting_response=setting)

    def test_joint_pause_and_reset(self) -> None:
        # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
        from nativity.flow_events import World
        from nativity.flow_people import Config, Person
        from nativity.waiting_response import Waiting

        w = object.__new__(World)
        w.cfg = Config(waiting_response={"pause": 1.0})
        p, q = (Person(i, 1994, i == 1, "city", 0.5, {}, {}, 1994) for i in (1, 2))
        p.partner, q.partner = 2, 1
        p.trying = q.trying = True
        p.waiting = Waiting(elapsed=1)
        w.people = {1: p, 2: q}
        w.time, w.index = 2024.0, 1
        w.event = Mock()  # type: ignore[method-assign]
        with patch("nativity.flow_events.Random") as rng:
            rng.return_value.random.return_value = 0.6
            w.review_waits()
        self.assertFalse(p.trying or q.trying)
        self.assertEqual(p.plan, "open")
        self.assertTrue(p.waiting.paused(2024))
        w.disconnect(q)
        self.assertIsNone(p.waiting)

    def test_pause_resume_and_conception(self) -> None:
        # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
        from collections import Counter

        from nativity.flow_events import World
        from nativity.flow_people import Config, Person
        from nativity.waiting_response import Waiting

        w = object.__new__(World)
        w.cfg = Config(waiting_response={"pause": 0.5}, ticks=4, clock="continuous")
        w.cfg.rates.update(attempt=1, conceive=0, default=0)
        w.events = Counter()
        w.readiness = Mock(return_value=1)  # type: ignore[method-assign]
        w.event = Mock()  # type: ignore[method-assign]
        w.time, w.index, w.dt = 2024.0, 1, 0.25
        w.rng = Mock()
        w.rng.random.return_value = 0.5
        p, q = (Person(i, 1994, i == 1, "city", 0.5, {}, {}, 1994) for i in (1, 2))
        p.birth = {"K": 0.5, "H": 0.5, "B": 0.5}
        p.partner, q.partner = 2, 1
        p.waiting = Waiting(pause_until=2024.5, restarting=True)
        w.decide(p, q)
        self.assertFalse(p.trying)
        self.assertEqual(p.waiting.elapsed, 0)
        w.time = 2024.5
        w.decide(p, q, resume=0.1)
        self.assertTrue(p.trying and q.trying)
        self.assertFalse(p.waiting.restarting)
        self.assertAlmostEqual(p.waiting.elapsed, 0.15)
        w.cfg.rates.update(conceive=1)
        w.time = 2024.75
        w.decide(p, q)
        self.assertIsNotNone(p.pregnancy)
        self.assertIsNone(p.waiting)

    def test_panel(self) -> None:
        # @spec SPEC-068#REQ-002 @adr ADR-042#DEC-002
        from nativity.waiting_panel import design

        self.assertEqual(len(set(design())), 576)

    def test_summary(self) -> None:
        # @spec SPEC-068#REQ-002 @adr ADR-042#DEC-002
        from nativity.waiting_report import summarize

        rows = [
            dict(
                prior="1",
                rule="pair",
                mode="live",
                arm="reference",
                seed="701",
                wait_review=3,
                wait_exposed=8,
                wait_pause=0,
                wait_restart=0,
                wait_split=1,
            )
        ]
        with self.assertRaises(ValueError):
            summarize(rows)

    def test_same_coordinates(self) -> None:
        # @spec SPEC-068#REQ-003 @adr ADR-042#DEC-003
        from nativity.inheritance import stats

        summary = stats([((0.2, 0.3), (0.2, 0.3))] * 2)
        self.assertEqual(summary["distance"], 0)
        self.assertEqual(summary["compatibility"], 1)
        self.assertEqual(summary["distinct"], 1)

    def test_weights_and_inheritance(self) -> None:
        # @spec SPEC-068#REQ-003 @adr ADR-042#DEC-003
        from nativity.inheritance import child, weight

        a, b = (0.0, 0.7), (0.3, 0.3)
        self.assertEqual(child(a, b), (0.0, 0.3))
        self.assertAlmostEqual(weight(a, b, -1), 2 / 3)
        self.assertAlmostEqual(weight(b, a, 1), 1.5)
        self.assertEqual(weight(a, a, -1), 1)
        self.assertEqual(weight(a, b, 0), 1)
