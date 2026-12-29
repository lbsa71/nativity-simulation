import unittest

from nativity.explore import Archive
from nativity.flow import run
from nativity.flow_events import World
from nativity.flow_people import Config


class ClockTests(unittest.TestCase):
    def pair(self) -> World:
        # @spec SPEC-045#REQ-001 @adr ADR-019#DEC-001
        rates = dict.fromkeys(
            [
                "split",
                "immigrate",
                "emigrate",
                "die",
                "move",
                "twins",
                "loss",
                "termination",
                "meet",
            ],
            0.0,
        )
        rates.update(attempt=1.0, conceive=1.0, default=1.0)
        w = World(Config(population=2, cohorts={1994: 1}, ticks=1, clock="continuous", rates=rates))
        a, b = w.people.values()
        a.partner, b.partner = 2, 1
        a.female, b.female = True, False
        a.trying = b.trying = True
        w.record = True
        return w

    def test_exact_birth_and_recovery(self) -> None:
        # @spec SPEC-045#REQ-001 @adr ADR-019#DEC-001
        w = self.pair()
        w.tick()
        self.assertEqual(w.people[3].born, 2024.75)
        self.assertEqual(w.people[1].last_birth, 2024.75)
        self.assertEqual(next(e["at"] for e in w.log if e["event"] == "born"), 2024.75)
        w.people[1].trying = True
        w.tick()
        self.assertEqual(w.people[4].born, 2026.0)
        self.assertEqual(
            next(e["at"] for e in w.log if e["event"] == "planned_conceptions"), 2025.25
        )

    def test_loss_then_resume_within_year(self) -> None:
        # @spec SPEC-045#REQ-001 @adr ADR-019#DEC-001
        w = self.pair()
        w.cfg.rates["loss"] = 1.0
        w.cfg.rates["attempt"] = 0.0
        w.tick()
        self.assertEqual(next(e["at"] for e in w.log if e["event"] == "loss"), 2024.25)
        self.assertGreater(w.events["eligible"], 1)

    def test_reporting_does_not_change_results(self) -> None:
        # @spec SPEC-045#REQ-002 @adr ADR-019#DEC-002
        cfg = Config(population=50, years=5, ticks=12, clock="continuous", family={})
        self.assertEqual(
            run(cfg, observer=Archive(1).observe), run(cfg, observer=Archive(12).observe)
        )
        with self.assertRaises(ValueError):
            Config(clock="typo")
