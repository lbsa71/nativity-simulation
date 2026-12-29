import unittest


class FirstLockTests(unittest.TestCase):
    def test_exact_input_and_entry(self) -> None:
        # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
        from nativity.age_panel import SEEDS, SIZE, Row
        from nativity.first_report import Data, Sample, estimate
        from nativity.migration import OPENINGS

        source = {y: {20: 40, 21: 60} for y in range(2020, 2025)}
        data: Data = {}
        sample: Sample = {}
        for s in SEEDS:
            for y in source:
                sample[s, y, 20] = {"n": 2, f"b2_{y}": 1}
                for mode in ("free", "live"):
                    data[mode, s, y] = dict(
                        b1=2, b2=2, b3=0, b4plus=0, entry_b2=1, entry_b3=0, entry_b4plus=0
                    )
        support: list[Row] = []
        paths = estimate("restart", data, sample, source, None, support)
        self.assertEqual(len(support), 10)
        for y in source:
            self.assertEqual(paths["exact"][y]["b1"], 100)
            self.assertAlmostEqual(paths["exact"][y]["new"], 50)
            self.assertAlmostEqual(paths["exact"][y]["entry"], OPENINGS[2020] / SIZE)
            self.assertEqual(paths["exact"][y]["entry"], paths["free"][y]["entry"])

    def test_jackknife(self) -> None:
        # @spec SPEC-063#REQ-002 @adr ADR-037#DEC-002
        from nativity.first_report import change, spread

        self.assertAlmostEqual(spread([15.0, 10.0, 5.0]), 2 * (100 / 3) ** 0.5)
        self.assertEqual(spread([5.0, 5.0, 5.0]), 0.0)
        self.assertEqual(change({2016: 50.0, 2024: 40.0}, [2016], [2024]), -10.0)

    def test_weight(self) -> None:
        # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
        from nativity.first_report import cohort

        donors = {20: {"n": 2, "b2_2019": 1}, 30: {"n": 3, "b2_2020": 3}}
        annual, by_age = cohort({20: 10, 30: 90}, donors)
        self.assertEqual(annual["b2_2019"], 20)
        self.assertEqual(by_age["b2_2019"], 5)
        self.assertEqual(by_age["b2_2020"], 90)
        self.assertEqual(annual["b2_2020"], 60)

    def test_schedule(self) -> None:
        # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
        from nativity.first_lock import age_group, schedule

        self.assertEqual(age_group(13), 14)
        self.assertEqual(age_group(53), 50)
        self.assertEqual(schedule({20: 4, 21: 6}, 0.5, 0.8), [20, 20, 21, 21, 21])
        self.assertEqual(schedule({20: 1, 21: 2}, 0.5, 0.25), [20, 21])
        self.assertEqual(schedule({20: 1, 21: 2}, 0.5, 0.75), [21])
        with self.assertRaises(ValueError):
            schedule({20: -1}, 0.5, 0.5)

    def test_trace(self) -> None:
        # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
        from nativity.first_lock import Histories

        t = Histories()
        t.add(1, 2015, 28, 0, 2)
        t.add(1, 2018, 31, 2, 2)
        t.add(2, 2015, 28, 0, 1)
        t.add(3, 2015, 28, 1, 1)
        t.add(3, 2017, 30, 2, 1)
        self.assertEqual(t.cells[2015, 28]["n"], 2)
        self.assertEqual(t.cells[2015, 28]["b2_2015"], 1)
        self.assertEqual(t.cells[2015, 28]["b3_2018"], 1)
        self.assertEqual(t.cells[2015, 28]["b4plus_2018"], 1)
        self.assertEqual(t.existing["b2_2015"], 1)
        self.assertEqual(t.existing["b3_2017"], 1)

    def test_live(self) -> None:
        # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
        from nativity.first_lock import LiveWorld
        from nativity.flow_people import Config

        w = LiveWorld(
            Config(population=10, years=1, clock="continuous", cohorts={1994: 1}, ticks=4),
            {2024: {30: 2}},
            1.0,
        )
        for p in w.people.values():
            p.female = True
        total = 0
        for _ in range(4):
            w.tick()
            total += w.events["first"]
        self.assertEqual(total, 2)
        self.assertEqual(w.actual[2024, 30], 2)

    def test_transfer(self) -> None:
        # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
        from nativity.first_report import allocation

        weights = allocation({19: 10, 20: 15, 21: 3, 22: 4}, {19: 2, 21: 1, 23: 1})
        self.assertEqual(weights, {19: 25, 21: 7, 23: 0})
        with self.assertRaises(ValueError):
            allocation({19: 5}, {})
