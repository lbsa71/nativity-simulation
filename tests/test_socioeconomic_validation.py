import json
import unittest
from dataclasses import replace
from io import StringIO
from itertools import product
from pathlib import Path
from unittest.mock import patch

from nativity.household_economy import Education
from nativity.socioeconomic_validation import (
    BasCell,
    WageCell,
    compare_bas_cell,
    compare_wage_cell,
    infer_entry_rate,
    load_reference,
    main,
)


class SocioeconomicValidationTests(unittest.TestCase):
    def test_inverse_calibration_remains_non_unique(self) -> None:
        # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
        self.assertAlmostEqual(infer_entry_rate(0.5, 0.52, 0.02), 0.06)
        self.assertAlmostEqual(infer_entry_rate(0.5, 0.52, 0.10), 0.14)
        with self.assertRaisesRegex(ValueError, "infeasible"):
            infer_entry_rate(0.5, 0.3, 0.1)

    def test_holdout_values_change_error_without_changing_predictions(self) -> None:
        # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
        start = BasCell(2022, "1", Education.TERTIARY, 50, 100, 200)
        middle = BasCell(2023, "1", Education.TERTIARY, 52, 100, 200)
        holdout = BasCell(2024, "1", Education.TERTIARY, 55, 100, 225)
        first = compare_bas_cell(start, middle, holdout)
        changed = compare_bas_cell(start, middle, replace(holdout, employed=58, population=104))
        self.assertEqual(set(first.predictions), {"persistence", "exit_06", "exit_12"})
        self.assertEqual(first.predictions, changed.predictions)
        self.assertNotEqual(first.employment_errors_pp, changed.employment_errors_pp)
        self.assertAlmostEqual(first.education_error_pp, (0.5 - 100 / 225) * 100)
        self.assertAlmostEqual(first.predictions["exit_06"], 0.5368)
        self.assertAlmostEqual(first.predictions["exit_12"], 0.5344)
        train_wage = WageCell(2023, "1", "25-34", 32_000)
        held_wage = WageCell(2024, "1", "25-34", 33_000)
        self.assertEqual(compare_wage_cell(train_wage, held_wage), -1000)

    @staticmethod
    def reference_text() -> str:
        # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
        rows = ["series,year,sex,group,measure,value"]
        counts = {2022: 50, 2023: 52, 2024: 55}
        groups = ("compulsory", "upper_secondary", "tertiary", "unknown")
        for year, sex, group in product(counts, ("1", "2"), groups):
            population, employed = 100, counts[year]
            if (sex, group) == ("2", "unknown"):
                employed = {2022: 57, 2023: 54, 2024: 51}[year]
            if (year, sex, group) == (2024, "1", "tertiary"):
                population, employed = 80, 44
            rows.extend(
                (
                    f"bas_december,{year},{sex},{group},population,{population}",
                    f"bas_december,{year},{sex},{group},employed,{employed}",
                )
            )
        wages = {2023: 32000, 2024: 33000}
        for year, sex, age in product(wages, ("1", "2"), ("25-34", "35-44")):
            rows.append(f"monthly_wage,{year},{sex},{age},monthly_wage,{wages[year]}")
        return "\n".join(rows) + "\n"

    def test_command_reports_both_sources_and_the_separate_policy_example(self) -> None:
        # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
        with (
            patch.object(Path, "open", return_value=StringIO(self.reference_text())),
            patch("sys.argv", ["socioeconomic_validation", "--reference", "in-memory.csv"]),
            patch("sys.stdout", new_callable=StringIO) as stdout,
        ):
            main()
            report = json.loads(stdout.getvalue())
        self.assertEqual(len(report["bas_cells"]), 8)
        first = report["bas_cells"][0]
        self.assertEqual(first["holdout"]["population"], 100)
        self.assertEqual(first["holdout"]["sex_population"], 380)
        self.assertEqual(first["holdout"]["employed"], 55)
        self.assertEqual([row["year"] for row in first["training"]], [2022, 2023])
        self.assertEqual([row["employed"] for row in first["training"]], [50, 52])
        self.assertEqual(first["holdout"]["year"], 2024)
        for cell in report["bas_cells"]:
            previous, recent = cell["training"]
            n_22 = previous["employed"] / previous["population"]
            n_23 = recent["employed"] / recent["population"]
            n_24 = cell["holdout"]["employed"] / cell["holdout"]["population"]
            holdout = cell["holdout"]
            education_23 = recent["population"] / recent["sex_population"]
            education_24 = holdout["population"] / holdout["sex_population"]
            self.assertEqual(cell["education_prediction"], education_23)
            self.assertAlmostEqual(cell["education_error_pp"], 100 * (education_23 - education_24))
            for name, exit_rate in (("exit_06", 0.06), ("exit_12", 0.12)):
                entry = cell["inferred_entry"][name]
                self.assertGreaterEqual(entry, 0)
                self.assertLessEqual(entry, 1)
                self.assertAlmostEqual(n_22 * (1 - exit_rate) + (1 - n_22) * entry, n_23)
                self.assertAlmostEqual(
                    cell["employment_errors_pp"][name],
                    (cell["predictions"][name] - n_24) * 100,
                )
            self.assertAlmostEqual(cell["employment_errors_pp"]["persistence"], (n_23 - n_24) * 100)
        self.assertEqual(first["reproduced_2023_rates"], {"exit_06": 0.52, "exit_12": 0.52})
        self.assertAlmostEqual(report["employment_mae_pp"]["persistence"], 3.0)
        self.assertAlmostEqual(report["education_mae_pp"], 0.9868421052631575)
        self.assertEqual(report["wage_mae_sek"], 1000)
        self.assertTrue(all(cell["error_sek"] == -1000 for cell in report["wage_cells"]))
        self.assertEqual(
            report["public_rule_check_sek"],
            {
                "income_based_daily_cap": 1218,
                "basic_daily": 250,
                "low_daily": 180,
                "two_child_allowance": 2500,
                "two_child_supplement": 150,
                "four_child_supplement": 1740,
                "fifth_child_supplement_increment": 1250,
            },
        )
        july, august = report["illustrative_household"]["months"][6:8]
        self.assertEqual(july["children_present"], 3)
        self.assertEqual(july["child_allowance"], 1250)
        self.assertEqual(august["sibling_supplement"], 730)

    def test_command_fails_when_a_published_policy_rule_does_not_match(self) -> None:
        # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
        text = self.reference_text()
        with (
            patch.object(Path, "open", return_value=StringIO(text)),
            patch("sys.argv", ["socioeconomic_validation", "--reference", "in-memory.csv"]),
            patch("nativity.socioeconomic_validation.child_transfers", return_value=(0, 0)),
            self.assertRaisesRegex(ValueError, "failed the rule check"),
        ):
            main()

    def test_reference_rejects_missing_duplicate_and_inconsistent_observations(self) -> None:
        # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
        text = self.reference_text()
        key = "bas_december,2022,1,compulsory,employed,"
        invalid = (
            (text.replace(key + "50\n", ""), "incomplete"),
            (text + key + "50\n", "duplicate"),
            (text.replace(key + "50", key + "101"), "invalid Swedish employment"),
        )
        for content, message in invalid:
            with (
                self.subTest(message=message),
                patch.object(Path, "open", return_value=StringIO(content)),
                self.assertRaisesRegex(ValueError, message),
            ):
                load_reference(Path("in-memory.csv"))

    def test_reference_preserves_series_year_sex_group_measure_and_value(self) -> None:
        # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
        text = self.reference_text()
        start = "bas_december,2022,2,unknown,employed,57"
        with patch.object(
            Path, "open", return_value=StringIO(text.replace(start, start[:-2] + "56"))
        ):
            bas, wages = load_reference(Path("in-memory.csv"))
        cell = bas[2022, "2", Education.UNKNOWN]
        self.assertEqual(cell, BasCell(2022, "2", Education.UNKNOWN, 56, 100, 400))
        self.assertEqual(bas[2023, "2", Education.UNKNOWN].employed, 54)
        self.assertEqual(bas[2022, "1", Education.UNKNOWN].employed, 50)
        self.assertEqual(wages[2024, "1", "25-34"], WageCell(2024, "1", "25-34", 33000))
        bad_keys = (
            "not_bas,2022,2,unknown,employed",
            "bas_december,2019,2,unknown,employed",
            "bas_december,2022,3,unknown,employed",
            "bas_december,2022,2,other_education,employed",
            "bas_december,2022,2,unknown,other_measure",
        )
        for key in bad_keys:
            with (
                self.subTest(key=key),
                patch.object(Path, "open", return_value=StringIO(text.replace(start, f"{key},57"))),
                self.assertRaisesRegex(
                    ValueError, "unexpected reference key|unexpected or duplicate"
                ),
            ):
                load_reference(Path("in-memory.csv"))
        for column in ("series", "year", "sex", "group", "measure", "value"):
            altered = (
                text.replace(column + ",", "other,", 1)
                if column != "value"
                else text.replace(
                    ",value\n",
                    ",other\n",
                    1,
                )
            )
            with (
                self.subTest(column=column),
                patch.object(Path, "open", return_value=StringIO(altered)),
                self.assertRaisesRegex(ValueError, "columns"),
            ):
                load_reference(Path("in-memory.csv"))
