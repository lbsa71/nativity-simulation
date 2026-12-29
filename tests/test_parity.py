import unittest

from nativity.flow_people import Config
from nativity.parity import bucket, hazard, loss, source_order, update


class ParityTests(unittest.TestCase):
    def test_scoring(self) -> None:
        # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
        from nativity.parity_report import ledger, score

        r = score([[80.0, 120.0], [120.0, 80.0]], [90.0, 110.0])
        self.assertEqual((r["bias"], r["two_se"], r["mae"], r["status"]), (0.0, 0.0, 10.0, "pass"))
        self.assertEqual(score([[90.0], [110.0]], [100.0])["status"], "uncertain")
        self.assertEqual(score([[120.0], [120.0]], [100.0])["status"], "miss")
        row = dict(
            b1=2,
            b2=1,
            b3=2,
            b4plus=1,
            first=2,
            born=6,
            siblings=4,
            opening_siblings=1,
            simulated_siblings=2,
            multiple_siblings=1,
        )
        ledger(row)
        with self.assertRaises(ValueError):
            ledger(dict(row, b2=0))
        with self.assertRaises(ValueError):
            ledger(dict(row, multiple_siblings=0))

    def test_fit_window(self) -> None:
        # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
        from nativity.parity import ORDERS
        from nativity.parity_inputs import check
        from nativity.parity_panel import targets

        rows = [
            dict(year=y, age="TOTAL", **dict.fromkeys(ORDERS, 10 if 2013 <= y <= 2015 else 1000))
            for y in range(2012, 2025)
        ]
        self.assertEqual(targets(rows), [10.0] * 4)
        with self.assertRaises(ValueError):
            targets(rows[2:])
        with self.assertRaises(ValueError):
            check([1, 1, 1, 0, 0, 0])

    def test_scale(self) -> None:
        # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
        self.assertIsNone(Config().parity_hazards)
        with self.assertRaises(ValueError):
            Config(parity_hazards=[0.1])
        with self.assertRaises(ValueError):
            Config(parity_hazards=[1.0, 1.0, 0.0, 1.0])
        self.assertEqual(bucket(7), 3)
        self.assertEqual(hazard(0.5, [1.0, 2.0, 3.0, 4.0], 1), 0.75)
        self.assertEqual(hazard(0.5, None, 1), 0.5)
        self.assertEqual(hazard(0.5, [1.0, 2.0, 3.0, 4.0], 6), 0.9375)
        self.assertEqual(
            update([1.0] * 4, [1.0, 100.0, 1.0, 1.0], [100.0, 1.0, 1.0, 1.0]), [0.15, 6.0, 1.0, 1.0]
        )
        self.assertEqual(loss([10.0] * 4, [10.0] * 4), 0)
        self.assertAlmostEqual(loss([10.0] * 4, [11.0] * 4), 1)

    def test_twin_order(self) -> None:
        # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
        self.assertEqual(source_order(0, 2, False), [(0, "first"), (1, "multiple")])
        self.assertEqual(source_order(2, 2, True), [(2, "simulated"), (3, "simulated")])
        self.assertEqual(source_order(3, 2, False), [(3, "opening"), (3, "opening")])
