import csv
import json
import runpy
import sys
import unittest
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from nativity import historical_replay


def age_csv(*, impossible: bool = False) -> str:
    stream = StringIO()
    writer = csv.writer(stream)
    writer.writerow(
        ("year", "sex", "age", "population", "births", "deaths", "immigration", "emigration")
    )
    for year, stocks in {
        2000: ((10, 20, 30), (17, 25, 40)),
        2001: ((8, 12, 22, 23), (0, 17, 29, 36)),
        2002: ((8, 12, 22, 23), (0, 17, 29, 36)),
    }.items():
        for sex, counts in enumerate(stocks, 1):
            for age, count in enumerate(counts):
                label = f"{age}+" if age == len(counts) - 1 else str(age)
                flows: tuple[int | str, ...] = (0, 0, 0, 0) if year > 2000 else ("", "", "", "")
                if year == 2001 and sex == 1:
                    flows = {
                        0: (8, 1, 2, 1),
                        1: (0, 12 if impossible else 0, 0, 0),
                        2: (0, 3, 1, 0),
                        3: (0, 3, 0, 0),
                    }[age]
                writer.writerow((year, sex, label, count, *flows))
    return stream.getvalue()


NATIONAL = """year,population,births,deaths,immigration,emigration
2000,142,,,,
2001,149,10,4,2,6
2002,147,0,0,0,0
"""


