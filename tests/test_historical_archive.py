import unittest
from collections import Counter
from io import StringIO

from nativity.historical_archive import (
    Transfer,
    audit_archive,
    compare_groups,
    join_series,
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
        content = "year,sex,direction,age_start,age_end,count\n1967,1,registry_in,5,8,\n"
        with self.assertRaisesRegex(ValueError, "count"):
            read_transfers(StringIO(content))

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
        national[1967, ""]["emigration"] += 1
        with self.assertRaisesRegex(ValueError, "1967 national.*emigration"):
            audit_archive(archive, transfers, by_sex, national)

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
