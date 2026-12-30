import unittest

from nativity.cohort_path import Frame


class ChanceTests(unittest.TestCase):
    def test_running_accuracy_keeps_cancelled_misses(self) -> None:
        # @spec SPEC-071#REQ-005 @adr ADR-045#DEC-005
        from nativity.chance_accuracy import running

        first, last = running([102, 98], [100, 100])
        self.assertEqual(first["annual_pct"], 2)
        self.assertEqual(first["net_pct"], 2)
        self.assertEqual(last["net_pct"], 0)
        self.assertEqual(last["gross_pct"], 2)
        self.assertEqual(last["cum_pred"], 200)
        self.assertEqual(last["cum_actual"], 200)

    def test_population_and_simulated_memory(self) -> None:
        # @spec SPEC-071#REQ-001 @adr ADR-045#DEC-001
        from nativity.chance_path import State, step

        v, z = [100.0] * 192, [0.0] * 192
        state = State(v, Frame(v, [5, 5], z, z, z), {(25, 1): 10}, [0.1] * 192, 0)
        incoming = [0.0, 0.0, 10.0] + z[3:]
        after = step(state, (incoming, z), {}, (2, 1), lambda n, p: round(n * p))
        self.assertEqual(after.cells, {(25, 1): 20})
        self.assertEqual(after.frame.born[:2], [10, 10])
        self.assertEqual(after.frame.residents[2], 99)
        self.assertEqual(sum(after.frame.residents), (sum(v) + 30) * 0.9)
        self.assertEqual(after.trend, 0.04)
        self.assertEqual(after.rates[2], 0.1)
        later = step(after, (z, z), {}, (1, 1), lambda n, p: round(n * p))
        self.assertEqual(later.cells[25, 1], 18)
        with self.assertRaises(ValueError):
            step(state, (z, z), {}, (20, 1), lambda n, p: round(n * p))

    def test_training_boundary_and_paired_blocks(self) -> None:
        # @spec SPEC-071#REQ-002 @adr ADR-045#DEC-002
        from nativity.chance_path import blocks, training

        rows = [
            dict(year=y, metric=m, model="age_one", actual=y + i, prediction=1)
            for y in range(1971, 2025)
            for i, m in enumerate(("born", "deaths"))
        ]
        pairs = training(rows, "age")
        self.assertEqual(len(pairs), 45)
        self.assertEqual(
            blocks(pairs, lambda n: n - 1), [(2013, 2014), (2014, 2015), (2015, 2016)] * 3
        )
        with self.assertRaises(ValueError):
            training(rows[1:], "age")

    def test_rank_includes_ties_and_observation(self) -> None:
        # @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
        from nativity.chance_score import band, rank

        self.assertEqual(rank([0.0] * 1000, 1), 1 / 1001)
        self.assertEqual(rank([1, 1, 0], 1), 0.75)
        self.assertEqual(band(list(map(float, range(1, 1001)))), (25, 976))

    def test_sum_and_joint_statistic(self) -> None:
        # @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
        from nativity.chance_score import fit, score

        base = {"born": [100.0] * 9, "timing": [1.0], "tv": [0.1] * 9}
        pilot = fit([base, base])
        trial = dict(base, born=[102.0] * 9, tv=[5.0] * 9)
        self.assertEqual(score(trial, pilot)["joint"], 18)
        self.assertEqual(score(base, pilot)["joint"], 0)

    def test_constant_timing_pilot_counts_mismatches(self) -> None:
        # @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
        from nativity.chance_score import fit, score

        zero = {"timing": [0.0]}
        self.assertEqual(score({"timing": [4.0]}, fit([zero, zero]))["joint"], 4)

    def test_timing_distinguishes_moved_peak(self) -> None:
        # @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
        from nativity.chance_score import mismatch

        self.assertEqual(mismatch([0, 2, 1], [[0, 2, 1], [1, 2, 0]]), 0)
        self.assertEqual(mismatch([2, 1, 0], [[0, 2, 1], [1, 2, 0]]), 1)

    def test_parity_transition_and_top_group(self) -> None:
        # @spec SPEC-071#REQ-004 @adr ADR-045#DEC-004
        from nativity.chance_panel import update

        shares = [0.4, 0.3, 0.2, 0.1, 0.0]
        out = update(shares, [0.02] * 4, [0.04] * 4)
        self.assertAlmostEqual(out[0], 0.37)
        self.assertAlmostEqual(out[4], 0.03)
        self.assertAlmostEqual(sum(out), 1)
        with self.assertRaises(ValueError):
            update(shares, [1.0] * 4, [1.0] * 4)
