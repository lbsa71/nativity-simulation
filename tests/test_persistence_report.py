import unittest

from nativity.convergence import Row, panel_jobs
from nativity.persistence import analyze, split, summary


class ReplicationTests(unittest.TestCase):
    def test_midpoint(self) -> None:
        # @spec SPEC-056#REQ-002 @adr ADR-030#DEC-002
        self.assertEqual(split(40, 160, 10, 80), (15, 15))
        self.assertEqual(split(10, 80, 40, 160), (-15, -15))
        with self.assertRaises(ValueError):
            split(2, 0, 1, 1)

    def test_report(self) -> None:
        # @spec SPEC-056#REQ-002 @adr ADR-030#DEC-002
        rows: list[Row] = []
        for seed, case in panel_jobs(True):
            for end in range(30, 241, 30):
                n = 2 if case == "high" else 1
                rows.append(
                    dict(
                        seed=seed,
                        case=case,
                        elapsed=end,
                        remaining=int(end < 120),
                        exit_tick=401 if end >= 120 else "",
                        opening=1000,
                        population=1000,
                        births=n * 20,
                        first=n * 10,
                        deaths=n * 20,
                        person_ticks=n * 60000,
                        childless_ticks=n * 5000,
                        entrants=50 if end < 240 else "",
                        mothers=30 if end < 240 else "",
                    )
                )
        result = analyze(rows)
        self.assertEqual(summary(result), dict(births=120, first=120, population=120, cohort=120))
        combined = next(
            r for r in result if r["metric"] == "first" and r["start"] == 180 and r["end"] == 240
        )
        self.assertEqual(combined["gap"], 20)
        self.assertAlmostEqual(combined["exposure"], 20)
        self.assertTrue(combined["dominant"])
        self.assertEqual(sum(r["metric"] == "cohort" for r in result), 7)
        with self.assertRaises(ValueError):
            analyze(rows[:-1])
        rows[-1]["mothers"] = 1
        with self.assertRaises(ValueError):
            analyze(rows)
