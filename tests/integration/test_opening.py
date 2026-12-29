import unittest

from nativity.flow_events import World
from nativity.flow_people import Config
from nativity.sweden import load


class SwedenTests(unittest.TestCase):
    def test_scoped_opening(self) -> None:
        # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
        rows = load()
        self.assertEqual(sum(r["population"] for r in rows), 10551707)
        self.assertEqual(len(rows), 202)
        w = World(Config(population=10000, opening="SE2024", family={}, clock="continuous"))
        self.assertEqual(len(w.people), 10000)
        self.assertGreater(sum(p.pregnancy is not None for p in w.people.values()), 20)
        children = [p for p in w.people.values() if w.time - p.born < 18]
        self.assertGreater(len(children), 1800)
        self.assertGreater(sum(bool(p.mother or p.father) for p in children), len(children) * 0.98)
        for p in w.people.values():
            if p.partner:
                q = w.people[p.partner]
                self.assertEqual(q.partner, p.id)
                self.assertEqual(p.zone, q.zone)
                self.assertNotEqual(p.female, q.female)
                self.assertEqual(p.married, q.married)
            for i in [p.mother, p.father]:
                if i:
                    a = w.people[i]
                    self.assertLess(i, p.id)
                    self.assertGreaterEqual(p.born - a.born, 16)
                    self.assertGreaterEqual(a.parity, 1)
        self.assertFalse(w.events)
        self.assertGreater(sum(p.female and p.trying for p in w.people.values()), 0)
        mothers = [
            p for p in w.people.values() if p.female and 25 <= w.time - p.born < 35 and p.parity
        ]
        self.assertGreater(sum(p.parity == 1 for p in mothers), 0.2 * len(mothers))
        for p in w.people.values():
            if p.trying:
                self.assertIsNone(p.pregnancy)
                self.assertTrue(w.people[p.partner].trying)

    def test_ledger(self) -> None:
        # @spec SPEC-046#REQ-002 @adr ADR-020#DEC-002
        w = World(Config(population=2500, opening="SE2024", family={}, ticks=4, clock="continuous"))
        pending = sum(bool(p.pregnancy) for p in w.people.values())
        for _ in range(4):
            w.tick()
            pending += sum(v for k, v in w.events.items() if k.endswith("_conceptions"))
            pending -= sum(
                w.events[k] for k in ("deliveries", "termination", "loss", "pregnancy_exit")
            )
            self.assertEqual(pending, sum(bool(p.pregnancy) for p in w.people.values()))
        with self.assertRaises(ValueError):
            Config(start=2019, opening="SE2024", family={}, cohorts={1990: 1})
