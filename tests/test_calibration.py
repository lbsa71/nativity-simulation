import unittest

from nativity.calibration import CANDIDATES, TEST, TRAIN, assess, choose, settings, targets
from nativity.flow_people import Config


class CalibrationTests(unittest.TestCase):
    def test_isolation(self) -> None:
        # @spec SPEC-048#REQ-001 @adr ADR-022#DEC-001
        self.assertEqual(len(CANDIDATES), 7)
        self.assertFalse(set(TRAIN) & set(TEST))
        self.assertEqual(len(TEST), 48)
        self.assertEqual(settings("original", 101, 1).opening_shift, 0)
        self.assertEqual(settings("lag-0.8", 101, 1).attempt_scale, 0.8)
        with self.assertRaises(ValueError):
            Config(opening_shift=2)
        with self.assertRaises(ValueError):
            Config(attempt_scale=-1)
        data = [dict(case=k, seed=s, year=2024, **targets(2024)) for k in CANDIDATES for s in TRAIN]
        self.assertEqual(choose(data)[0], "original")
        for r in data:
            if r["case"] == "original":
                r["born"] = 0
        self.assertNotEqual(choose(data)[0], "original")
        data[0]["year"] = 2025
        with self.assertRaises(ValueError):
            choose(data)
        with self.assertRaises(ValueError):
            choose(data[1:])

    def test_uncertainty_is_not_permission(self) -> None:
        # @spec SPEC-048#REQ-002 @adr ADR-022#DEC-002
        self.assertEqual(assess([95.0, 95.0], 100.0, 0.05)["status"], "pass")
        self.assertEqual(assess([80.0, 120.0], 100.0, 0.05)["status"], "uncertain")
        self.assertEqual(assess([106.0, 106.0], 100.0, 0.05)["status"], "miss")
        with self.assertRaises(ValueError):
            assess([100.0], 100.0, 0.05)
