import unittest

from nativity.tempo import center, pace, shifted


class TempoTests(unittest.TestCase):
    def test_move(self) -> None:
        # @spec SPEC-060#REQ-001 @adr ADR-034#DEC-001
        self.assertEqual(center({20: 1.0, 24: 3.0}), 23)
        sample = {25: 1.0, 26: 2.0}
        self.assertEqual(shifted(sample, 26, 0.25), 1.75)
        self.assertEqual(shifted(sample, 25, -0.5), 1.5)
        self.assertEqual(shifted(sample, 25, 1), 0)
        self.assertEqual(shifted(sample, 27, 1), 2)

    def test_speed(self) -> None:
        # @spec SPEC-060#REQ-002 @adr ADR-034#DEC-002
        self.assertEqual(pace(0.1, 0.1), 1)
        self.assertAlmostEqual(pace(0, 0.15), 0.85)
        self.assertGreater(pace(0.1, 0), 1)
        with self.assertRaises(ValueError):
            pace(1, 0.2)
