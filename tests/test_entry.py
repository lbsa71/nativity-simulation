import unittest


class FirstEntry(unittest.TestCase):
    def test_sales_channel_and_purchase_year(self) -> None:
        # @spec SPEC-073#REQ-007 @adr ADR-047#DEC-007
        from nativity.entry_sales import drag, loss

        prices = {y: 100.0 for y in range(2016, 2024)}
        prices[2022] = 110.0
        self.assertAlmostEqual(loss(prices, 2023, 1), 1 / 3)
        self.assertEqual(loss(prices, 2023, 5), 0)
        row = dict(days=30, previous=20, sales=80, normal=100, recent=1 / 3, older=0)
        for channel, expected in (
            ("delay", 10 / 365),
            ("volume", 0.2),
            ("partial", 0.05),
            ("recent", 0.2 / 3),
            ("older", 0),
        ):
            self.assertAlmostEqual(drag(channel, row), expected)
        self.assertEqual(drag("volume", dict(row, sales=110)), 0)
        self.assertEqual(drag("delay", dict(row, previous=30)), 0)

    def test_sales_lag_and_tenure(self) -> None:
        # @spec SPEC-073#REQ-007 @adr ADR-047#DEC-007
        from nativity.entry_sales import modifiers

        rows = [
            dict(year=y, age=a, tenure=k, share=s, sales=n, normal=100)
            for y in (2022, 2023)
            for a in range(20, 45)
            for k, s, n in (("house", 0.1, 80), ("flat", 0.4, 90))
        ]
        values = modifiers("volume", rows)
        self.assertAlmostEqual(values[2024, 30], 0.94)
        self.assertNotIn((2022, 30), values)
        self.assertNotIn((2023, 20), values)
        with self.assertRaises(ValueError):
            modifiers("volume", rows[:-1])
        with self.assertRaises(ValueError):
            modifiers("volume", rows + rows[:1])

    def test_finance_is_lagged_and_constant_rates_cancel(self) -> None:
        # @spec SPEC-073#REQ-006 @adr ADR-047#DEC-006
        from nativity.entry_context import lagged
        from nativity.entry_finance import adjusted, annual, payment

        self.assertAlmostEqual(payment(0), 1 / 360)
        self.assertGreater(payment(5), payment(2))
        source = {(y, 29): (0.4, 0.8, 0.5, 0.7) for y in range(2011, 2017)}
        rates = {y: 2.0 if y < 2016 else 5.0 for y in range(2011, 2017)}
        context = adjusted(source, rates)
        self.assertEqual(lagged(context, 2016, 30), (1.0, 1.0, 1.0, 1.0))
        self.assertLess(lagged(context, 2017, 30)[2], 1)
        with self.assertRaises(ValueError):
            annual({(2011, 1): 1.0})

    def test_same_age_cross_sections(self) -> None:
        # @spec SPEC-073#REQ-005 @adr ADR-047#DEC-005
        from nativity.entry_observed import profile

        source = {(2015, a): (0.3, 0.8, 1.0, 0.5) for a in range(25, 30)}
        source.update({(2023, a): (0.4, 0.7, 0.75, 0.6) for a in range(25, 30)})
        rates = {(2024, a): (a - 20) * 0.01 for a in range(25, 30)}
        out = profile(source, rates, 2024, 25)
        self.assertAlmostEqual(out["first_per_1000"], 70)
        self.assertAlmostEqual(out["power_index"], 75)
        self.assertAlmostEqual(out["couple_proxy_pct"], 40)
        self.assertAlmostEqual(out["all_couples_pct"], 60)

    def test_household_status(self) -> None:
        # @spec SPEC-073#REQ-001 @adr ADR-047#DEC-001
        from nativity.entry_context import household

        cells = {
            ("SMUB", "Bsamm"): 3,
            ("SMUB", "Bgift"): 1,
            ("ESUB", "Bensm"): 1,
            ("SBMB25", "Bgift"): 2,
            ("SBMB25", "BBarn"): 5,
            ("SAKNAS", "Bovri"): 1,
        }
        self.assertEqual(household(cells), (4, 10, 6, 12, 1))
        with self.assertRaises(ValueError):
            household({("SAKNAS", "Bovri"): 3})

    def test_age_lag_and_neutral_tails(self) -> None:
        # @spec SPEC-073#REQ-001 @adr ADR-047#DEC-001
        from nativity.entry_context import lagged

        source = {(y, 23): (0.5, 0.6, 0.9, 1.0) for y in range(2011, 2015)}
        source[2015, 23] = (0.4, 0.9, 0.72, 1.0)
        source[2016, 23] = (0.7, 0.9, 0.72, 1.0)
        out = lagged(source, 2016, 24)
        self.assertAlmostEqual(out[0], 0.8)
        self.assertAlmostEqual(out[1], 1.5)
        self.assertAlmostEqual(out[2], 0.8)
        self.assertEqual(lagged(source, 2016, 20), (1.0,) * 4)
        with self.assertRaises(ValueError):
            lagged(source, 2016, 25)

    def test_duplicated_input_and_gaps(self) -> None:
        # @spec SPEC-073#REQ-001 @adr ADR-047#DEC-001
        from nativity.entry_context import parse

        row = dict(
            year=2011,
            age=20,
            paired=1,
            eligible=2,
            all_pairs=2,
            known=4,
            employment_f=50,
            employment_m=60,
            income=10,
            price=20,
        )
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            parse([row, row])
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            parse([row])
        with self.assertRaisesRegex(ValueError, "Invalid"):
            parse([dict(row, price=0)])

    def test_delay_interpolates_a_moving_schedule(self) -> None:
        # @spec SPEC-073#REQ-002 @adr ADR-047#DEC-002
        from nativity.entry_rules import delayed

        q = {(a, 0): (a - 18) / 100 for a in range(19, 46)}
        self.assertEqual(delayed(q, 30, 2023, 0), 0.12)
        self.assertAlmostEqual(delayed(q, 30, 2023, 0.05), 0.115 * 0.95)
        self.assertAlmostEqual(delayed(q, 30, 2023, 0.05, False), 0.115)
        self.assertAlmostEqual(delayed(q, 12, 2023, 0.05), 0.0095)
        with self.assertRaises(ValueError):
            delayed(q, 30, 2023, 1)

    def test_joint_channels_and_absence_of_postponement(self) -> None:
        # @spec SPEC-073#REQ-002 @adr ADR-047#DEC-002
        from nativity.entry_rules import risk

        q = {(a, 0): 0.1 for a in range(19, 46)}
        f = (0.8, 1.1, 0.64, 0.9)
        self.assertEqual(risk("base", q, 26, 2024, f, 0.05, 1), 0.1)
        self.assertAlmostEqual(risk("PEH", q, 26, 2024, f, 0.05, 1), 0.1 * 0.8 * 1.1 * 0.8)
        self.assertAlmostEqual(risk("PEHD", q, 26, 2024, f, 0.05, 1), 0.1 * 0.8 * 1.1 * 0.8 * 0.95)
        self.assertAlmostEqual(risk("trend", q, 26, 2023, f, 0.05, 0.8), 0.064)
        with self.assertRaises(ValueError):
            risk("P", q, 26, 2024, (12.0, 1.0, 1.0, 1.0), 0.05, 1)

    def test_first_rate_only_affects_childless(self) -> None:
        # @spec SPEC-073#REQ-002 @adr ADR-047#DEC-002
        from nativity.sibling_risk import Schedule, family_year

        pools = [[20.0], [80.0] + [0.0] * 6] + [[0.0] * 7 for _ in range(3)]
        groups = {a: pools for a in range(11, 55)}
        rates = {(a, k): 0.1 for a in range(19, 46) for k in range(5)}
        plan = Schedule(groups, rates, 0, "conditional")

        def draw(n: int, p: float) -> int:
            # @spec SPEC-073#REQ-002 @adr ADR-047#DEC-002
            return round(n * p)

        births, end = family_year(
            plan, groups, [100.0] * 192, draw, draw, 1.0, entry={a: 0.5 for a in range(12, 56)}
        )
        self.assertEqual(births[30, 1], 10)
        self.assertEqual(births[30, 2], 8)
        self.assertEqual(end[30][0], [10])

    def test_interactions_and_exclusion(self) -> None:
        # @spec SPEC-073#REQ-003 @adr ADR-047#DEC-003
        from nativity.entry_effects import contrasts, factorial

        scenarios = {s: 100.0 - sum(c in s for c in "PEHD") for s in factorial()}
        self.assertEqual(len(scenarios), 16)
        self.assertEqual(contrasts(scenarios)["extra"], 0)
        for key in scenarios:
            if "P" in key and "H" in key:
                scenarios[key] -= 3
        effects = contrasts(scenarios)
        self.assertEqual(effects["extra"], -3)
        self.assertEqual(effects["pair_PH"], -3)
        self.assertEqual(effects["add_H_last"], -4)
        self.assertEqual(effects["joint"], -7)

    def test_scoring_age_convention(self) -> None:
        # @spec SPEC-073#REQ-004 @adr ADR-047#DEC-004
        from nativity.entry_panel import summarize

        counts = {(a, 1): float(a) for a in range(12, 56)}
        result = summarize(counts, {a: 0.6 for a in range(12, 56)})
        self.assertEqual(result[20][0], 115)
        self.assertAlmostEqual(result[20][1], 0.6)
        self.assertEqual(sum(r[0] for r in result.values()), sum(counts.values()))
