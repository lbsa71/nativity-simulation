import importlib
import importlib.util
import json
import runpy
import sys
import unittest
from fractions import Fraction
from io import StringIO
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


class DatingNullFixtureTests(unittest.TestCase):
    # @spec SPEC-030#REQ-001 @adr ADR-008#DEC-001
    def test_fixture_enumerates_baseline_and_both_selection_stages_exactly(self) -> None:
        diagnostic = load_diagnostic(self)
        cohort = diagnostic.build_fixture()

        self.assertEqual(weighted_total(cohort), 2048)
        for pre_app_desire in (False, True):
            for support in ("low", "high"):
                with self.subTest(pre_app_desire=pre_app_desire, support=support):
                    self.assertEqual(
                        weighted_total(cohort, pre_app_desire=pre_app_desire, support=support),
                        512,
                    )

        exposure_counts = {
            (False, False): 768,
            (False, True): 256,
            (True, False): 256,
            (True, True): 768,
        }
        for (pre_app_desire, app_user), expected in exposure_counts.items():
            with self.subTest(pre_app_desire=pre_app_desire, app_user=app_user):
                self.assertEqual(
                    weighted_total(cohort, pre_app_desire=pre_app_desire, app_user=app_user),
                    expected,
                )

        formed_counts = {
            (False, "low"): 128,
            (False, "high"): 256,
            (True, "low"): 256,
            (True, "high"): 384,
        }
        stayed_counts = {
            (False, "low"): 64,
            (False, "high"): 192,
            (True, "low"): 128,
            (True, "high"): 192,
        }
        for (app_user, support), expected in formed_counts.items():
            with self.subTest(stage="formed", app_user=app_user, support=support):
                formed = weighted_total(
                    cohort,
                    app_user=app_user,
                    support=support,
                    relationship="separated",
                ) + weighted_total(
                    cohort,
                    app_user=app_user,
                    support=support,
                    relationship="stayed_together",
                )
                self.assertEqual(formed, expected)
        for (app_user, support), expected in stayed_counts.items():
            with self.subTest(stage="stayed", app_user=app_user, support=support):
                self.assertEqual(
                    weighted_total(
                        cohort,
                        app_user=app_user,
                        support=support,
                        relationship="stayed_together",
                    ),
                    expected,
                )

        relationship_counts = {
            (False, "never_formed"): 640,
            (False, "separated"): 128,
            (False, "stayed_together"): 256,
            (True, "never_formed"): 384,
            (True, "separated"): 320,
            (True, "stayed_together"): 320,
        }
        for (app_user, relationship), expected in relationship_counts.items():
            with self.subTest(app_user=app_user, relationship=relationship):
                self.assertEqual(
                    weighted_total(cohort, app_user=app_user, relationship=relationship),
                    expected,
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
            for app_user in (False, True):
                with self.subTest(
                    pre_app_desire=pre_app_desire,
                    support=support,
                    app_user=app_user,
                ):
                    population = weighted_total(
                        cohort,
                        pre_app_desire=pre_app_desire,
                        support=support,
                        app_user=app_user,
                    )
                    followup_desire = weighted_total(
                        cohort,
                        pre_app_desire=pre_app_desire,
                        support=support,
                        app_user=app_user,
                        followup_desire=True,
                    )
                    self.assertEqual(followup_desire / population, probability)

        for app_user in (False, True):
            with self.subTest(app_user=app_user):
                changed = sum(
                    (
                        cell.weight
                        for cell in cohort
                        if cell.app_user == app_user and cell.pre_app_desire != cell.followup_desire
                    ),
                    start=Fraction(),
                )
                self.assertGreater(changed, 0)

    # @spec SPEC-030#REQ-001 @spec SPEC-030#REQ-003
    # @adr ADR-008#DEC-001
    def test_positive_control_shifts_only_app_user_followup_desire(self) -> None:
        diagnostic = load_diagnostic(self)
        null = diagnostic.build_fixture()
        positive = diagnostic.build_fixture(app_user_followup_shift=Fraction(1, 16))

        for pre_app_desire in (False, True):
            for support in ("low", "high"):
                for app_user in (False, True):
                    with self.subTest(
                        pre_app_desire=pre_app_desire,
                        support=support,
                        app_user=app_user,
                    ):
                        filters = {
                            "pre_app_desire": pre_app_desire,
                            "support": support,
                            "app_user": app_user,
                        }
                        null_population = weighted_total(null, **filters)
                        positive_population = weighted_total(positive, **filters)
                        self.assertEqual(positive_population, null_population)
                        null_desire = (
                            weighted_total(null, **filters, followup_desire=True) / null_population
                        )
                        positive_desire = (
                            weighted_total(positive, **filters, followup_desire=True)
                            / positive_population
                        )
                        expected_shift = Fraction(1, 16) if app_user else Fraction()
                        self.assertEqual(positive_desire - null_desire, expected_shift)

        for app_user in (False, True):
            for support in ("low", "high"):
                for relationship in ("never_formed", "separated", "stayed_together"):
                    with self.subTest(
                        app_user=app_user,
                        support=support,
                        relationship=relationship,
                    ):
                        self.assertEqual(
                            weighted_total(
                                positive,
                                app_user=app_user,
                                support=support,
                                relationship=relationship,
                            ),
                            weighted_total(
                                null,
                                app_user=app_user,
                                support=support,
                                relationship=relationship,
                            ),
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
    def test_module_dispatch_writes_the_null_report_and_exits_successfully(self) -> None:
        module_name = "nativity.dating_null"
        stdout = StringIO()
        # Match a fresh interpreter even if another test already imported the diagnostic.
        with patch.dict(sys.modules), patch.object(sys, "stdout", stdout):
            sys.modules.pop(module_name, None)
            with self.assertRaises(SystemExit) as exited:
                runpy.run_module(module_name, run_name="__main__", alter_sys=True)

        self.assertEqual(exited.exception.code, 0)
        report = json.loads(stdout.getvalue())
        self.assertIs(report["null_recovered"], True)
        self.assertEqual(len(report["comparisons"]), 3)

    # @spec SPEC-030#REQ-003 @adr ADR-008#DEC-003
    def test_main_writes_the_null_report_as_percentage_points(self) -> None:
        diagnostic = load_diagnostic(self)
        stdout = StringIO()

        status = diagnostic.main(stdout=stdout)

        self.assertEqual(status, 0)
        report = json.loads(stdout.getvalue())
        self.assertIs(report["null_recovered"], True)
        rows = {row["population"]: row for row in report["comparisons"]}
        self.assertEqual(set(rows), {"start_cohort", "formed_couple", "stayed_together"})
        expected = {
            "start_cohort": (1024, 1024, 25.0, 0.0, 0.0),
            "formed_couple": (640, 384, 70 / 3, -5 / 3, 0.0),
            "stayed_together": (320, 256, 21.25, -3.75, 0.0),
        }
        for population, values in expected.items():
            app_users, nonusers, raw, desire_adjusted, joint_adjusted = values
            with self.subTest(population=population):
                row = rows[population]
                self.assertEqual(row["app_users"], app_users)
                self.assertEqual(row["nonusers"], nonusers)
                self.assertAlmostEqual(row["raw_gap_pp"], raw)
                self.assertAlmostEqual(row["desire_adjusted_gap_pp"], desire_adjusted)
                self.assertAlmostEqual(row["joint_adjusted_gap_pp"], joint_adjusted)

    # @spec SPEC-030#REQ-003 @adr ADR-008#DEC-003
    def test_main_returns_failure_when_a_joint_standardized_gap_is_nonzero(self) -> None:
        diagnostic = load_diagnostic(self)
        positive = diagnostic.analyze(
            diagnostic.build_fixture(app_user_followup_shift=Fraction(1, 16))
        )
        stdout = StringIO()

        with patch.object(diagnostic, "analyze", return_value=positive):
            status = diagnostic.main(stdout=stdout)

        self.assertEqual(status, 1)
        report = json.loads(stdout.getvalue())
        self.assertIs(report["null_recovered"], False)


if __name__ == "__main__":
    unittest.main()
