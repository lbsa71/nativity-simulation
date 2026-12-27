import csv
import subprocess
import sys
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from nativity.fertility import reproduce
from nativity.inputs import START_YEAR, Scenario, conditions, motivation_share
from nativity.population import FemaleState, Population, advance
from nativity.simulation import simulate


class FertilityTests(unittest.TestCase):
    def test_partner_gate_and_separate_default_path(self) -> None:
        period = conditions(START_YEAR, Scenario.A)
        no_formation = replace(period, partner_formation=0.0, separation=0.0)
        _, stats = reproduce({FemaleState(28): 100.0}, no_formation)
        self.assertEqual(stats[28].births, 0.0)

        women = {FemaleState(28, motivated=True, partnered=True): 100.0}
        updated, stats = reproduce(women, no_formation)
        age = stats[28]
        self.assertGreater(age.planned_births, 0.0)
        self.assertGreater(age.default_births, 0.0)
        self.assertAlmostEqual(age.births, age.first_births)
        self.assertAlmostEqual(age.births, sum(n for s, n in updated.items() if s.parity == 1))
        self.assertAlmostEqual(sum(updated.values()), 100.0)
        self.assertLessEqual(age.planned_births, age.conceptions)
        self.assertLessEqual(age.conceptions, age.attempts)
        self.assertLessEqual(age.attempts, age.intending)
        self.assertLessEqual(age.intending, age.joint_willing)
        self.assertLessEqual(age.joint_willing, min(age.desiring, age.partnered))

        _, without_default = reproduce(women, replace(no_formation, default_hazard=0.0))
        self.assertEqual(without_default[28].default_births, 0.0)
        self.assertEqual(without_default[28].planned_births, age.planned_births)

    def test_scenario_changes_apply_to_their_own_mechanisms(self) -> None:
        year = 2025
        baseline = conditions(year, Scenario.A)
        childfree = conditions(year, Scenario.B)
        default = conditions(year, Scenario.C)
        self.assertGreater(childfree.childfree_value, baseline.childfree_value)
        self.assertEqual(childfree, replace(baseline, childfree_value=childfree.childfree_value))
        self.assertLess(default.default_hazard, baseline.default_hazard)
        self.assertEqual(default, replace(baseline, default_hazard=default.default_hazard))
        self.assertEqual(motivation_share(year, Scenario.B), motivation_share(year, Scenario.A))
        self.assertEqual(motivation_share(year, Scenario.C), motivation_share(year, Scenario.A))
        self.assertLess(motivation_share(year, Scenario.D), motivation_share(year, Scenario.A))


class PopulationTests(unittest.TestCase):
    def test_aging_open_age_group_and_births_without_other_flows(self) -> None:
        initial = Population(
            {FemaleState(14): 20.0, FemaleState(49, parity=2): 10.0}, {99: 15.0, 100: 5.0}
        )
        period = replace(
            conditions(START_YEAR, Scenario.A),
            mortality_scale=0.0,
            immigration_rate=0.0,
            emigration_rate=0.0,
        )
        population, flows, cohort = advance(initial, 10.0, START_YEAR, Scenario.A, period)
        self.assertEqual(flows.deaths + flows.immigrants + flows.emigrants, 0.0)
        self.assertAlmostEqual(population.total, 60.0)
        self.assertAlmostEqual(population.women_by_age()[0] + population.men[0], 10.0)
        self.assertAlmostEqual(population.women_by_age()[15], 20.0)
        self.assertGreater(population.women[FemaleState(15, motivated=True)], 0.0)
        self.assertEqual(population.women[FemaleState(50)], 10.0)
        self.assertEqual(population.men[100], 20.0)
        self.assertEqual(cohort.birth_year, START_YEAR - 50)
        self.assertEqual(cohort.mean_births, 2.0)
        self.assertEqual(cohort.childless_share, 0.0)

    def test_repeated_run_reconciles_population_and_fertility_outputs(self) -> None:
        first = list(simulate(Scenario.D, START_YEAR + 2))
        self.assertEqual(first, list(simulate(Scenario.D, START_YEAR + 2)))
        self.assertEqual(len(first), 3)
        for result in first:
            annual = result.annual
            self.assertAlmostEqual(annual.births, sum(a.births for a in result.fertility.values()))
            self.assertAlmostEqual(annual.tfr, sum(a.asfr for a in result.fertility.values()))
            self.assertAlmostEqual(annual.births, annual.planned_births + annual.default_births)
            self.assertAlmostEqual(
                annual.population_end,
                annual.population_start
                + annual.births
                - annual.deaths
                + annual.immigrants
                - annual.emigrants,
            )
            self.assertAlmostEqual(
                annual.population_end, annual.ages_0_14 + annual.ages_15_64 + annual.ages_65_plus
            )
            self.assertGreater(annual.deaths, 0.0)
            self.assertGreater(annual.immigrants, 0.0)
            self.assertGreater(annual.emigrants, 0.0)
        self.assertEqual(first[0].annual.population_end, first[1].annual.population_start)


class CommandTests(unittest.TestCase):
    def test_cli_writes_readable_scenario_tables(self) -> None:
        with tempfile.TemporaryDirectory() as work_path:
            output = Path(work_path) / "scenario output"
            subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "nativity",
                    "--scenario",
                    "A",
                    "--scenario",
                    "C",
                    "--end-year",
                    str(START_YEAR),
                    "--output-dir",
                    str(output),
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            with (output / "annual.csv").open(newline="", encoding="utf-8") as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(
                [(row["scenario"], row["year"]) for row in rows],
                [("A", str(START_YEAR)), ("C", str(START_YEAR))],
            )
            self.assertGreater(float(rows[0]["births"]), 0.0)
            for name in ("fertility_by_age.csv", "completed_cohorts.csv", "population_by_age.csv"):
                self.assertGreater((output / name).stat().st_size, 0)
