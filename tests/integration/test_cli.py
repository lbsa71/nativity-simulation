import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from nativity.inputs import START_YEAR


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
