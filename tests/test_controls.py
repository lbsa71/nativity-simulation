import unittest

from nativity.cohort_path import Frame


class SwedishControls(unittest.TestCase):
    def test_signed_components_match_ledger(self) -> None:
        # @spec SPEC-072#REQ-003 @adr ADR-046#DEC-003
        from nativity.register_ledger import reconcile

        rows = [[2016, 3, 1, -1, 8, -4, -1]]
        reconcile(rows, {2016: 3})
        for bad in ([], rows * 2, [[2016, 3, 1, 1, 8, -4, -1]], [[2016, 4, 1, -1, 9, -4, -1]]):
            with self.assertRaises(ValueError):
                reconcile(bad, {2016: 3})

    def test_matching_rounds_to_exact_total(self) -> None:
        # @spec SPEC-072#REQ-005 @adr ADR-046#DEC-005
        from nativity.sibling_risk import integer_counts

        self.assertEqual(integer_counts([4.0, 1.0, 5.0], 8), [3, 1, 4])
        self.assertEqual(integer_counts([1.0, 1.0], 1), [1, 0])
        with self.assertRaises(ValueError):
            integer_counts([0.0, 0.0], 1)

    def test_sibling_exposure_and_first_birth_control(self) -> None:
        # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
        from nativity.sibling_risk import Schedule, family_year

        pools = [[50.0], [10.0, 40.0] + [0.0] * 5] + [[0.0] * 7 for _ in range(3)]
        groups = {a: pools for a in range(11, 55)}
        rates = {(a, k): 0.1 for a in range(19, 46) for k in range(5)}
        for rule, expected in (("age", 10), ("parity", 5), ("spacing", 13)):
            schedule = Schedule(groups, rates, 0, rule)

            def draw(n: int, p: float) -> int:
                # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
                return round(n * p)

            births, _ = family_year(schedule, groups, [100.0] * 192, draw, draw, 1)
            self.assertEqual(births[30, 1], 10)
            self.assertEqual(births[30, 2], expected)
            if rule != "age":
                self.assertEqual(births[30, 3], 0)

    def test_comparison_rejects_benchmark_drift(self) -> None:
        # @spec SPEC-072#REQ-004 @adr ADR-046#DEC-004
        from nativity.controls_panel import verify

        verify([{"mean": "1.5"}], [{"mean": 1.5}])
        with self.assertRaises(ValueError):
            verify([{"mean": "1.5"}], [{"mean": 1.6}])
        with self.assertRaises(ValueError):
            verify([{"mean": "1.5"}], [])

    def test_calendar_weights_and_feasible_history(self) -> None:
        # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
        from nativity.sibling_risk import allocation, weights

        self.assertEqual(weights(1, True), [1, 3, 3, 3, 1, 1, 1])
        self.assertEqual(weights(2, True), [1, 1, 3, 3, 3, 3, 1])
        self.assertEqual(weights(4, False), [1] * 7)
        self.assertEqual(allocation([10, 10], [1, 3], 8), [2, 6])
        self.assertEqual(allocation([10, 10], [1, 3], 18), [8, 10])
        self.assertEqual(allocation([10, 10], [1, 3], 21), [10, 10])

    def test_eligible_pools_and_aging(self) -> None:
        # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
        from nativity.sibling_risk import progress, resize

        pools = [[100.0]] + [[10.0] * 7 for _ in range(4)]
        used = [[20.0]] + [[2.0] * 7 for _ in range(4)]
        next_year = progress(pools, used)
        self.assertEqual(next_year[0], [80])
        self.assertEqual(next_year[1], [20, 8, 8, 8, 8, 8, 16])
        self.assertEqual(next_year[2][0], 14)
        self.assertEqual(next_year[4][0], 28)
        self.assertEqual(sum(map(sum, next_year)), 380)
        new = resize(next_year, 396)
        self.assertEqual(sum(map(sum, new)), 396)
        self.assertTrue(all(x >= 0 and x == int(x) for g in new for x in g))
        with self.assertRaises(ValueError):
            progress(pools, [[101.0], *used[1:]])

    def test_mortality_standardization_and_pulse(self) -> None:
        # @spec SPEC-072#REQ-002 @adr ADR-046#DEC-002
        from nativity.mortality_trend import project, slope

        self.assertAlmostEqual(slope([0.2, 0.1], [0.2, 0.05], [1, 2]), (0.3 / 0.4) ** 0.1)
        self.assertAlmostEqual(project(0.1, 0.99, 2020, "crisis"), 0.1 * 0.99**7 * 1.1)
        self.assertAlmostEqual(project(0.1, 0.99, 2021, "crisis"), 0.1 * 0.99**8)
        self.assertAlmostEqual(project(0.1, 0.99, 2018, "placebo"), 0.1 * 0.99**5 * 1.1)
        self.assertAlmostEqual(project(0.1, 0.99, 2020, "level"), 0.1)

    def test_separate_register_account(self) -> None:
        # @spec SPEC-072#REQ-003 @adr ADR-046#DEC-003
        from nativity.register_ledger import residual, split

        z = [0.0] * 192
        start = z.copy()
        start[-4:] = [4, 5, 6, 9]
        actual = z.copy()
        actual[-2:] = [11, 14]
        actual[0] = 8
        delta = residual(start, Frame(actual, [10, 0], [1] + z[1:], z, z))
        self.assertEqual(delta[0], -1)
        self.assertEqual(delta[-2:], [1, 0])
        self.assertEqual(split(3, 10, 5, 2), 5)
        with self.assertRaises(ValueError):
            split(3, 10, 5, 3)

    def test_birth_input_preserves_balance(self) -> None:
        # @spec SPEC-072#REQ-004 @adr ADR-046#DEC-004
        from nativity.chance_path import State, step

        z = [0.0] * 192
        v = [100.0] * 192
        s = State(v, Frame(v, [5, 5], z, z, z), {(25, 1): 10}, z, 0)
        after = step(s, (z, z), {}, (1, 1), lambda n, p: round(n * p), births={(31, 2): 14})
        self.assertEqual(after.frame.born, [7, 7])
        self.assertEqual(sum(after.frame.residents), 19214)
        self.assertEqual(s.frame.residents, v)
        with self.assertRaises(ValueError):
            step(s, (z, z), {}, (1, 1), lambda n, p: 0, births={(31, 2): -1})
