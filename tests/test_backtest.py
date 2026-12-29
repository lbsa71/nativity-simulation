import unittest

from nativity.backtest import WINDOWS, project


class PeriodTests(unittest.TestCase):
    def test_isolation(self) -> None:
        # @spec SPEC-051#REQ-002 @adr ADR-025#DEC-002
        seen: set[int] = set()
        for first, end in WINDOWS:
            block = set(range(first - 10, end + 1))
            self.assertFalse(seen & block)
            seen.update(block)
        data = {y: (1000, 20, 10, 5, 15) for y in range(1880, 1894)}
        data[1891] = (1200, 55, 50, 45, 10)
        free = project(data, 1891, 1892, "free")
        self.assertEqual(free[1]["population"], 1000)
        given = project(data, 1891, 1892, "given")
        self.assertEqual(given[0]["population"], 1045)
        self.assertEqual(given[0]["born"], 20)
        self.assertAlmostEqual(given[1]["born"], 20.9)

    def test_absence(self) -> None:
        # @spec SPEC-051#REQ-001 @adr ADR-025#DEC-001
        data = {y: (1000, 20, 10, None, None) for y in range(1749, 1762)}
        self.assertIsNone(project(data, 1760, 1761, "free")[0]["population"])
        with self.assertRaises(ValueError):
            project(data, 1760, 1761, "given")
