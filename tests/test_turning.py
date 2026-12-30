import unittest


class TurningTests(unittest.TestCase):
    def test_components(self) -> None:
        # @spec SPEC-070#REQ-001 @adr ADR-044#DEC-001
        from nativity.turning_data import split

        self.assertEqual(split(100, 10, 200, 20), (10, 0))
        a, b = split(100, 10, 200, 40)
        self.assertAlmostEqual(a, 15)
        self.assertAlmostEqual(b, 15)
        with self.assertRaises(ValueError):
            split(0, 0, 100, 10)

    def test_compensation(self) -> None:
        # @spec SPEC-070#REQ-004 @adr ADR-044#DEC-004
        from nativity.turning_signals import signal

        self.assertEqual(signal("direct", 1990, 29, 2, {}), 0)
        self.assertEqual(signal("direct", 1988, 29, 2, {}), 0.04)
        self.assertEqual(signal("trend_direct", 2023, 29, 2, {"trend": -0.02}), -0.02)
        self.assertEqual(signal("omit_spacing", 1988, 29, 2, {}), 0)
        self.assertEqual(signal("direct_delay", 2024, 29, 2, {}), -0.06)
        self.assertEqual(signal("direct_reverse", 2022, 29, 2, {}), 0.06)

    def test_benefits(self) -> None:
        # @spec SPEC-070#REQ-005 @adr ADR-044#DEC-005
        from nativity.turning_signals import signal

        self.assertAlmostEqual(signal("benefit_now", 1995, 26, 1, {}), -0.03)
        self.assertAlmostEqual(signal("benefit_lag", 1995, 26, 1, {}), 0)
        self.assertAlmostEqual(signal("benefit_lag", 1997, 26, 1, {}), -0.015)
        self.assertAlmostEqual(signal("benefit_now", 1998, 26, 1, {}), 0.015)
        self.assertAlmostEqual(signal("benefit_reverse", 1998, 26, 1, {}), -0.015)

    def test_match(self) -> None:
        # @spec SPEC-070#REQ-006 @adr ADR-044#DEC-006
        from nativity.turning_dates import match, turns

        self.assertEqual(turns({1: 0.0, 2: 2.0, 3: 1.0, 4: 2.0}, 1), {2: "peak", 3: "low"})
        self.assertEqual(turns({1: 0.0, 2: 2.0, 3: 2.0, 4: 2.0}, 1), {})
        self.assertEqual(match([2, 4, 8], [3, 8, 11]), [(2, 3), (4, None), (8, 8), (None, 11)])
        self.assertEqual(match([4], [3, 5]), [(4, 3), (None, 5)])

    def test_channels(self) -> None:
        # @spec SPEC-070#REQ-002 @adr ADR-044#DEC-002
        from nativity.turning_signals import signal

        self.assertEqual(signal("spacing", 1987, 26, 1, {}), 0)
        self.assertEqual(signal("spacing", 1987, 26, 2, {}), 0.04)
        self.assertEqual(signal("spacing", 1990, 26, 2, {}), -0.04)
        self.assertEqual(signal("prevention", 1975, 30, 1, {}), 0)
        self.assertEqual(signal("prevention", 1975, 17, 1, {}), -0.1)
        self.assertEqual(signal("pandemic", 2022, 30, 1, {}), -0.06)
        self.assertEqual(signal("pandemic", 2023, 30, 1, {}), 0.03)

    def test_lag_and_missing(self) -> None:
        # @spec SPEC-070#REQ-002 @adr ADR-044#DEC-002
        from nativity.turning_signals import Macro, factors

        data: Macro = {1991: (1.0, 2.0, 4.0), 1992: (3.0, 2.0, 4.0)}
        self.assertEqual(factors(1993, data)["jobs"], -0.04)
        self.assertEqual(factors(1994, data)["jobs"], 0)
        frozen = factors(1993, data)
        data[1993] = (4.0, 2.0, 4.0)
        self.assertEqual(factors(1993, data), frozen)

    def test_forecast(self) -> None:
        # @spec SPEC-070#REQ-003 @adr ADR-044#DEC-003
        from nativity.turning_panel import forecast

        v = [100.0] * 192
        cells = {(19, 1): 50.0, (28, 2): 50.0}
        self.assertAlmostEqual(forecast(v, v, 110, cells, "age", 1975, {})[0], 110)
        self.assertAlmostEqual(forecast(v, v, 110, cells, "prevention", 1975, {})[0], 104.5)
        v2 = v.copy()
        v2[37] = v2[39] = 200
        self.assertAlmostEqual(forecast(v2, v, 110, cells, "age", 1975, {})[0], 165)
        with self.assertRaises(ValueError):
            forecast(v, v, 110, {}, "age", 1975, {})

    def test_intervention_control(self) -> None:
        # @spec SPEC-070#REQ-002 @adr ADR-044#DEC-002
        from nativity.turning_signals import signal

        for rule, expected in [("all", -0.06), ("reverse", 0.06), ("delay", 0), ("half", -0.03)]:
            self.assertAlmostEqual(signal(rule, 2022, 25, 1, {}), expected)
