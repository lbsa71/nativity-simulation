import unittest

from nativity.explore import Archive
from nativity.flow import run
from nativity.flow_events import World
from nativity.flow_people import Config


class WarmupTests(unittest.TestCase):
    def config(self, **kwargs: float) -> Config:
        # @spec SPEC-054#REQ-001 @adr ADR-028#DEC-001
        return Config(
            population=3,
            years=1,
            ticks=4,
            warmup="deaths",
            warmup_limit=1,
            rates=dict(die=0.0, immigrate=0.0, emigrate=0.0) | kwargs,
        )

    def test_strict_boundary(self) -> None:
        # @spec SPEC-054#REQ-001 @adr ADR-028#DEC-001
        cfg = self.config(die=1, immigrate=1)
        w = World(cfg)
        self.assertTrue(all(p.warmup for p in w.people.values()))
        self.assertFalse(w.create(w.time, w.people[1], 2).warmup)
        archive = Archive(3)
        result = run(cfg, observer=archive.observe)
        details = result["warmup"]
        self.assertEqual(
            (details["status"], details["study_tick"], details["deaths"]), ("ready", 1, 3)
        )
        self.assertEqual([r["tick"] for r in result["ticks"]], [2, 3, 4, 5])
        self.assertEqual(result["opening"]["tick"], 1)
        self.assertEqual(result["totals"]["deaths"], 12)
        self.assertEqual(details["totals"]["deaths"], 3)
        # @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
        self.assertEqual([r["tick"] for r in archive.data["frames"]], [0, 1, 3, 5])
        self.assertTrue(archive.people[1]["warmup"])
        self.assertFalse(archive.people[4]["warmup"])
        self.assertEqual(result, run(cfg))

    def test_ledger(self) -> None:
        # @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
        cfg = self.config(die=0.6, immigrate=0.6)
        cfg.population = 50
        result = run(cfg)
        before = result["warmup"]
        self.assertEqual(sum(r["deaths"] for r in before["ticks"]), before["totals"]["deaths"])
        self.assertEqual(before["ticks"][-1]["founders"]["remaining"], before["remaining"])

    def test_unobserved(self) -> None:
        # @spec SPEC-054#REQ-001 @adr ADR-028#DEC-001
        cfg = self.config(emigrate=1, immigrate=1)
        strict = run(cfg)
        self.assertEqual(strict["warmup"]["status"], "unverified")
        self.assertEqual(strict["warmup"]["emigrated"], 3)
        self.assertEqual(strict["ticks"], [])
        cfg.warmup = "residents"
        resident = run(cfg)
        self.assertEqual(resident["warmup"]["study_tick"], 1)
        self.assertEqual(resident["warmup"]["deaths"], 0)
        self.assertEqual(run(self.config(die=1))["warmup"]["status"], "extinct")
        limited = run(self.config())
        self.assertEqual(limited["warmup"]["status"], "limit")
        self.assertEqual(limited["warmup"]["remaining"], 3)
        self.assertEqual(limited["cohorts"], [])
        with self.assertRaises(ValueError):
            Config(warmup="deaths", warmup_limit=0)
        with self.assertRaises(ValueError):
            Config(warmup="residents", opening="SE2012", start=2012, migration="given", family={})
