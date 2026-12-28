import json
import subprocess
import sys
import unittest
from itertools import pairwise


class SocioeconomicReferenceTests(unittest.TestCase):
    def test_housing_audit_compares_matched_paths_against_published_holdouts(self) -> None:
        # @spec SPEC-037#REQ-001 @adr ADR-014#DEC-001
        # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
        completed = subprocess.run(
            [sys.executable, "-m", "nativity.housing_cost_audit"],
            check=True,
            capture_output=True,
            encoding="utf-8",
        )
        report = json.loads(completed.stdout)
        self.assertEqual(report["housing_profile_year"], 2020)
        self.assertEqual(report["housing_holdout_year"], 2024)
        self.assertEqual(report["price_paired_cells"], 18)
        self.assertEqual(report["cost_profile_holdout_2024"]["metrics"]["rent"]["coverage"], [9, 9])
        self.assertAlmostEqual(report["price_paired_mape"]["stratified"], 13.73432, places=4)
        self.assertEqual(len(report["modeled_joint_costs_2024"]), 36)
        self.assertTrue(
            all(not row["observed_joint"] for row in report["modeled_joint_costs_2024"])
        )
        one_child = report["room_audit_tsek_per_unit"]["SBMB1"]
        self.assertEqual(one_child["observed_room"], 240.0)
        self.assertAlmostEqual(one_child["original_room"], 294.3, delta=0.1)
        self.assertAlmostEqual(one_child["correct_scale_fixed_cost_room"], 234.3, delta=0.1)
        self.assertAlmostEqual(one_child["correct_scale_and_cost_room"], 235.1, delta=0.1)
        for mode in ("stratified_endogenous_paths", "stratified_observed_price_paths"):
            for paths in report[mode].values():
                self.assertEqual(list(paths), ["0", "1", "2", "3", "4", "5", "6+"])
                self.assertTrue(all(len(path["yearly"]) == 15 for path in paths.values()))

    def test_command_compares_frozen_published_swedish_2024_cells(self) -> None:
        # @spec SPEC-034#REQ-003 @adr ADR-011#DEC-003
        completed = subprocess.run(
            [sys.executable, "-m", "nativity.socioeconomic_validation"],
            check=True,
            capture_output=True,
            encoding="utf-8",
        )
        report = json.loads(completed.stdout)
        # Sweden, ages 20–64, December 2024. SCB TAB6666's employed and population columns.
        official_bas = {
            ("1", "compulsory"): (225943, 347342),
            ("1", "upper_secondary"): (1188795, 1426945),
            ("1", "tertiary"): (993745, 1148091),
            ("1", "unknown"): (67860, 131953),
            ("2", "compulsory"): (129141, 239775),
            ("2", "upper_secondary"): (877216, 1103886),
            ("2", "tertiary"): (1285470, 1479322),
            ("2", "unknown"): (36447, 102972),
        }
        self.assertEqual(
            {
                (row["holdout"]["sex"], row["holdout"]["education"]): (
                    row["holdout"]["employed"],
                    row["holdout"]["population"],
                )
                for row in report["bas_cells"]
            },
            official_bas,
        )
        for row in report["bas_cells"]:
            self.assertEqual(row["holdout"]["year"], 2024)
            self.assertEqual([cell["year"] for cell in row["training"]], [2022, 2023])

        # Sweden, all occupations and sectors. SCB TAB5844 full-time monthly wages in SEK.
        official_wages = {
            ("1", "25-34"): 38800,
            ("1", "35-44"): 45200,
            ("2", "25-34"): 36000,
            ("2", "35-44"): 40800,
        }
        self.assertEqual(
            {
                (row["holdout"]["sex"], row["holdout"]["age"]): row["holdout"]["monthly_sek"]
                for row in report["wage_cells"]
            },
            official_wages,
        )
        self.assertAlmostEqual(report["employment_mae_pp"]["persistence"], 0.7551882984311185)
        self.assertAlmostEqual(report["education_mae_pp"], 0.349939157266129)
        self.assertEqual(report["wage_mae_sek"], 1550)

    def test_housing_command_compares_all_published_holdout_indices(self) -> None:
        # @spec SPEC-035#REQ-001 @adr ADR-012#DEC-001
        completed = subprocess.run(
            [sys.executable, "-m", "nativity.housing_price_benchmark"],
            check=True,
            capture_output=True,
            encoding="utf-8",
        )
        report = json.loads(completed.stdout)
        self.assertEqual(report["holdout_years"], list(range(2020, 2026)))
        self.assertEqual(
            {
                key: [row["observed"] for row in region["comparisons"]]
                for key, region in report["regions"].items()
            },
            {
                "0010": [1139, 1351, 1399, 1245, 1245, 1272],
                "0020": [1098, 1271, 1311, 1172, 1165, 1215],
                "0030": [1223, 1452, 1491, 1322, 1358, 1387],
            },
        )
        self.assertAlmostEqual(report["level_mape"], 15.27, places=2)
        self.assertAlmostEqual(report["growth_mape"], 9.83, places=2)

    def test_savings_command_matches_observations_and_reconciles_every_path(self) -> None:
        # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
        # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
        completed = subprocess.run(
            [sys.executable, "-m", "nativity.savings_validation"],
            check=True,
            capture_output=True,
            encoding="utf-8",
        )
        report = json.loads(completed.stdout)
        holdout = report["holdout"]
        self.assertEqual(holdout["coverage"], [18, 18])
        self.assertEqual(
            {
                row["municipality"]: row["observed"]
                for row in holdout["rows"]
                if row["year"] == 2025
            },
            {"Stockholm": 8_850_000, "Göteborg": 7_154_000, "Malmö": 6_284_000},
        )
        self.assertEqual(
            report["budget_diagnostic_2024"]["SBMB3+"]["room"]["observed_tsek_per_unit"], 182.4
        )
        # @spec SPEC-037#REQ-001 @adr ADR-014#DEC-001
        self.assertAlmostEqual(
            report["budget_diagnostic_2024"]["SBMB1"]["room"]["simulated_tsek_per_unit"],
            234.3,
            delta=0.1,
        )
        self.assertAlmostEqual(
            report["legacy_budget_diagnostic_2024"]["SBMB1"]["room"]["simulated_tsek_per_unit"],
            294.3,
            delta=0.1,
        )
        self.assertEqual(
            report["mortgage_diagnostic_2024"]["observed_median_mortgage_sek"], 1_865_000
        )
        self.assertEqual(
            {
                row["municipality"]: row["maximum_sek"]["preschool"]
                for row in report["tariff_verified_2024"]
                if row["year"] == 2024
            },
            {"Uppsala": [1688, 1125, 563, 0], "Arboga": [1688, 1125, 563, 0]},
        )
        for mode in ("endogenous_paths", "observed_price_paths"):
            for paths in report[mode].values():
                self.assertEqual(list(paths), ["0", "1", "2", "3", "4", "5", "6+"])
                for path in paths.values():
                    years = path["yearly"]
                    self.assertEqual(len(years), 15)
                    for row in years:
                        opening = row["account"]["opening"]
                        closing = row["closing"]
                        self.assertEqual(
                            closing["cash"] - closing["shortfall"],
                            opening["cash"]
                            - opening["shortfall"]
                            + row["cash_flow_before_purchase"]
                            - row["deposit_paid"],
                        )
                        self.assertEqual(
                            row["net_worth"], closing["cash"] - closing["shortfall"] + row["equity"]
                        )
                    for prev, following in pairwise(years):
                        self.assertEqual(following["account"]["opening"], prev["closing"])
