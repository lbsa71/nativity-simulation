import unittest

from nativity.flow_events import World
from nativity.flow_people import Config
from nativity.sweden import load


class SwedenTests(unittest.TestCase):
    def test_restarts(self) -> None:
        # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
        for y, n in [(2016, 9851017), (2020, 10327589)]:
            self.assertEqual(sum(r["population"] for r in load(y)), n)

    def test_variants(self) -> None:
        # @spec SPEC-055#REQ-001 @adr ADR-029#DEC-001
        def start(case: str) -> World:
            # @spec SPEC-055#REQ-001 @adr ADR-029#DEC-001
            return World(
                Config(
                    population=500,
                    opening="SE2024",
                    family={},
                    opening_variant=case,
                    seed=501,
                    clock="continuous",
                    warmup="deaths",
                )
            )

        ref = start("base")
        for case in ("young", "old", "rich", "poor", "high", "low"):
            w = start(case)
            self.assertEqual(len(w.people), 500)
            if case in ("young", "old"):
                self.assertGreater(
                    sum(
                        (18 <= w.time - p.born < 35 if case == "young" else w.time - p.born >= 65)
                        for p in w.people.values()
                    ),
                    150,
                )
                continue
            for i, p in w.people.items():
                a = ref.people[i]
                self.assertEqual(
                    (a.born, a.mother, a.partner, a.pregnancy, a.parity),
                    (p.born, p.mother, p.partner, p.pregnancy, p.parity),
                )
                if w.time - p.born >= 18:
                    if case in ("poor", "rich"):
                        self.assertEqual(p.savings, 0 if case == "poor" else 600000)
                    else:
                        self.assertEqual(p.wish["F"], 0.05 if case == "low" else 0.95)
                else:
                    self.assertEqual(p.wish, a.wish)
                    self.assertEqual(p.savings, a.savings)

    def test_adult_kin(self) -> None:
        # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
        from collections import defaultdict

        for year in (2012, 2024):
            cfg = Config(start=year, opening=f"SE{year}", family={}, seed=401, population=5000)
            old = World(
                Config(
                    start=year,
                    opening=f"SE{year}",
                    family={},
                    seed=401,
                    population=5000,
                    ancestry=False,
                )
            )
            w = World(cfg)
            children: dict[int, list[float]] = defaultdict(list)
            links = 0
            self.assertEqual(len(w.people), 5000)
            self.assertFalse(w.events)
            for p in w.people.values():
                before = old.people[p.id]
                self.assertEqual(
                    (p.parity, p.partner, p.zone, p.born, p.pregnancy, p.trying),
                    (
                        before.parity,
                        before.partner,
                        before.zone,
                        before.born,
                        before.pregnancy,
                        before.trying,
                    ),
                )
                if year - p.born < 18:
                    self.assertEqual((p.mother, p.father), (before.mother, before.father))
                elif p.mother or p.father:
                    links += 1
                for pid in (p.mother, p.father):
                    if pid:
                        self.assertLess(pid, p.id)
                        self.assertGreaterEqual(p.born - w.people[pid].born, 16)
                        self.assertEqual(w.people[pid].female, pid == p.mother)
                        children[pid].append(p.born)
                if p.mother and p.father and w.people[p.mother].partner == p.father:
                    self.assertLessEqual(w.people[p.mother].relation_since, p.born)
                    self.assertEqual(
                        w.people[p.mother].relation_since, w.people[p.father].relation_since
                    )
                if p.partner:
                    self.assertFalse(w.related(p, w.people[p.partner]))
            self.assertGreater(links, 1000)
            for pid, dates in children.items():
                self.assertLessEqual(len(dates), w.people[pid].parity)
                dates.sort()
                self.assertTrue(all(b - a >= 1.25 for a, b in zip(dates, dates[1:], strict=False)))
            self.assertEqual(
                sum(map(len, children.values())), sum(e["event"] == "initial_child" for e in w.log)
            )

    def test_histories(self) -> None:
        # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
        from pathlib import Path

        from nativity.backtest import source
        from nativity.explore import Archive, render
        from nativity.migration import OPENING, profiles

        data = source()
        self.assertEqual(len(data), 277)
        self.assertEqual(sum(r["population"] for r in load(2012)), OPENING)
        self.assertEqual(data[2011][0], OPENING)
        # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
        for year in range(2012, 2025):
            for j, k in enumerate(("immigrants", "emigrants"), 3):
                cells = profiles()[year, k]
                self.assertEqual(len(cells), 202)
                self.assertEqual(sum(c[2] for c in cells), data[year][j])
        w = World(
            Config(
                population=500,
                seed=401,
                start=2012,
                opening="SE2012",
                family={},
                ticks=4,
                years=12,
                clock="continuous",
                migration="given",
            )
        )
        archive = Archive(4)
        w.record = True
        archive.observe(w)
        for year in range(2012, 2024):
            a = b = 0
            for _ in range(4):
                w.tick()
                archive.observe(w)
                a += w.events["immigrants"]
                b += w.events["emigrants"]
            self.assertEqual(a, round((data[year][3] or 0) * 500 / OPENING))
            self.assertEqual(b, round((data[year][4] or 0) * 500 / OPENING))
        template = Path(__file__).resolve().parents[2] / "nativity" / "viewer.html"
        html = render(archive.data, template.read_text(encoding="utf-8"))
        self.assertIn("Historiskt sammanhang", html)
        # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
        self.assertIn("Föräldralänkar vid start", html)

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
