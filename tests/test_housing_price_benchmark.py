import unittest
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from nativity.housing_price_benchmark import compare_region, price_report, read_prices


class HousingPriceBenchmarkTests(unittest.TestCase):
    def test_growth_uses_training_only_and_errors_are_signed(self) -> None:
        # @spec SPEC-035#REQ-001 @adr ADR-012#DEC-001
        training = {2015: 160, 2016: 190, 2017: 220, 2018: 260, 2019: 320}
        observed = dict.fromkeys(range(2020, 2026), 400)
        first = compare_region(training, observed)
        changed = compare_region(training, observed | {2021: 320})
        self.assertAlmostEqual(first[0].growth_forecast, 320 * 2**0.25)
        self.assertAlmostEqual(first[1].growth_forecast, 320 * 2**0.5)
        self.assertAlmostEqual(first[0].growth_error, 320 * 2**0.25 - 400)
        self.assertAlmostEqual(first[0].growth_error_pct, 100 * (320 * 2**0.25 - 400) / 400)
        self.assertEqual(first[0].level_error, -80)
        self.assertEqual(first[0].level_error_pct, -20)
        self.assertEqual(first[1].level_forecast, changed[1].level_forecast)
        self.assertEqual(first[1].growth_forecast, changed[1].growth_forecast)
        self.assertEqual(changed[1].level_error, 0)
        self.assertGreater(changed[1].growth_error_pct, first[1].growth_error_pct)
        with self.assertRaisesRegex(ValueError, "period"):
            compare_region(training | {2020: 360}, observed)

    def test_reader_rejects_bad_cells_and_requires_complete_region_years(self) -> None:
        # @spec SPEC-035#REQ-001 @adr ADR-012#DEC-001
        header = "region,year,index\n"
        data = header + "".join(
            f"{region},{year},100\n"
            for region in ("0010", "0020", "0030")
            for year in range(2015, 2026)
        )
        self.assertEqual(read_prices(StringIO(data))["0030"][2025], 100)
        cases = (
            (data + "0010,2025,100\n", "duplicate"),
            (data.replace("0010,2025,100\n", ""), "missing"),
            (data.replace("0010,2025,100", "1234,2025,100"), "unexpected"),
            (data.replace("0010,2025,100", "0010,2026,100"), "unexpected"),
            (data.replace("0010,2025,100", "0010,2025,0"), "positive"),
        )
        for value, error in cases:
            with self.subTest(error=error), self.assertRaisesRegex(ValueError, error):
                read_prices(StringIO(value))
        for invalid_index in ("NaN", "inf", "-12", "missing", ""):
            with self.subTest(invalid_index=invalid_index), self.assertRaises(ValueError):
                read_prices(StringIO(data.replace("0010,2025,100", f"0010,2025,{invalid_index}")))
        for invalid_header in ("area,period,value\n", "index,year,region\n", "region,year\n"):
            with self.subTest(header=invalid_header), self.assertRaisesRegex(ValueError, "columns"):
                read_prices(StringIO(data.replace(header, invalid_header, 1)))

    def test_report_contains_observations_and_unweighted_errors_for_both_references(self) -> None:
        # @spec SPEC-035#REQ-001 @adr ADR-012#DEC-001
        regions = {"0010": "Stor-Stockholm", "0020": "Stor-Göteborg", "0030": "Stor-Malmö"}
        series = {
            region: [160, 190, 220, 260, 320] + [offset + 7 * year for year in range(6)]
            for region, offset in zip(regions, (250, 400, 500), strict=True)
        }
        source = "region,year,index\n" + "".join(
            f"{region},{year},{value}\n"
            for region, values in series.items()
            for year, value in enumerate(values, 2015)
        )
        with patch.object(Path, "open", return_value=StringIO(source)):
            report = price_report(Path("in-memory.csv"))
        self.assertEqual(report["source"], "SCB TAB1149, permanent small houses (1981 = 100)")
        self.assertEqual(report["forecast_origin"], 2019)
        self.assertEqual(report["holdout_years"], list(range(2020, 2026)))
        region_report = report["regions"]
        assert isinstance(region_report, dict)
        self.assertEqual({key: value["name"] for key, value in region_report.items()}, regions)
        for region, values in series.items():
            published = region_report[region]
            self.assertEqual(published["training"], dict(enumerate(values[:5], 2015)))
            self.assertEqual([row["observed"] for row in published["comparisons"]], values[5:])
            self.assertEqual(
                [row["year"] for row in published["comparisons"]], list(range(2020, 2026))
            )
            for offset, row in enumerate(published["comparisons"], 1):
                observed = values[4 + offset]
                growth_prediction = 320 * 2 ** (offset / 4)
                self.assertEqual(row["level_forecast"], 320)
                self.assertAlmostEqual(row["growth_forecast"], growth_prediction)
                self.assertEqual(row["level_error"], 320 - observed)
                self.assertAlmostEqual(row["growth_error"], growth_prediction - observed)
                self.assertAlmostEqual(row["level_error_pct"], 100 * (320 - observed) / observed)
                self.assertAlmostEqual(
                    row["growth_error_pct"],
                    100 * (growth_prediction - observed) / observed,
                )
        level, growth, level_pct, growth_pct = [], [], [], []
        for values in series.values():
            for offset, observed in enumerate(values[5:], 1):
                level.append(abs(320 - observed))
                growth.append(abs(320 * 2 ** (offset / 4) - observed))
                level_pct.append(100 * level[-1] / observed)
                growth_pct.append(100 * growth[-1] / observed)
        for field, errors in (
            ("level_mae_index", level),
            ("growth_mae_index", growth),
            ("level_mape", level_pct),
            ("growth_mape", growth_pct),
        ):
            aggregate = report[field]
            assert isinstance(aggregate, (int, float))
            self.assertAlmostEqual(aggregate, sum(errors) / 18)
