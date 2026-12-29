import unittest

from nativity.flow_people import Config
from nativity.history import pick
from nativity.migration import eligible, pooled, quota, sample


class HistoricTests(unittest.TestCase):
    def test_restarts(self) -> None:
        # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
        for year in (2016, 2020):
            Config(start=year, opening=f"SE{year}", family={}, migration="given", years=2025 - year)
            with self.assertRaises(ValueError):
                Config(
                    start=year, opening=f"SE{year}", family={}, migration="given", years=2026 - year
                )

    def test_calendar(self) -> None:
        # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
        cfg = Config(start=2012, opening="SE2012", family={}, migration="given", years=12)
        self.assertEqual(cfg.start, 2012)
        self.assertFalse(eligible(2012.2, 2012.25, 0.25))
        self.assertTrue(eligible(2012.0, 2012.25, 0.25))
        # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
        Config(start=2012, opening="SE2012", family={}, migration="given", years=13)
        with self.assertRaises(ValueError):
            Config(start=2012, opening="SE2012", family={}, migration="given", years=14)
        with self.assertRaises(ValueError):
            Config(
                start=2012,
                opening="SE2012",
                family={},
                migration="given",
                shocks=[dict(name="wave", start=2012, end=2013, immigrate=3)],
            )
        self.assertEqual(sum(quota(102, 1, 4, i) for i in range(4)), 102)
        self.assertEqual(sum(quota(10000, 0.001, 12, i) for i in range(12)), 10)
        self.assertEqual(
            sample([(4, False, 3), (6, True, 1)], 4, 0.3), [(4, False)] * 3 + [(6, True)]
        )

    def test_pooled(self) -> None:
        # @spec SPEC-050#REQ-002 @adr ADR-024#DEC-002
        data: dict[tuple[int, str], list[tuple[int, bool, float]]] = {
            (y, "immigrants"): [(22, True, 4 * (y - 2011))] for y in range(2012, 2016)
        }
        data[2016, "immigrants"] = [(22, True, 500)]
        self.assertEqual(pooled(data, "immigrants"), [(22, True, 10.0)])

    def test_train_only(self) -> None:
        # @spec SPEC-050#REQ-002 @adr ADR-024#DEC-002
        with self.assertRaises(ValueError):
            pick([dict(year=2016, attempt=0.18, seed=301)], {})
