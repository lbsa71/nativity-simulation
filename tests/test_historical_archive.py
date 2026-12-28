import json
import unittest
from collections import Counter
from io import StringIO
from itertools import product
from pathlib import Path
from typing import Any
from unittest.mock import patch

from nativity import historical_replay
from nativity.historical_archive import (
    CONTROL_FIELDS,
    Transfer,
    audit_archive,
    compare_groups,
    join_series,
    main,
    read_controls,
    read_transfers,
    verify_counts,
)
from nativity.historical_replay import SEXES, AgeTable, Flow, Observation


class HistoricalArchiveTests(unittest.TestCase):
    # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
    def test_equal_net_change_does_not_hide_wrong_gross_counts(self) -> None:
        with self.assertRaisesRegex(ValueError, "1967.*births"):
            verify_counts(
                {"births": 7, "deaths": 4},
                {"births": 6, "deaths": 3},
                "1967 sex 1",
            )

    # @spec SPEC-033#REQ-002 @adr ADR-010#DEC-002
    def test_compares_at_common_bounds_and_retains_published_bounds(self) -> None:
        groups = [Transfer(5, 8, "registry_in", 6), Transfer(5, 9, "registry_out", 4)]
        observed = Counter({("1", 5): 20, ("1", 9): 10, ("1", 10): 8})
        implied = Counter({("1", 5): 17, ("1", 9): 10, ("1", 10): 7})
        rows = compare_groups("1", observed, implied, groups, 12)

        self.assertEqual(
            [(row.age_start, row.age_end) for row in rows], [(0, 4), (5, 9), (10, None)]
        )
        self.assertEqual(rows[1].transfers, groups)
        self.assertEqual([row.adjusted_residual for row in rows], [0, 1, 1])

    # @spec SPEC-033#REQ-002 @adr ADR-010#DEC-002
    def test_rejects_overlap_within_one_direction(self) -> None:
        with self.assertRaisesRegex(ValueError, "Overlapping"):
            compare_groups(
                "1",
                Counter(),
                Counter(),
                [Transfer(0, 4, "registry_in", 1), Transfer(4, 8, "registry_in", 2)],
                12,
            )

    # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
    def test_missing_transfer_count_is_an_input_error(self) -> None:
        header = "year,sex,direction,age_start,age_end,count\n"
        for direction in ("registry_in", "registry_out"):
            for suffix in ("", ","):
                with self.subTest(direction=direction, count_omitted=not suffix):
                    content = f"{header}1967,1,{direction},5,8{suffix}\n"
                    with self.assertRaisesRegex(ValueError, "count"):
                        read_transfers(StringIO(content))

    # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
    def test_missing_transfer_key_is_an_input_error(self) -> None:
        fields = ("year", "sex", "direction", "age_start", "age_end", "count")
        for column, field in enumerate(fields[:-1]):
            with self.subTest(field=field):
                row = ["1967", "1", "registry_in", "5", "8", "0"]
                row[column] = ""
                pattern = "transfer key" if field in ("sex", "direction") else field
                with self.assertRaisesRegex(ValueError, pattern):
                    read_transfers(StringIO(",".join(fields) + "\n" + ",".join(row) + "\n"))

    # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
    def test_command_rejects_missing_duplicate_and_unprinted_zero_register_rows(self) -> None:
        row = "1966,1,registry_in,0,0,0"
        for invalid in ([], [row, row], ["1966,1,registry_in,1,1,0"]):
            with self.subTest(invalid=invalid):
                with patch("sys.stderr", new_callable=StringIO) as stderr:
                    with self.assertRaises(SystemExit) as failure:
                        self.run_command(register_replacement=(row, invalid))
                self.assertEqual(failure.exception.code, 2)
                self.assertIn("published register rows", stderr.getvalue())

    # @spec SPEC-033#REQ-001 @spec SPEC-033#REQ-002 @adr ADR-010#DEC-001 @adr ADR-010#DEC-002
    def test_register_reader_checks_the_full_published_range_and_keeps_each_bound(self) -> None:
        rows = ["year,sex,direction,age_start,age_end,count"]
        for year, sex, direction, start in product(
            (1966, 1967), SEXES, ("registry_in", "registry_out"), range(0, 90, 5)
        ):
            end = 8 if (year, direction, start) == (1967, "registry_in", 5) else start + 4
            rows.append(f"{year},{sex},{direction},{start},{end},0")
        observed = read_transfers(StringIO("\n".join(rows)))
        self.assertEqual(sum(map(len, observed.values())), 144)
        for sex in SEXES:
            groups = observed[1967, sex]
            self.assertIn(Transfer(5, 8, "registry_in", 0), groups)
            self.assertNotIn(Transfer(5, 9, "registry_in", 0), groups)
            self.assertIn(Transfer(5, 9, "registry_out", 0), groups)
        missing = rows.copy()
        missing.remove("1966,2,registry_in,80,84,0")
        with self.assertRaisesRegex(ValueError, "published register rows"):
            read_transfers(StringIO("\n".join(missing)))

    # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
    def test_control_reader_requires_every_count(self) -> None:
        for field, by_sex in product(CONTROL_FIELDS, (False, True)):
            with self.subTest(field=field, by_sex=by_sex):
                header = ("year,sex," if by_sex else "year,") + ",".join(CONTROL_FIELDS)
                key = "1967,1" if by_sex else "1967"
                counts = ",".join("" if col == field else "0" for col in CONTROL_FIELDS)
                with self.assertRaisesRegex(ValueError, field):
                    read_controls(StringIO(f"{header}\n{key},{counts}\n"), by_sex=by_sex)

    # @spec SPEC-033#REQ-002 @adr ADR-010#DEC-002
    def test_rejects_a_transfer_interval_that_splits_the_open_age(self) -> None:
        with self.assertRaisesRegex(ValueError, "Invalid transfer bounds"):
            compare_groups("1", Counter(), Counter(), [Transfer(75, 84, "registry_in", 1)], 80)

    # @spec SPEC-033#REQ-001 @spec SPEC-033#REQ-002 @adr ADR-010#DEC-001 @adr ADR-010#DEC-002
    def test_ages_and_adjusts_both_years_against_separate_controls(self) -> None:
        flows: tuple[Flow, ...] = ((6, 0, 0, 0), (0, 1, 0, 0), (0, 0, 3, 1), (0, 2, 0, 0))
        archive = {
            year: AgeTable(
                3,
                {
                    (sex, age): Observation(count, flows[age] if year > 1965 else None)
                    for sex in SEXES
                    for age, count in enumerate(stock)
                },
            )
            for year, stock in ((1965, (5, 9, 3, 4)), (1966, (6, 6, 10, 5)), (1967, (6, 7, 7, 13)))
        }
        by_sex = {
            (year, sex): dict(
                opening=opening,
                observed=closing,
                births=6,
                deaths=3,
                immigration=3,
                emigration=1,
                registry_in=2,
                registry_out=1,
            )
            for year, opening, closing in ((1966, 21, 27), (1967, 27, 33))
            for sex in SEXES
        }
        national = {
            (year, ""): {k: 2 * v for k, v in by_sex[year, "1"].items()} for year in (1966, 1967)
        }
        transfers = {
            key: [Transfer(0, 1, "registry_in", 2), Transfer(2, 2, "registry_out", 1)]
            for key in by_sex
        }

        report = audit_archive(archive, transfers, by_sex, national)
        self.assertEqual(
            [row["adjusted_continuous_population"] for row in report], [27, 27, 33, 33]
        )
        self.assertEqual(
            report[0]["groups"],
            [
                dict(
                    age_start=0,
                    age_end=1,
                    observed_population=12,
                    implied_before_transfers=10,
                    transfers=[dict(age_start=0, age_end=1, direction="registry_in", count=2)],
                    adjusted_residual=0,
                ),
                dict(
                    age_start=2,
                    age_end=2,
                    observed_population=10,
                    implied_before_transfers=11,
                    transfers=[dict(age_start=2, age_end=2, direction="registry_out", count=1)],
                    adjusted_residual=0,
                ),
                dict(
                    age_start=3,
                    age_end=None,
                    observed_population=5,
                    implied_before_transfers=5,
                    transfers=[],
                    adjusted_residual=0,
                ),
            ],
        )
        for field, year in product(CONTROL_FIELDS, (1966, 1967)):
            with self.subTest(field=field, balance="sex", year=year):
                altered = dict(by_sex)
                control = by_sex[year, "2"]
                altered[year, "2"] = control | {field: control[field] + 1}
                with self.assertRaisesRegex(ValueError, f"{year} sex 2.*{field}"):
                    audit_archive(archive, transfers, altered, national)
            with self.subTest(field=field, balance="national", year=year):
                altered = dict(national)
                control = national[year, ""]
                altered[year, ""] = control | {field: control[field] + 1}
                with self.assertRaisesRegex(ValueError, f"{year} national.*{field}"):
                    audit_archive(archive, transfers, by_sex, altered)

        # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
        bad_opening = archive[1965].cells | {("1", 0): Observation(6, None)}
        with self.assertRaisesRegex(ValueError, "1966 sex 1.*opening"):
            audit_archive(archive | {1965: AgeTable(3, bad_opening)}, transfers, by_sex, national)

        # @spec SPEC-033#REQ-002 @adr ADR-010#DEC-002
        moved = transfers | {
            (1966, "1"): [Transfer(2, 2, "registry_in", 2), Transfer(2, 2, "registry_out", 1)]
        }
        misplaced = audit_archive(archive, moved, by_sex, national)[0]
        self.assertEqual(misplaced["adjusted_continuous_population"], 27)
        groups = misplaced["groups"]
        assert isinstance(groups, list)
        self.assertEqual([row["adjusted_residual"] for row in groups], [2, -2, 0])

        # @spec SPEC-033#REQ-002 @adr ADR-010#DEC-002
        bad_closing = archive[1966].cells | {("1", 0): Observation(7, flows[0])}
        adjusted_controls = by_sex | {(1966, "1"): by_sex[1966, "1"] | {"observed": 28}}
        adjusted_national = national | {(1966, ""): national[1966, ""] | {"observed": 55}}
        with self.assertRaisesRegex(ValueError, "1966 sex 1.*carried"):
            audit_archive(
                archive | {1966: AgeTable(3, bad_closing)},
                transfers,
                adjusted_controls,
                adjusted_national,
            )

        # @spec SPEC-033#REQ-002 @adr ADR-010#DEC-002
        for direction, year, sex in product(("registry_in", "registry_out"), (1966, 1967), SEXES):
            altered_rows = [
                Transfer(
                    row.age_start,
                    row.age_end,
                    row.direction,
                    row.count + (row.direction == direction),
                )
                for row in transfers[year, sex]
            ]
            with self.subTest(unreconciled_direction=direction, year=year, sex=sex):
                with patch("nativity.historical_archive.compare_groups") as compare:
                    with self.assertRaisesRegex(ValueError, f"{year} sex {sex}.*{direction}"):
                        audit_archive(
                            archive, transfers | {(year, sex): altered_rows}, by_sex, national
                        )
                self.assertEqual(compare.call_count, 2 * (year - 1966) + SEXES.index(sex))

    # @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
    def test_join_preserves_archived_flows_and_checks_cells(self) -> None:
        earlier = AgeTable(
            1, {("1", 0): Observation(10, (4, 0, 0, 0)), ("1", 1): Observation(9, (0, 1, 0, 0))}
        )
        archive = dict.fromkeys((1965, 1966, 1967), earlier)
        stock_only = AgeTable(1, {("1", 0): Observation(10, None), ("1", 1): Observation(9, None)})
        later = {1967: stock_only, 1968: stock_only}
        self.assertIs(join_series(archive, later)[1967], earlier)
        self.assertIs(join_series(archive, later)[1968], stock_only)

        later[1967] = AgeTable(1, {("1", 0): Observation(9, None), ("1", 1): Observation(10, None)})
        with self.assertRaisesRegex(ValueError, "1967 stock cells differ"):
            join_series(archive, later)

    # @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
    def test_join_checks_equal_stock_by_age_for_each_sex(self) -> None:
        stock = {
            (sex, age): Observation(count, None)
            for sex in SEXES
            for age, count in ((0, 10), (1, 9))
        }
        archive = dict.fromkeys((1965, 1966, 1967), AgeTable(1, stock))
        for sex in SEXES:
            with self.subTest(sex=sex):
                swapped = stock | {(sex, 0): Observation(9, None), (sex, 1): Observation(10, None)}
                with self.assertRaisesRegex(ValueError, "1967 stock cells differ"):
                    join_series(archive, {1967: AgeTable(1, swapped)})

    # @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
    def test_command_reports_all_completed_trajectories_and_residuals(self) -> None:
        status, content = self.run_command()
        self.assertEqual(status, 0)
        self.assertIn("Reference date unconfirmed", content["1966_migration_age_basis"])
        for key, start, residual, age_error in (
            ("gross_replay", 1966, -4, 1.0),
            ("1967_start_gross_replay", 1967, -2, 0.5),
            ("1968_start_gross_replay", 1968, 0, 0.0),
        ):
            with self.subTest(start=start):
                report = content[key]
                self.assertEqual(report["start_year"], start)
                self.assertEqual(report["end_year"], 1999)
                self.assertEqual(report["open_age"], 1)
                self.assertIsNone(report["stopped"])
                self.assertEqual([row["year"] for row in report["years"]], list(range(start, 2000)))
                self.assertEqual(report["years"][-1]["observed_population"], 230)
                self.assertEqual(
                    report["years"][-1]["continuous"],
                    {
                        "implied_population": 230 - residual,
                        "residual": residual,
                        "cell_mae": age_error,
                    },
                )
        self.assertEqual(
            [row["adjusted_continuous_population"] for row in content["archive_balances"]],
            [17, 17, 19, 19],
        )

    # @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
    def test_command_reports_a_stopped_trajectory_and_nonzero_status(self) -> None:
        status, content = self.run_command(stop_year=1990)
        self.assertEqual(status, 1)
        for key in ("gross_replay", "1967_start_gross_replay", "1968_start_gross_replay"):
            report = content[key]
            self.assertEqual(
                report["stopped"],
                {
                    "year": 1990,
                    "cells": [{"age": 0, "sex": sex, "implied": -1} for sex in SEXES],
                },
            )
            self.assertIsNone(report["years"][-1]["continuous"])
            self.assertEqual(report["years"][-1]["one_year"]["residual"], 0)

    # @spec SPEC-033#REQ-002 @spec SPEC-033#REQ-003 @adr ADR-010#DEC-002 @adr ADR-010#DEC-003
    def test_register_transfers_cannot_change_any_gross_age_report(self) -> None:
        _, baseline = self.run_command()
        _, changed = self.run_command(registry_in=7)
        for key in ("gross_replay", "1967_start_gross_replay", "1968_start_gross_replay"):
            self.assertEqual(baseline[key], changed[key])
        group = changed["archive_balances"][0]["groups"][0]
        self.assertEqual(
            group["transfers"],
            [
                {"age_start": 0, "age_end": 0, "direction": "registry_in", "count": 7},
                {"age_start": 0, "age_end": 0, "direction": "registry_out", "count": 8},
            ],
        )
        self.assertEqual(group["adjusted_residual"], 0)

    # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
    def test_command_rejects_blank_and_inconsistent_archive_counts(self) -> None:
        fields = enumerate(("population", "births", "deaths", "immigration", "emigration"), 3)
        open_stock = {1966: 15, 1967: 17}
        for year, sex, age, (column, field) in product((1966, 1967), SEXES, ("0", "1+"), fields):
            population = 2 if age == "0" else open_stock[year]
            births = 3 if age == "0" else 0
            counts = [str(year), sex, age, str(population), str(births), "0", "0", "0"]
            for value in ("", str(int(counts[column]) + 1)):
                row = counts.copy()
                row[column] = value
                with self.subTest(year=year, sex=sex, age=age, field=field, value=value):
                    with patch("sys.stderr", new_callable=StringIO) as stderr:
                        with self.assertRaises(SystemExit) as failure:
                            self.run_command(archive_replacement=(",".join(counts), ",".join(row)))
                    self.assertEqual(failure.exception.code, 2)
                    diagnostic = "observed" if field == "population" and value else field
                    self.assertIn(diagnostic, stderr.getvalue().lower())

        for sex, (age, population) in product(SEXES, (("0", 5), ("1+", 10))):
            with self.subTest(blank_opening_population_sex=sex, age=age):
                with patch("sys.stderr", new_callable=StringIO) as stderr:
                    with self.assertRaises(SystemExit) as failure:
                        self.run_command(
                            archive_replacement=(
                                f"1965,{sex},{age},{population},,,,",
                                f"1965,{sex},{age},,,,,",
                            )
                        )
                self.assertEqual(failure.exception.code, 2)
                self.assertIn("population", stderr.getvalue())

        for year, sex, age in product((1966, 1967), SEXES, ("0", "1+")):
            population = 2 if age == "0" else open_stock[year]
            births = 3 if age == "0" else 0
            with self.subTest(all_flow_fields_blank=year, sex=sex, age=age):
                with patch("sys.stderr", new_callable=StringIO) as stderr:
                    with self.assertRaises(SystemExit) as failure:
                        self.run_command(
                            archive_replacement=(
                                f"{year},{sex},{age},{population},{births},0,0,0",
                                f"{year},{sex},{age},{population},,,,",
                            )
                        )
                self.assertEqual(failure.exception.code, 2)
                self.assertIn("Missing flow counts", stderr.getvalue())

    # @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
    def test_original_command_retains_its_default_1968_entry_point(self) -> None:
        status, report = self.run_command(original=True)
        self.assertEqual(status, 0)
        self.assertEqual(report["start_year"], 1968)
        self.assertEqual(report["years"][0]["year"], 1968)
        self.assertEqual(report["years"][-1]["continuous"]["residual"], 0)
        self.assertEqual(report, self.run_command()[1]["1968_start_gross_replay"])

    # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
    def test_command_rejects_flow_counts_in_the_archive_opening_stock(self) -> None:
        with patch("sys.stderr", new_callable=StringIO) as stderr:
            with self.assertRaises(SystemExit) as failure:
                self.run_command(archive_replacement=("1965,1,0,5,,,,", "1965,1,0,5,0,0,0,0"))
        self.assertEqual(failure.exception.code, 2)
        self.assertIn("1965 opening stock must have blank flows", stderr.getvalue())

        fields = enumerate(("births", "deaths", "immigration", "emigration"))
        for (index, field), sex, (age, population), amount in product(
            fields, SEXES, (("0", 5), ("1+", 10)), ("0", "7")
        ):
            values = [""] * 4
            values[index] = amount
            base = f"1965,{sex},{age},{population},"
            row = base + ",".join(values)
            with self.subTest(populated_opening_field=field, sex=sex, age=age, amount=amount):
                with patch("sys.stderr", new_callable=StringIO):
                    with self.assertRaises(SystemExit) as failure:
                        self.run_command(archive_replacement=(base + ",,,", row))
                self.assertEqual(failure.exception.code, 2)

    # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
    def test_command_rejects_a_missing_archive_population_header(self) -> None:
        header = "year,sex,age,population,births,deaths,immigration,emigration"
        with patch("sys.stderr", new_callable=StringIO) as stderr:
            with self.assertRaises(SystemExit) as failure:
                self.run_command(archive_replacement=(header, header.replace("population,", "")))
        self.assertEqual(failure.exception.code, 2)
        self.assertIn("Missing required CSV columns: population", stderr.getvalue())

    # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
    # @spec SPEC-033#REQ-002 @spec SPEC-033#REQ-003 @adr ADR-010#DEC-002 @adr ADR-010#DEC-003
    def run_command(
        self,
        stop_year: int | None = None,
        registry_in: int = 0,
        original: bool = False,
        archive_replacement: tuple[str, str] | None = None,
        register_replacement: tuple[str, list[str]] | None = None,
    ) -> tuple[int, dict[str, Any]]:
        age_fields = "year,sex,age,population,births,deaths,immigration,emigration"
        register = ["year,sex,direction,age_start,age_end,count"]
        sex_controls = ["year,sex," + ",".join(CONTROL_FIELDS)]
        national_controls = ["year," + ",".join(CONTROL_FIELDS)]
        archive = [age_fields]
        later = [age_fields]
        national = ["year,population,births,deaths,immigration,emigration"]
        # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
        for sex in SEXES:
            archive.extend((f"1965,{sex},0,5,,,,", f"1965,{sex},1+,10,,,,"))
        registry_out = registry_in + 1
        for year, opening, closing in ((1966, 15, 17), (1967, 17, 19)):
            for sex in SEXES:
                archive.extend((f"{year},{sex},0,2,3,0,0,0", f"{year},{sex},1+,{opening},0,0,0,0"))
                register.extend(
                    (
                        f"{year},{sex},registry_in,0,0,{registry_in}",
                        f"{year},{sex},registry_out,0,0,{registry_out}",
                    )
                )
                sex_controls.append(
                    f"{year},{sex},{opening},3,0,0,0,{registry_in},{registry_out},{closing}"
                )
            national_controls.append(
                f"{year},{2 * opening},6,0,0,0,{2 * registry_in},{2 * registry_out},{2 * closing}"
            )
        national.append("1967,38,6,0,0,0")
        for sex in SEXES:
            later.extend((f"1967,{sex},0,2,,,,", f"1967,{sex},1+,17,,,,"))
        for year in range(1968, 2000):
            opening = 19 + 3 * (year - 1968)
            deaths = 4 if year == stop_year else 0
            for sex in SEXES:
                later.extend(
                    (f"{year},{sex},0,3,3,{deaths},0,0", f"{year},{sex},1+,{opening},0,0,0,0")
                )
            national.append(f"{year},{2 * (opening + 3)},6,{2 * deaths},0,0")

        files = {
            "scb-age-sex-1965-1967.csv": archive,
            "scb-register-age-groups-1966-1967.csv": register,
            "scb-sex-1966-1967-adjustments.csv": sex_controls,
            "scb-national-1958-1967-adjustments.csv": national_controls,
            "scb-age-sex-1967-1999.csv": later,
            "scb-national-1967-1999.csv": national,
        }
        if archive_replacement:
            index = archive.index(archive_replacement[0])
            archive[index] = archive_replacement[1]
        if register_replacement:
            index = register.index(register_replacement[0])
            register[index : index + 1] = register_replacement[1]

        def open_fixture(path: Path, **_kwargs: str) -> StringIO:
            return StringIO("\n".join(files[path.name]))

        with (
            patch("nativity.historical_archive.Path.open", autospec=True, side_effect=open_fixture),
            patch("sys.argv", ["historical_archive"]),
            patch("sys.stdout", new_callable=StringIO) as stdout,
            patch("nativity.historical_archive.PUBLISHED_REGISTER_BANDS", ((0, 0),)),
        ):
            status = historical_replay.main() if original else main()
        return status, json.loads(stdout.getvalue())
