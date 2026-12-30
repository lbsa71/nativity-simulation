import unittest

from nativity.backtest import Row


class Pressure(unittest.TestCase):
    def test_external_burden_and_age_weights(self) -> None:
        # @spec SPEC-075#REQ-005 @adr ADR-049#DEC-005
        from nativity.pressure_observed import burden, frequency

        self.assertAlmostEqual(burden(0.20, dict(R=-0.03, H=-0.01, M=0.20, I=-0.10)), 20)
        cells = {(2022, a, 2): 0.10 if a == 25 else 0.05 for a in range(25, 30)}
        self.assertAlmostEqual(frequency(cells, 2022, 2, 25, 30), 60)
        with self.assertRaises(ValueError):
            frequency(cells, 2022, 2, 25, 31)

    def test_outside_housing(self) -> None:
        # @spec SPEC-075#REQ-001 @adr ADR-049#DEC-001
        from nativity.pressure_data import basket

        self.assertEqual(
            basket({"01": 100, "04": 999, "03": 120}, {"01": 3, "04": 40, "03": 1}), 105
        )
        with self.assertRaises(ValueError):
            basket({"01": 100}, {"01": 0})

    def test_complete_months(self) -> None:
        # @spec SPEC-075#REQ-001 @adr ADR-049#DEC-001
        from nativity.pressure_data import calendar

        rows: list[Row] = [
            dict(year=y, month=m, rent=100) for y in range(2019, 2025) for m in range(1, 13)
        ]
        self.assertEqual(len(calendar(rows)), 72)
        for bad in (rows[:-1], rows + rows[:1], [*rows[:-1], dict(rows[-1], rent=-1)]):
            with self.assertRaises(ValueError):
                calendar(bad)

    def test_tenure(self) -> None:
        # @spec SPEC-075#REQ-001 @adr ADR-049#DEC-001
        from nativity.pressure_data import weights

        self.assertEqual(weights([1, 2, 1]), [0.25, 0.5, 0.25])
        with self.assertRaises(ValueError):
            weights([1, 0, 1])

    def test_months_of_decision(self) -> None:
        # @spec SPEC-075#REQ-002 @adr ADR-049#DEC-002
        from nativity.pressure_budget import window

        self.assertEqual(
            window(2022, 9), [(2021, m) for m in range(4, 13)] + [(2022, m) for m in range(1, 4)]
        )
        self.assertEqual(window(2022, 12)[-1], (2021, 12))
        self.assertEqual(window(2022, 0)[0], (2022, 1))

    def test_separate_rent_and_interest(self) -> None:
        # @spec SPEC-075#REQ-002 @adr ADR-049#DEC-002
        from nativity.pressure_budget import changes

        flat = changes(1, 0.20, 0.20, 1.0, 1.1, 1.5, 0.03, 1.0)
        house = changes(3, 0.20, 0.20, 1.0, 1.1, 1.5, 0.03, 1.0)
        self.assertEqual(flat["R"], 0)
        self.assertAlmostEqual(flat["H"], -0.18 * 0.1 - 0.02 * 0.5)
        self.assertAlmostEqual(house["R"], -0.06)
        self.assertAlmostEqual(house["H"], -0.04 * 0.5)
        self.assertEqual(house["I"] + house["M"], 0)

    def test_buffer_loss(self) -> None:
        # @spec SPEC-075#REQ-002 @adr ADR-049#DEC-002
        from nativity.pressure_budget import response

        self.assertEqual(response(0, 0.2), 1)
        self.assertEqual(response(0.1, 0.2), 1)
        self.assertAlmostEqual(response(-0.15, 0.2), 0.5)
        self.assertEqual(response(-0.15, 0.1), 0)
        self.assertEqual(response(-0.2, 0.1, 0.5), 0.5)

    def test_only_siblings_change(self) -> None:
        # @spec SPEC-075#REQ-003 @adr ADR-049#DEC-003
        from nativity.pressure_panel import adjusted, fixed_counts

        rates = {(30, k): 0.10 for k in range(5)}
        new = adjusted(rates, (0.9, 0.8, 0.7))
        self.assertEqual(new[30, 0], rates[30, 0])
        self.assertAlmostEqual(new[30, 1], 0.09)
        self.assertAlmostEqual(new[30, 2], 0.08)
        self.assertAlmostEqual(new[30, 4], 0.07)
        self.assertEqual(fixed_counts([30.1, 39.89]), [30, 40])
        with self.assertRaises(ValueError):
            fixed_counts([30.5, 39.9])

    def test_inputs_never_score(self) -> None:
        # @spec SPEC-075#REQ-003 @adr ADR-049#DEC-003
        from nativity.chance_score import Sample
        from nativity.pressure_panel import outcomes

        s = Sample(
            {"first": [2.0], "born": [6.0], "second": [3.0], "third": [1.0], "later": [0.0]}, []
        )
        self.assertNotIn("first", outcomes(s, True).series)
        self.assertIn("first", outcomes(s, False).series)
        self.assertEqual(outcomes(s, True).series["siblings"], [4.0])
        self.assertEqual(s.series["first"], [2.0])

    def test_matched_effect(self) -> None:
        # @spec SPEC-075#REQ-004 @adr ADR-049#DEC-004
        from nativity.pressure_effects import contrasts, factorial

        values = {k: 100.0 if k == "base" else 100.0 - len(k) for k in factorial()}
        self.assertEqual(len(values), 16)
        self.assertEqual(contrasts(values)["extra"], 0)
        values["RIHM"] -= 3
        self.assertEqual(contrasts(values)["extra"], -3)
        self.assertEqual(contrasts(values)["last_R"], -4)
