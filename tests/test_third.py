"""Third-birth cohort and censoring checks."""

import unittest

from nativity.third_data import progression, signal, standard
from nativity.third_panel import check_censoring, contrast
from nativity.third_queue import Queue


def all_draw(n: int, p: float) -> int:
    # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
    return round(n * p)


class ThirdTests(unittest.TestCase):
    def test_calendar(self) -> None:
        # @spec SPEC-077#REQ-001 @adr ADR-051#DEC-001
        data = {m: 40.0 if m <= 9 else 20.0 for m in range(5, 40)}
        self.assertAlmostEqual(signal(data, 2022), 0.1)
        self.assertAlmostEqual(signal(data, 2023), 0.2)
        self.assertAlmostEqual(signal(data, 2022, 12), 0.05)
        del data[13]
        with self.assertRaises(ValueError):
            signal(data, 2022)

    def test_evidence(self) -> None:
        # @spec SPEC-077#REQ-001 @adr ADR-051#DEC-001
        self.assertEqual(progression(100, 30), 0.3)
        with self.assertRaises(ValueError):
            progression(20, 30)
        self.assertEqual(standard([0.1, 0.2], [100.0, 50.0]), 20.0)
        with self.assertRaises(ValueError):
            standard([0.1], [100.0, 50.0])

    def test_return_once(self) -> None:
        # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
        q = Queue({2022: 0.4}, 2, 1.0, all_draw)
        self.assertEqual(q.draw(2022, 33, 3, 100, 0.5, all_draw), 30)
        self.assertEqual(q.draw(2023, 34, 4, 70, 1.0, all_draw), 50)
        self.assertEqual(q.draw(2024, 35, 5, 20, 0.0, all_draw), 20)
        self.assertEqual(q.draw(2025, 36, 6, 0, 1.0, all_draw), 0)
        self.assertFalse(q.pending)

    def test_merged_and_stopped(self) -> None:
        # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
        q = Queue({2022: 1.0}, 1, 0.5, all_draw)
        for d in (6, 7):
            self.assertEqual(q.draw(2022, 38, d, 100, 1.0, all_draw), 0)
        self.assertEqual(q.draw(2023, 39, 7, 200, 1.0, all_draw), 100)
        self.assertEqual(q.draw(2024, 40, 7, 90, 1.0, all_draw), 0)
        self.assertEqual(q.stats[2024, "exit"], 10)
        self.assertEqual(q.draw(2024, 40, 2, 40, 1.0, all_draw), 40)

    def test_exit(self) -> None:
        # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
        q = Queue({2022: 1.0}, 2, 1.0, all_draw)
        self.assertEqual(q.draw(2022, 55, 7, 5, 1.0, all_draw), 0)
        self.assertEqual(q.stats[2022, "exit"], 5)
        self.assertFalse(q.pending)

    def test_contrasts(self) -> None:
        # @spec SPEC-077#REQ-003 @adr ADR-051#DEC-003
        self.assertEqual(contrast([5.0, 6.0], [3.0, 4.0]), (2.0, 0.0))
        with self.assertRaises(ValueError):
            contrast([1.0], [1.0, 2.0])
        paths = {("third", "2022"): [3.0, 4.0]}
        check_censoring(paths, paths)
        with self.assertRaises(ValueError):
            check_censoring(paths, {("third", "2022"): [4.0, 3.0]})
