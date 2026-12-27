import importlib
import importlib.util
import json
import runpy
import sys
import unittest
from dataclasses import replace
from fractions import Fraction
from io import StringIO
from itertools import product
from types import ModuleType
from typing import Any
from unittest.mock import patch


def load_diagnostic(test: unittest.TestCase) -> ModuleType:
    spec = importlib.util.find_spec("nativity.dating_null")
    test.assertIsNotNone(spec, "nativity.dating_null must expose the diagnostic API")
    return importlib.import_module("nativity.dating_null")


def weighted_total(cohort: tuple[Any, ...], **expected: object) -> Fraction:
    return sum(
        (
            cell.weight
            for cell in cohort
            if all(getattr(cell, field) == value for field, value in expected.items())
        ),
        start=Fraction(),
    )


RELATIONSHIP_OUTCOMES = ("never_formed", "separated", "stayed_together")


class DatingNullFixtureTests(unittest.TestCase):
    # @spec SPEC-030#REQ-001 @adr ADR-008#DEC-001
    def assert_fixture_support(self, cohort: tuple[Any, ...]) -> None:
        expected = list(
            product(
                (False, True), ("low", "high"), (False, True), RELATIONSHIP_OUTCOMES, (False, True)
            )
        )
        observed = [
            (
                cell.pre_app_desire,
                cell.support,
                cell.app_user,
                cell.relationship,
                cell.followup_desire,
            )
            for cell in cohort
        ]
        self.assertCountEqual(observed, expected)
        for cell in cohort:
            with self.subTest(cell=cell):
                self.assertIsInstance(cell.pre_app_desire, bool)
                self.assertIsInstance(cell.app_user, bool)
                self.assertIsInstance(cell.followup_desire, bool)
                self.assertIsInstance(cell.weight, Fraction)
                self.assertGreater(cell.weight, 0)

    # @spec SPEC-030#REQ-001 @adr ADR-008#DEC-001
    def test_fixture_enumerates_baseline_and_both_selection_stages_exactly(self) -> None:
        diagnostic = load_diagnostic(self)
        cohort = diagnostic.build_fixture()

        self.assert_fixture_support(cohort)
        self.assertEqual(weighted_total(cohort), 2048)
        relationship_eighths = {
            (False, "low"): (6, 1, 1),
            (False, "high"): (4, 1, 3),
            (True, "low"): (4, 2, 2),
            (True, "high"): (2, 3, 3),
        }
        for pre_app_desire, support, app_user in product(
            (False, True), ("low", "high"), (False, True)
        ):
            filters = {"pre_app_desire": pre_app_desire, "support": support, "app_user": app_user}
            with self.subTest(**filters):
                exposure_weight = 384 if app_user == pre_app_desire else 128
                self.assertEqual(weighted_total(cohort, **filters), exposure_weight)
                eighths = relationship_eighths[app_user, support]
                for relationship, numerator in zip(RELATIONSHIP_OUTCOMES, eighths, strict=True):
                    with self.subTest(relationship=relationship):
                        self.assertEqual(
                            weighted_total(cohort, **filters, relationship=relationship),
                            exposure_weight * Fraction(numerator, 8),
                        )

    # @spec SPEC-030#REQ-001 @adr ADR-008#DEC-001
    def test_null_outcomes_follow_declared_probabilities_in_every_stratum(self) -> None:
        diagnostic = load_diagnostic(self)
        cohort = diagnostic.build_fixture()
        probabilities = {
            (False, "low"): Fraction(1, 8),
            (False, "high"): Fraction(3, 8),
            (True, "low"): Fraction(5, 8),
            (True, "high"): Fraction(7, 8),
        }

        for (pre_app_desire, support), probability in probabilities.items():
            for app_user, relationship in product((False, True), RELATIONSHIP_OUTCOMES):
                filters = {
                    "pre_app_desire": pre_app_desire,
                    "support": support,
                    "app_user": app_user,
                    "relationship": relationship,
                }
                with self.subTest(**filters):
                    population = weighted_total(cohort, **filters)
                    self.assertGreater(population, 0)
                    self.assertEqual(
                        weighted_total(cohort, **filters, followup_desire=True),
                        population * probability,
                    )
                    self.assertEqual(
                        weighted_total(cohort, **filters, followup_desire=False),
                        population * (1 - probability),
                    )

    # @spec SPEC-030#REQ-001 @spec SPEC-030#REQ-003
    # @adr ADR-008#DEC-001
    def test_positive_control_shifts_only_app_user_followup_desire(self) -> None:
        diagnostic = load_diagnostic(self)
        null = diagnostic.build_fixture()
        positive = diagnostic.build_fixture(app_user_followup_shift=Fraction(1, 16))

        self.assert_fixture_support(positive)
        self.assertEqual(weighted_total(positive), weighted_total(null))
        strata = product((False, True), ("low", "high"), (False, True), RELATIONSHIP_OUTCOMES)
        for pre_app_desire, support, app_user, relationship in strata:
            filters = {
                "pre_app_desire": pre_app_desire,
                "support": support,
                "app_user": app_user,
                "relationship": relationship,
            }
            with self.subTest(**filters):
                population = weighted_total(null, **filters)
                self.assertGreater(population, 0)
                self.assertEqual(weighted_total(positive, **filters), population)
                moved_weight = population * Fraction(1, 16) if app_user else Fraction()
                self.assertEqual(
                    weighted_total(positive, **filters, followup_desire=True),
                    weighted_total(null, **filters, followup_desire=True) + moved_weight,
                )
                self.assertEqual(
                    weighted_total(positive, **filters, followup_desire=False),
                    weighted_total(null, **filters, followup_desire=False) - moved_weight,
                )


