import unittest

from nativity.fertility import AgeFertility


class BirthReportingTests(unittest.TestCase):
    # @spec SPEC-001#REQ-001 @adr ADR-001#DEC-001
    def test_age_total_sums_both_pathways_and_preserves_fractions(self) -> None:
        reports = (
            (2.5, 1.125, 3.625),
            (2.5, 0.0, 2.5),
            (0.0, 1.125, 1.125),
            (0.0, 0.0, 0.0),
        )
        for planned, default, total in reports:
            with self.subTest(planned=planned, default=default):
                stats = AgeFertility(planned_births=planned, default_births=default)
                self.assertEqual(stats.births, total)

    # @spec SPEC-001#REQ-001 @adr ADR-001#DEC-001
    def test_age_total_follows_changes_to_each_component(self) -> None:
        stats = AgeFertility(planned_births=2.5, default_births=1.125)
        self.assertEqual(stats.births, 3.625)
        stats.planned_births = 0.5
        self.assertEqual(stats.births, 1.625)
        stats.default_births = 0.0
        self.assertEqual(stats.births, 0.5)
