import unittest

from nativity.swedish_counts import ages, compare, exposure, ledger


class SwedishCountTests(unittest.TestCase):
    def test_cohort(self) -> None:
        # @spec SPEC-057#REQ-001 @adr ADR-031#DEC-001
        self.assertEqual(exposure({"w19": 10, "w20": 100}, {"w20": 30}, 20), 20)
        row = {f"b{age}": 1 for age in ages}
        row.update(young=3, old=1, unknown=2, total=40)
        self.assertEqual(ledger(row, 41), 1)
        with self.assertRaises(ValueError):
            ledger(row | {"total": 41}, 41)

    def test_decompose(self) -> None:
        # @spec SPEC-057#REQ-002 @adr ADR-031#DEC-002
        # The same number of women, more in the high-rate group.
        a = [(100, 10), (100, 30)]
        b = [(50, 5), (150, 45)]
        change = compare(a, b)
        self.assertAlmostEqual(change["size"], 0)
        self.assertAlmostEqual(change["mix"], 10)
        self.assertAlmostEqual(change["rate"], 0)
        self.assertAlmostEqual(change["fixed_change"], 10)
        change = compare(a, [(200, 20), (200, 20)])
        self.assertAlmostEqual(change["size"], 30)
        self.assertAlmostEqual(change["mix"], 0)
        self.assertAlmostEqual(change["rate"], -30)
        self.assertAlmostEqual(change["fixed_change"], 40)
        with self.assertRaises(ValueError):
            compare(a, b[:1])