class DatingNullAnalysisTests(unittest.TestCase):
    # @spec SPEC-030#REQ-002 @adr ADR-008#DEC-002
    def test_analysis_reports_exact_counts_and_three_contrasts(self) -> None:
        diagnostic = load_diagnostic(self)
        comparisons = {
            row.population: row for row in diagnostic.analyze(diagnostic.build_fixture())
        }
        expected = {
            "start_cohort": (1024, 1024, Fraction(1, 4), Fraction(), Fraction()),
            "formed_couple": (640, 384, Fraction(7, 30), Fraction(-1, 60), Fraction()),
            "stayed_together": (320, 256, Fraction(17, 80), Fraction(-3, 80), Fraction()),
        }

        self.assertEqual(set(comparisons), set(expected))
        for population, values in expected.items():
            app_users, nonusers, raw, desire_adjusted, joint_adjusted = values
            with self.subTest(population=population):
                row = comparisons[population]
                self.assertEqual(row.app_users, app_users)
                self.assertEqual(row.nonusers, nonusers)
                self.assertEqual(row.raw_gap, raw)
                self.assertEqual(row.desire_adjusted_gap, desire_adjusted)
                self.assertEqual(row.joint_adjusted_gap, joint_adjusted)

    # @spec SPEC-030#REQ-002 @adr ADR-008#DEC-002
    def test_standardization_uses_the_starting_cohort_for_a_varying_effect(self) -> None:
        diagnostic = load_diagnostic(self)
        null = diagnostic.build_fixture()
        positive = diagnostic.build_fixture(app_user_followup_shift=Fraction(1, 16))

        def receives_shift(cell: Any) -> bool:
            return bool(cell.pre_app_desire and cell.support == "high" and cell.app_user)

        varying = tuple(cell for cell in null if not receives_shift(cell)) + tuple(
            cell for cell in positive if receives_shift(cell)
        )
        comparisons = {row.population: row for row in diagnostic.analyze(varying)}
        expected_desire_adjusted = {
            "start_cohort": Fraction(1, 64),
            "formed_couple": Fraction(1, 480),
            "stayed_together": Fraction(-3, 160),
        }
        self.assertEqual(set(comparisons), set(expected_desire_adjusted))
        for population, expected in expected_desire_adjusted.items():
            with self.subTest(population=population):
                row = comparisons[population]
                self.assertEqual(row.desire_adjusted_gap, expected)
                self.assertEqual(row.joint_adjusted_gap, Fraction(1, 64))

    # @spec SPEC-030#REQ-003 @adr ADR-008#DEC-001
    def test_positive_control_returns_one_sixteenth_in_every_population(self) -> None:
        diagnostic = load_diagnostic(self)
        comparisons = diagnostic.analyze(
            diagnostic.build_fixture(app_user_followup_shift=Fraction(1, 16))
        )

        self.assertEqual(len(comparisons), 3)
        for row in comparisons:
            with self.subTest(population=row.population):
                self.assertEqual(row.joint_adjusted_gap, Fraction(1, 16))


