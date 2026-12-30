"""Synthetic controls for pandemic timing and workplace exposure."""

import unittest

from nativity.pandemic import Move, shift, transfer
from nativity.pandemic_panel import ARMS, paired
from nativity.pandemic_work import monthly, workplace
from nativity.sibling_risk import AGES, Schedule, family_year


class PandemicTests(unittest.TestCase):
    def test_conservation(self) -> None:
        # @spec SPEC-076#REQ-001 @adr ADR-050#DEC-001
        for p, q in ((0.2, 0.3), (0.1, 0.0), (0.9, 0.7)):
            for s in (0.0, 0.15, 1.0):
                a, b = transfer(p, q, s)
                self.assertAlmostEqual(a + (1 - a) * b, p + (1 - p) * q)
                self.assertAlmostEqual(a - p, (1 - p) * s * q)
        with self.assertRaises(ValueError):
            transfer(0.2, 0.3, -1)

    def test_same_cohort(self) -> None:
        # @spec SPEC-076#REQ-001 @adr ADR-050#DEC-001
        rates = {(a, k): 0.05 for a in range(19, 46) for k in range(5)}
        rates[31, 1] = 0.1
        plan = Schedule({}, rates, 0, "conditional")
        early = shift(plan, plan, 2021, Move())
        late = shift(plan, plan, 2022, Move())
        p, q = transfer(0.15, 0.30, 0.15)
        assert early.spacing and late.spacing
        self.assertAlmostEqual(early.spacing[30, 1][1] * 0.05, p)
        self.assertAlmostEqual(late.spacing[31, 1][2] * 0.1, q)
        self.assertEqual(late.spacing[31, 1][1], 3)
        self.assertNotIn((30, 2), early.spacing)
        self.assertIsNone(shift(plan, plan, 2022, Move(pulse=True)).spacing)
        self.assertIsNone(shift(plan, plan, 2019, Move()).spacing)
        dec = shift(plan, plan, 2020, Move())
        assert dec.spacing
        self.assertAlmostEqual(dec.spacing[30, 1][1] * 0.05 - 0.15, (p - 0.15) / 12)
        # @spec SPEC-076#REQ-001 @adr ADR-050#DEC-001
        families = {
            a - 1: [[0.0], [0.0, 20000.0, 0.0, 0.0, 0.0, 0.0, 0.0], *[[0.0] * 7 for _ in range(3)]]
            for a in AGES
        }

        def exact(n: int, prob: float) -> int:
            return round(n * prob)

        cells, _ = family_year(early, families, [20000.0] * 201, exact, exact, 1.0)
        self.assertEqual(cells[30, 2], round(20000 * p))

    def test_work(self) -> None:
        # @spec SPEC-076#REQ-002 @adr ADR-050#DEC-002
        series = (40.0,) * 9 + (20.0,) * 8
        self.assertEqual(workplace(series, 2021), 1)
        self.assertAlmostEqual(workplace(series, 2022), 0.95)
        self.assertAlmostEqual(workplace(series, 2023), 1 - 0.1 * 2 / 12)
        self.assertAlmostEqual(workplace(series, 2022, lag=12), 0.975)
        self.assertEqual(workplace((40.0,) * 17, 2022), 1)
        for bad in (series[:-1], (*series[:-1], 102.0)):
            with self.assertRaises(ValueError):
                workplace(bad, 2022)

    def test_months(self) -> None:
        # @spec SPEC-076#REQ-002 @adr ADR-050#DEC-002
        data: dict[tuple[str, ...], float] = {
            (sex, f"{m:02}", "000000NG", str(y)): 1.0
            for sex in "12"
            for m in range(1, 13)
            for y in range(2019, 2025)
        }
        self.assertEqual(sum(r["born"] for r in monthly(data)), 144)
        data.popitem()
        with self.assertRaises(ValueError):
            monthly(data)

    def test_cross(self) -> None:
        # @spec SPEC-076#REQ-003 @adr ADR-050#DEC-003
        from dataclasses import replace

        self.assertEqual(ARMS["half_work"], replace(ARMS["both"], move=ARMS["half"].move))

    def test_matched(self) -> None:
        # @spec SPEC-076#REQ-003 @adr ADR-050#DEC-003
        data = {
            m: {
                ("second", str(y)): [100.0 + n * (y - 2020), 200.0 + n * (y - 2020)]
                for y in range(2020, 2025)
            }
            for m, n in (("RIHM", 0), ("move", 1), ("work", 2), ("both", 4))
        }
        rows = {(r["model"], r["period"]): r for r in paired(data)}
        self.assertEqual(rows["interaction", "2022"]["change"], 2)
        self.assertEqual(rows["both", "drop"]["change"], -4)
        self.assertEqual(rows["move", "total"]["change"], 10)
        self.assertEqual(rows["work", "total"]["se"], 0)
