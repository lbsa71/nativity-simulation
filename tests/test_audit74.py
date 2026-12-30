import unittest

from nativity.backtest import Row


class Audit(unittest.TestCase):
    def test_view_carries_zero_without_injecting_markup(self) -> None:
        # @spec SPEC-074#REQ-006 @adr ADR-048#DEC-006
        from nativity.audit_view import render

        data: dict[str, list[Row]] = {"test": [dict(error=0, observed=None, key="</script><img>")]}
        template = "PEHD <script>const rows=__DATA__;</script>"
        page = render(data, template)
        self.assertIn("[0,null,", page)
        self.assertNotIn("</script><img>", page)
        self.assertIn("PEHD", page)
        self.assertEqual(render(data, template), page)

    def test_given_flows_are_not_forecasts(self) -> None:
        # @spec SPEC-074#REQ-005 @adr ADR-048#DEC-005
        from nativity.audit_individual import compare
        from nativity.audit_inventory import inventory

        values = {(r["group"], r["key"]): r["value"] for r in inventory()}
        self.assertEqual(values["waiting_response", "split"], 1.0)
        self.assertEqual(values["waiting_response", "pause"], 0.0)

        rows: list[Row] = [
            dict(
                seed=i,
                mode="given",
                year=2020,
                born=70,
                first=30,
                siblings=40,
                deaths=45,
                population=5100,
                immigrants=65,
                emigrants=20,
            )
            for i in range(401, 417)
        ]
        reference = {
            "born": 120,
            "first": 60,
            "siblings": 60,
            "deaths": 90,
            "population": 10200,
            "immigrants": 129,
            "emigrants": 40,
        }
        out = {r["metric"]: r for r in compare(rows, reference, 10000)}
        self.assertEqual(out["born"]["error"], 10)
        self.assertEqual(out["first"]["error"], 0)
        self.assertIsNone(out["immigrants"]["error"])
        self.assertEqual(out["deaths"]["mc_se"], 0)
        with self.assertRaises(ValueError):
            compare(rows[:-1], reference, 10000)
        self.assertIn(("fecundability", "pair"), [(r["group"], r["key"]) for r in inventory()])

    def test_inventory_preserves_disabled_and_synthetic(self) -> None:
        # @spec SPEC-074#REQ-001 @adr ADR-048#DEC-001
        from nativity.audit_inventory import inventory
        from nativity.flow_graph import EDGES, NAMES
        from nativity.flow_people import Config

        rows = inventory()
        index = {(r["group"], r["key"]): r for r in rows}
        self.assertEqual(len(index), len(rows))
        self.assertEqual(index["config", "family"]["value"], "null")
        self.assertEqual(index["family", "divorce"]["role"], "optional")
        for group, source in [("edge", EDGES), ("rates", Config().rates)]:
            for k, v in source.items():
                self.assertEqual(index[group, k]["value"], v)
                self.assertEqual(index[group, k]["role"], "assumption")
        self.assertEqual(sum(r["group"] == "node" for r in rows), sum(map(len, NAMES.values())))
        self.assertEqual(index["sweden", "employment"]["role"], "input")

    def test_signed_cancellation_is_not_accuracy(self) -> None:
        # @spec SPEC-074#REQ-002 @adr ADR-048#DEC-002
        from nativity.audit_overview import summarize

        rows: list[Row] = [
            dict(
                year=y,
                mean=100,
                observed=90 if y == 2016 else 110 if y == 2017 else 100,
                low=98,
                high=102,
                inside=int(y > 2017),
            )
            for y in range(2016, 2025)
        ]
        result = summarize("born", rows[::-1])
        self.assertEqual(result["net"], 0)
        self.assertAlmostEqual(result["mae"], 20 / 9)
        self.assertEqual(result["covered"], 7)
        self.assertEqual(result["first_miss"], 2016)
        self.assertEqual(result["worst_error"], 10)
        self.assertIsNone(summarize("population", rows)["net"])
        for bad in (rows[:-1], rows + [rows[0]], [*rows[:-1], dict(rows[-1], inside=0)]):
            with self.assertRaises(ValueError):
                summarize("first", bad)

    def test_compare_like_outcomes(self) -> None:
        # @spec SPEC-074#REQ-002 @adr ADR-048#DEC-002
        from nativity.audit_overview import overview

        rows: list[Row] = [
            dict(model=m, metric="first", year=y, mean=8, observed=9, low=7, high=10, inside=1)
            for m in ("a", "b")
            for y in range(2016, 2025)
        ]
        self.assertEqual(len(overview(rows)), 2)
        rows[-1]["observed"] = 8
        with self.assertRaises(ValueError):
            overview(rows)

    def test_opening_recovered_after_fifth_birth(self) -> None:
        # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
        from nativity.audit_population import opening_counts

        self.assertEqual(opening_counts([70, 20, 7, 2, 2], [10, 4, 2, 1, 1]), [80, 14, 5, 1, 1])
        with self.assertRaises(ValueError):
            opening_counts([0, 0, 1, 1, 1], [5, 0, 0, 0, 0])

    def test_exposure_and_frequency(self) -> None:
        # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
        from nativity.audit_population import split

        pool, rate = split(120, 100, 24, 10)
        assert pool is not None and rate is not None
        self.assertAlmostEqual(pool, 2)
        self.assertAlmostEqual(rate, 12)
        self.assertEqual(split(0, 100, 0, 10), (-10, 0))
        self.assertEqual(split(120, 0, 4, 0), (None, None))

    def test_budget_comparison(self) -> None:
        # @spec SPEC-074#REQ-004 @adr ADR-048#DEC-004
        from nativity.audit_economy import gap

        row = gap("price", "test", 2024, "SEK", 120, 110, "proxy", 5)
        self.assertEqual(row["error"], 10)
        self.assertEqual(row["unit"], "SEK")
        self.assertFalse(row["inside_margin"])
        self.assertIsNone(gap("price", "test", 2024, "SEK", None, 110, "proxy")["error"])
        with self.assertRaises(ValueError):
            gap("price", "test", 2024, "SEK", float("nan"), 110, "proxy")

    def test_rectangular_export(self) -> None:
        # @spec SPEC-074#REQ-004 @adr ADR-048#DEC-004
        from nativity.audit_panel import encode

        self.assertEqual(encode([dict(a=0, b=None)]), "a,b\n0,\n")
        with self.assertRaises(ValueError):
            encode([dict(a=1), dict(b=1)])