class DatingNullCommandTests(unittest.TestCase):
    # @spec SPEC-030#REQ-003 @adr ADR-008#DEC-003
    def test_module_dispatch_writes_the_full_null_report_and_exits_successfully(self) -> None:
        stdout = StringIO()
        with patch.object(sys, "stdout", stdout), self.assertRaises(SystemExit) as exited:
            runpy.run_module("nativity.dating_null", run_name="__main__", alter_sys=True)

        self.assertEqual(exited.exception.code, 0)
        self.assert_report(stdout.getvalue(), gap_shift_pp=0.0)

    # @spec SPEC-030#REQ-003 @adr ADR-008#DEC-003
    def test_module_dispatch_reports_the_nonzero_gap_and_exits_with_failure(self) -> None:
        diagnostic = load_diagnostic(self)
        positive = diagnostic.build_fixture(app_user_followup_shift=Fraction(1, 16))
        stdout = StringIO()

        with (
            patch.object(diagnostic, "main", wraps=diagnostic.main) as package_main,
            patch.object(diagnostic, "build_fixture", return_value=positive) as build_fixture,
            patch.object(sys, "stdout", stdout),
            self.assertRaises(SystemExit) as exited,
        ):
            runpy.run_module("nativity.dating_null", run_name="__main__", alter_sys=True)

        package_main.assert_called_once_with()
        build_fixture.assert_called_once_with()
        self.assertEqual(exited.exception.code, 1)
        self.assert_report(stdout.getvalue(), gap_shift_pp=6.25)

    # @spec SPEC-030#REQ-003 @adr ADR-008#DEC-003
    def test_module_dispatch_fails_for_a_small_gap_in_any_one_population(self) -> None:
        diagnostic = load_diagnostic(self)
        comparisons = diagnostic.analyze(diagnostic.build_fixture())
        for index, row in enumerate(comparisons):
            with self.subTest(population=row.population):
                shifted = replace(row, joint_adjusted_gap=Fraction(1, 10**18))
                faulty = (*comparisons[:index], shifted, *comparisons[index + 1 :])
                stdout = StringIO()
                with (
                    patch.object(diagnostic, "main", wraps=diagnostic.main) as package_main,
                    patch.object(diagnostic, "analyze", return_value=faulty) as analyze,
                    patch.object(sys, "stdout", stdout),
                    self.assertRaises(SystemExit) as exited,
                ):
                    runpy.run_module("nativity.dating_null", run_name="__main__", alter_sys=True)

                package_main.assert_called_once_with()
                analyze.assert_called_once()
                self.assertEqual(exited.exception.code, 1)
                self.assertIs(json.loads(stdout.getvalue())["null_recovered"], False)

    # @spec SPEC-030#REQ-003 @adr ADR-008#DEC-003
    def assert_report(self, serialized: str, *, gap_shift_pp: float) -> None:
        report = json.loads(serialized)
        self.assertIs(report["null_recovered"], gap_shift_pp == 0.0)
        self.assertEqual(len(report["comparisons"]), 3)
        rows = {row["population"]: row for row in report["comparisons"]}
        self.assertEqual(set(rows), {"start_cohort", "formed_couple", "stayed_together"})
        expected = {
            "start_cohort": (1024, 1024, 25.0, 0.0),
            "formed_couple": (640, 384, 70 / 3, -5 / 3),
            "stayed_together": (320, 256, 21.25, -3.75),
        }
        for population, values in expected.items():
            app_users, nonusers, raw, desire_adjusted = values
            with self.subTest(population=population):
                row = rows[population]
                self.assertEqual(row["app_users"], app_users)
                self.assertEqual(row["nonusers"], nonusers)
                self.assertAlmostEqual(row["raw_gap_pp"], raw + gap_shift_pp)
                self.assertAlmostEqual(
                    row["desire_adjusted_gap_pp"], desire_adjusted + gap_shift_pp
                )
                self.assertEqual(row["joint_adjusted_gap_pp"], gap_shift_pp)


if __name__ == "__main__":
    unittest.main()
