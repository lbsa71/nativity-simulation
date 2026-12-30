import unittest


class HistoryTests(unittest.TestCase):
    def test_source_discrepancies(self) -> None:
        # @spec SPEC-069#REQ-001 @adr ADR-043#DEC-001
        from nativity.historical_bridge import verify_flow

        delta = {"births": -1}
        verify_flow(1968, delta, {1968: delta})
        with self.assertRaises(ValueError):
            verify_flow(1968, {"births": 0}, {1968: delta})
        with self.assertRaises(ValueError):
            verify_flow(2020, delta, {})

    def test_pulse(self) -> None:
        # @spec SPEC-069#REQ-005 @adr ADR-043#DEC-005
        from nativity.dated_changes import cases, pulse

        self.assertEqual(pulse(2020), 1.1)
        self.assertEqual(pulse(2021), 1)
        data = {y: (100, 4, 3, None, None) for y in range(1749, 2026)}
        self.assertTrue(all(r["base_error"] == 0 and r["error"] > 0 for r in cases(data)))

    def test_cells(self) -> None:
        # @spec SPEC-069#REQ-001 @adr ADR-043#DEC-001
        from nativity.historical_bridge import decode

        raw = dict(
            id=["Kon", "Tid"],
            size=[2, 1],
            value=[33, 22],
            dimension={
                "Tid": {"category": {"index": {"2024": 0}}},
                "Kon": {"category": {"index": {"1": 1, "2": 0}}},
            },
        )
        self.assertEqual(
            list(decode(raw)),
            [({"Kon": "2", "Tid": "2024"}, 33), ({"Kon": "1", "Tid": "2024"}, 22)],
        )
        with self.assertRaises(ValueError):
            list(decode(raw | {"value": [1]}))

    def test_recent_exposure(self) -> None:
        # @spec SPEC-069#REQ-006 @adr ADR-043#DEC-006
        from nativity.cohort_path import Frame, learn

        zero = [0.0] * 192
        state = Frame([10.0] * 192, [15.0, 30.0] + zero[2:], zero, zero, zero)
        b, d = learn({2000: state, 2001: state}, 2002, 1)
        self.assertEqual(b, [0.05, 0.1])
        self.assertEqual(d, zero)

    def test_forecast_does_not_read_an_outcome(self) -> None:
        # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
        from nativity.cohort_path import Frame, path

        zero = [0.0] * 192
        a = Frame([10.0] * 192, zero, zero, zero, zero)
        b = Frame([30.0] * 192, [100.0] * 192, [50.0] * 192, zero, zero)
        rates = {1971: ([0.05, 0.1], zero)}
        baseline = path({1970: a, 1971: a, 1972: a}, rates, 1971, 1972, "fixed")
        varied = path({1970: a, 1971: b, 1972: b}, rates, 1971, 1972, "fixed")
        for r, v in zip(baseline, varied, strict=True):
            for k in ("population", "born", "deaths"):
                self.assertEqual(r[k], v[k])
        self.assertEqual(varied[0]["population"], varied[1]["opening"])
        self.assertNotEqual(varied[1]["opening"], sum(b.residents))

    def test_no_current_error_in_limits(self) -> None:
        # @spec SPEC-069#REQ-003 @adr ADR-043#DEC-003
        from nativity.historic_scores import scores

        rows = [
            dict(
                year=y,
                model="example",
                actual=dict(born=10 if y < 2020 else 20),
                predicted=dict(born=10),
                one_step=True,
            )
            for y in range(2001, 2021)
        ]
        errors, summary = scores(rows)
        self.assertIsNone(errors[-2]["high"])
        self.assertEqual(errors[-1]["high"], 10)
        self.assertEqual(summary[0]["covered"], 0)
        self.assertEqual(summary[0]["goal"], 1)

    def test_age(self) -> None:
        # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
        from nativity.cohort_path import advance

        self.assertEqual(advance([10, 20, 30, 40, 50, 60]), [0, 0, 10, 20, 80, 100])

    def test_sparse(self) -> None:
        # @spec SPEC-069#REQ-004 @adr ADR-043#DEC-004
        from nativity.cohort_path import vintage

        self.assertEqual(vintage("fixed", 2024), (1971, 1971))
        self.assertEqual(vintage("births", 2014), (2000, 1971))
        self.assertEqual(vintage("mortality", 2015), (1971, 2015))
        self.assertEqual(vintage("sparse", 2024), (2015, 2015))
        self.assertEqual(vintage("annual", 2024), (2024, 2024))

    def test_rank(self) -> None:
        # @spec SPEC-069#REQ-003 @adr ADR-043#DEC-003
        from nativity.historic_scores import interval

        self.assertIsNone(interval(100, [0.01] * 18))
        self.assertEqual(interval(100, [0.5] + [0.01] * 18), (50, 150))
        self.assertEqual(interval(100, [1.0] + [0.1] * 39), (90, 110))
        self.assertEqual(interval(100, [0.1] * 40 + [0.2]), (90, 110))

    def test_missing_and_no_leakage(self) -> None:
        # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
        from nativity.historic_panel import national

        data: dict[int, tuple[int, int, int, int | None, int | None]] = {
            y: (100, 4, 3, None, None) for y in range(1749, 1762)
        }
        older = national(data, 1760, 10, False)
        self.assertEqual(older, {"born": 4.0, "deaths": 3.0})
        data[1760] = (110, 31, 10, 8, 3)
        self.assertEqual(national(data, 1760, 10, False), older)
        self.assertEqual(national(data, 1760, 10, True)["population"], 106.0)

    def test_coarse_control(self) -> None:
        # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
        from nativity.historic_panel import project_bands

        self.assertEqual(project_bands([100] * 36, [100] * 36), [100] * 36)
        self.assertEqual(project_bands([100] * 36, [200] * 36), [400] * 36)