class HistoricalReplayTests(unittest.TestCase):
    # @spec SPEC-031#REQ-001 @spec SPEC-031#REQ-002 @adr ADR-009#DEC-001 @adr ADR-009#DEC-002
    def test_coarsens_open_age_and_separates_replay_modes(self) -> None:
        age_data = historical_replay.read_age_series(StringIO(age_csv()))
        national = historical_replay.read_national_series(StringIO(NATIONAL))
        report = historical_replay.replay(age_data, national, 2001, 2002)

        self.assertEqual(report.open_age, 2)
        first, second = report.years
        self.assertEqual(first.one_year.implied_population, 145)
        self.assertEqual(first.one_year.residual, 2)
        self.assertAlmostEqual(first.one_year.cell_mae, 2 / 6)
        self.assertEqual(first.continuous, first.one_year)
        self.assertEqual(second.one_year.implied_population, 147)
        self.assertEqual(second.one_year.residual, 0)
        self.assertIsNotNone(second.continuous)
        assert second.continuous is not None
        self.assertEqual(second.continuous.implied_population, 145)
        self.assertEqual(second.continuous.residual, 2)
        self.assertIsNone(report.stopped)

        fine = historical_replay.replay(age_data, national, 2002, 2002)
        self.assertEqual(fine.open_age, 3)
        self.assertEqual(fine.years[0].one_year.implied_population, 147)

    # @spec SPEC-031#REQ-003 @adr ADR-009#DEC-002
    def test_compares_each_gross_flow_and_national_balance_separately(self) -> None:
        age_data = historical_replay.read_age_series(StringIO(age_csv()))
        national = historical_replay.read_national_series(StringIO(NATIONAL))
        report = historical_replay.replay(age_data, national, 2001, 2001)
        year = report.years[0]

        self.assertEqual((report.start_year, report.end_year, year.year), (2001, 2001, 2001))
        self.assertEqual(year.observed_population, 147)
        self.assertEqual(year.stock_difference, -2)
        self.assertEqual(
            year.flow_differences, {"births": -2, "deaths": 3, "immigration": 1, "emigration": -5}
        )
        self.assertEqual(year.national_residual, 5)
        self.assertEqual(year.one_year.residual, 2)

    # @spec SPEC-031#REQ-002 @adr ADR-009#DEC-002
    def test_stops_continuous_replay_on_negative_cell_and_keeps_diagnostics(self) -> None:
        age_data = historical_replay.read_age_series(StringIO(age_csv(impossible=True)))
        national = historical_replay.read_national_series(StringIO(NATIONAL))
        report = historical_replay.replay(age_data, national, 2001, 2002)

        self.assertIsNotNone(report.stopped)
        assert report.stopped is not None
        self.assertEqual(report.stopped.year, 2001)
        self.assertEqual(
            [(cell.sex, cell.age, cell.implied) for cell in report.stopped.cells], [("1", 1, -2)]
        )
        self.assertIsNone(report.years[0].continuous)
        self.assertIsNone(report.years[1].continuous)
        self.assertEqual(report.years[1].one_year.implied_population, 147)

    # @spec SPEC-031#REQ-001 @adr ADR-009#DEC-001
    def test_rejects_duplicate_and_missing_cells_and_flow_values(self) -> None:
        complete = age_csv().splitlines()
        for rows, reason in (
            (complete + [complete[-1]], "Duplicate"),
            (complete[:-1], "complete"),
            (complete[:-1] + [complete[-1][:-1]], "emigration"),
        ):
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, reason):
                historical_replay.read_age_series(StringIO("\n".join(rows)))

    # @spec SPEC-031#REQ-001 @adr ADR-009#DEC-001
    def test_rejects_a_gap_in_the_selected_window(self) -> None:
        age_data = historical_replay.read_age_series(StringIO(age_csv()))
        national = historical_replay.read_national_series(StringIO(NATIONAL))
        del age_data[2001]
        with self.assertRaisesRegex(ValueError, "2001"):
            historical_replay.replay(age_data, national, 2001, 2002)

    # @spec SPEC-031#REQ-001 @adr ADR-009#DEC-001
    def test_rejects_a_missing_national_flow_in_a_replay_year(self) -> None:
        age_data = historical_replay.read_age_series(StringIO(age_csv()))
        national = historical_replay.read_national_series(
            StringIO(NATIONAL.replace("2002,147,0,0,0,0", "2002,147,,,,"))
        )
        with self.assertRaisesRegex(ValueError, "Missing national flow counts in 2002"):
            historical_replay.replay(age_data, national, 2001, 2002)

    # @spec SPEC-031#REQ-003 @adr ADR-009#DEC-002
    def test_module_writes_the_report_on_both_exit_paths(self) -> None:
        name = "nativity.historical_replay"
        argv = [
            name,
            "--start-year",
            "2001",
            "--end-year",
            "2002",
            "--age-data",
            "age.csv",
            "--national-data",
            "national.csv",
        ]
        for impossible in (False, True):
            with self.subTest(impossible=impossible):
                output = StringIO()
                inputs = [StringIO(age_csv(impossible=impossible)), StringIO(NATIONAL)]
                with (
                    patch.dict(sys.modules),
                    patch.object(sys, "argv", argv),
                    patch.object(sys, "stdout", output),
                    patch.object(Path, "open", side_effect=inputs) as opened,
                    self.assertRaises(SystemExit) as exited,
                ):
                    sys.modules.pop(name, None)
                    runpy.run_module(name, run_name="__main__", alter_sys=True)

                self.assertEqual(opened.call_count, 2)
                self.assertEqual(exited.exception.code, int(impossible))
                report = json.loads(output.getvalue())
                self.assertEqual(
                    (report["start_year"], report["end_year"], report["open_age"]), (2001, 2002, 2)
                )
                first, second = report["years"]
                self.assertEqual(first["observed_population"], 147)
                self.assertEqual(first["one_year"]["residual"], 14 if impossible else 2)
                self.assertEqual(first["stock_difference"], -2)
                self.assertEqual(
                    first["flow_differences"],
                    {
                        "births": -2,
                        "deaths": 15 if impossible else 3,
                        "immigration": 1,
                        "emigration": -5,
                    },
                )
                self.assertEqual(first["national_residual"], 5)
                self.assertEqual(second["one_year"]["residual"], 0)
                if impossible:
                    self.assertEqual(
                        report["stopped"],
                        {
                            "year": 2001,
                            "cells": [{"sex": "1", "age": 1, "implied": -2}],
                        },
                    )
                    self.assertIsNone(second["continuous"])
                else:
                    self.assertIsNone(report["stopped"])
                    self.assertEqual(second["continuous"]["residual"], 2)
