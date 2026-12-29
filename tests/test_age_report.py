import unittest

from nativity.age_panel import scenarios
from nativity.age_report import attribution, check, contrast, fit, interval


class AgeReportTests(unittest.TestCase):
    def test_interaction(self) -> None:
        # @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
        arms = {name: 5.0 for name in scenarios()}
        for name in ("D", "DP", "DB", "DPB"):
            arms[name] += 6
        arms["DP"] += 4
        arms["DPB"] += 4
        arms["DPB"] += 3
        result = attribution(arms)
        self.assertAlmostEqual(result["D"], 9)
        self.assertAlmostEqual(result["P"], 3)
        self.assertAlmostEqual(result["B"], 1)
        self.assertAlmostEqual(result["extra"], 13)
        self.assertAlmostEqual(result["interaction"], 7)
        self.assertEqual(interval([0, 2]), (1, 2))
        self.assertEqual(fit(100, 5, 100, 5), "pass")
        self.assertEqual(fit(120, 1, 100, 5), "miss")
        self.assertEqual(fit(101, 6, 100, 5), "uncertain")
        self.assertEqual(contrast([100, 90], [80, 70]), 20)
        with self.assertRaises(ValueError):
            check([])
        with self.assertRaises(ValueError):
            attribution({"none": 0.0})
