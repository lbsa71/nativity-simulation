import unittest
from random import Random


class MaternalTests(unittest.TestCase):
    def test_links(self) -> None:
        # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
        from nativity.flow_events import World
        from nativity.flow_people import Config
        from nativity.maternal_opening import relink

        w = World(Config(population=4, start=2012, cohorts={1980: 1}, clock="continuous"))
        a, b, c, d = w.people.values()
        a.female = b.female = True
        c.female = False
        a.partner = c.id
        c.partner = a.id
        d.born = 2010.3
        d.cohort = 2010
        d.mother = b.id
        b.parity = 1
        relink(w, {a.id: (2005, 2010), b.id: ()}, Random(0))
        self.assertEqual(len(w.people), 4)
        self.assertEqual(d.mother, a.id)
        self.assertEqual(a.parity, 2)
        self.assertEqual(a.last_birth, d.born)
        self.assertEqual(b.parity, 0)
        self.assertEqual(c.parity, 1)

    def test_histories(self) -> None:
        # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
        from nativity.maternal_hfd import generate, quotas

        rates = {(y, y - 1980): [0.0, 0.0, 0.0, 0.0] for y in range(1995, 2014)}
        rates[2001, 21] = [0.5, 0.0, 0.0, 0.0]
        rates[2002, 22] = [0.0, 0.3, 0.0, 0.0]
        rates[2004, 24] = [0.0, 0.25, 0.0, 0.0]
        rates[2012, 32] = [0.5, 0.0, 0.1, 0.0]
        bank, missed = generate(2012, 31, rates, True, 100)
        self.assertEqual(missed, 30)
        self.assertEqual(bank.count((2001, 2004)), 25)
        self.assertEqual(bank.count((2001,)), 25)
        self.assertEqual(bank.count(()), 50)
        self.assertEqual(quotas([50, 25, 25, 0, 0], 4, 0.25), [0, 0, 1, 2])
        self.assertEqual(quotas([0, 2, 0, 0, 0], 2, 0.5), [1, 1])

    def test_register(self) -> None:
        # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
        from nativity.maternal_hfd import register

        data = [
            "PopName,Year,Age,Parity,Population,Day,Month",
            "SWE,2011,32,0,5,31,12",
            "SWE,2011,32,1,4,31,12",
            "SWE,2011,32,5,2,31,12",
            "SWE,2011,32,.,11,31,12",
            "SWE,2012,32,1,10,31,12",
        ]
        self.assertEqual(register(data), {(2012, 32): [5, 4, 0, 0, 2]})
        with self.assertRaises(ValueError):
            register(data + ["SWE,2011,32,1,5,31,12"])

    def test_matching(self) -> None:
        # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
        from nativity.flow_events import World
        from nativity.flow_people import Config
        from nativity.maternal_opening import assign

        w = World(Config(population=4, start=2012, cohorts={1980: 1}, clock="continuous"))
        people = list(w.people.values())
        for person in people:
            person.female = True
        people[2].parity = 1
        people[3].parity = 2
        records: dict[tuple[int, int], list[tuple[int, ...]]] = {
            (31, 1): [(2011,)],
            (31, 2): [(2005, 2010)],
        }
        histories, missing = assign(people, 2012, {31: [2, 1, 1, 0, 0]}, records, Random(9))
        self.assertEqual(missing, 0)
        self.assertEqual([histories[p.id] for p in people], [(), (), (2011,), (2005, 2010)])

    def test_design(self) -> None:
        # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
        from nativity.maternal_panel import design

        jobs = design()
        self.assertEqual(len(set(jobs)), 216)
        self.assertIn((724, "reference", "live", "weighted"), jobs)
        self.assertIn((701, "reference", "free", "uniform"), jobs)

    def test_same_margins(self) -> None:
        # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
        from nativity.maternal_report import check_openings

        rows = [
            dict(start="2012", seed="701", rule=r, phase=p, age="30", parity="1", n="3")
            for r in ("weighted", "uniform")
            for p in ("before", "after")
        ]
        check_openings(rows)
        rows[-1]["parity"] = "2"
        with self.assertRaises(ValueError):
            check_openings(rows)

    def test_pooled(self) -> None:
        # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
        from nativity.maternal_report import pooled

        self.assertAlmostEqual(pooled([(1.0, 10.0), (1.0, 90.0)]), 20.0)
        with self.assertRaises(ValueError):
            pooled([(0.0, 0.0)])

    def test_denominator(self) -> None:
        # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
        from nativity.maternal_report import exposure_error

        self.assertAlmostEqual(exposure_error([2.0, 4.0], 10.0, 40.0), -25.0)
        with self.assertRaises(ValueError):
            exposure_error([3.0], 10.0, 0.0)
