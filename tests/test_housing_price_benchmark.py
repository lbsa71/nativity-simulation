import unittest
from io import StringIO

from nativity.housing_price_benchmark import compare_region, read_prices


class HousingPriceBenchmarkTests(unittest.TestCase):
    def test_growth_uses_training_only_and_errors_are_signed(self) -> None:
        # @spec SPEC-035#REQ-001 @adr ADR-012#DEC-001
        training = {2015: 160, 2016: 190, 2017: 220, 2018: 260, 2019: 320}
        observed = dict.fromkeys(range(2020, 2026), 400)
        first = compare_region(training, observed)
        changed = compare_region(training, observed | {2021: 320})
        self.assertAlmostEqual(first[0].growth_forecast, 320 * 2**0.25)
        self.assertAlmostEqual(first[1].growth_forecast, 320 * 2**0.5)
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
