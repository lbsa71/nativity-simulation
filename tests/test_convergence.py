import unittest

from nativity.convergence import (
    BLOCK,
    CASES,
    HORIZON,
    SEEDS,
    SIZE,
    TICKS,
    Row,
    contrast,
    measure,
    stable,
)
from nativity.convergence_report import convergence_years, evaluate
from nativity.flow_people import Config


class ConvergenceTests(unittest.TestCase):
    def test_paired_equivalence(self) -> None:
        # @spec SPEC-055#REQ-002 @adr ADR-029#DEC-002
        self.assertEqual(contrast(90, 110, True), -20)
        self.assertEqual(contrast(25, 21, False), 4)
        self.assertEqual(measure([-1, 1] * 8, 5)["status"], "pass")
        self.assertEqual(measure([10, 11] * 8, 5)["status"], "miss")
        self.assertEqual(measure([-24, 24] * 8, 5)["status"], "uncertain")
        self.assertEqual(measure([1, None] * 8, 5)["status"], "missing")
        self.assertIsNone(contrast(0, 0, True))

    def test_persistence(self) -> None:
        # @spec SPEC-055#REQ-002 @adr ADR-029#DEC-002
        self.assertIsNone(stable([True, True, False, True]))
        self.assertEqual(stable([False, True, True]), 30)
        self.assertEqual(stable([True, False, True, True]), 60)
        self.assertIsNone(stable([]))
        self.assertIsNone(stable([True]))
        with self.assertRaises(ValueError):
            Config(opening_variant="young")

    def test_common_calendar(self) -> None:
        # @spec SPEC-055#REQ-002 @adr ADR-029#DEC-002
        panel: list[Row] = []
        for seed in SEEDS:
            for case in CASES:
                exit_tick = (90 * TICKS + 1) if (seed, case) == (501, "old") else 89 * TICKS
                for end in range(BLOCK, HORIZON + 1, BLOCK):
                    done = end * TICKS >= exit_tick
                    panel.append(
                        dict(
                            seed=seed,
                            case=case,
                            elapsed=end,
                            opening=SIZE,
                            population=SIZE,
                            remaining=int(not done),
                            exit_tick=exit_tick if done else "",
                            births=30,
                            first=20,
                            deaths=30,
                            person_ticks=60000,
                            childless_ticks=4000,
                            adult_ticks=21000,
                            partner_ticks=12000,
                            minor_ticks=12000,
                            older_ticks=8000,
                        )
                    )
        scores = evaluate(panel)
        self.assertEqual(len(scores), 504)
        self.assertEqual(convergence_years(scores)["joint"], 120)
        self.assertEqual(next(r for r in scores if r["metric"] == "first")["mean_a"], 20)
        # @spec SPEC-055#REQ-002 @adr ADR-029#DEC-002
        # A stock gap persists even when all later rates agree.
        for r in panel:
            if r["case"] == "young":
                r.update(population=400, opening=400)
                if r["elapsed"] == BLOCK:
                    r.update(opening=SIZE, deaths=130)
        gap = convergence_years(evaluate(panel))
        self.assertIsNone(gap["population"])
        self.assertIsNone(gap["joint"])
        self.assertEqual(gap["flows"], 120)
        panel[-1].update(population=0, deaths=530)
        self.assertFalse(any(r["eligible"] for r in evaluate(panel)))
        panel[-1].update(population=470, deaths=60, childless_ticks=0)
        changed = evaluate(panel)
        self.assertIsNone(convergence_years(changed)["joint"])
        self.assertEqual(convergence_years(changed)["composition"], 120)
        self.assertTrue(any(r["status"] == "missing" for r in changed))
        with self.assertRaises(ValueError):
            evaluate(panel[:-1])
        with self.assertRaises(ValueError):
            evaluate(panel + [panel[0]])
        panel[-1]["opening"] = 499
        with self.assertRaises(ValueError):
            evaluate(panel)
