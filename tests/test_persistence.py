import unittest

from nativity.convergence import entrant, follow_up, panel_jobs
from nativity.flow_people import Person


class PersistenceTests(unittest.TestCase):
    def test_replication(self) -> None:
        # @spec SPEC-056#REQ-001 @adr ADR-030#DEC-001
        self.assertEqual(len(panel_jobs(False)), 112)
        self.assertEqual(panel_jobs(False)[0], (501, "base"))
        jobs = panel_jobs(True)
        self.assertEqual(len(jobs), 64)
        self.assertEqual(jobs[:2], [(601, "high"), (601, "low")])
        self.assertEqual(jobs[-1], (632, "low"))

    def test_entrant(self) -> None:
        # @spec SPEC-056#REQ-001 @adr ADR-030#DEC-001
        women = [
            Person(i, 0, True, "city", 0, {}, {}, 0, first_age=a)
            for i, a in enumerate((0, 22, 44.99, 45))
        ]
        self.assertFalse(entrant(women[0], 17.999))
        self.assertTrue(entrant(women[0], 18))
        self.assertFalse(entrant(women[0], 18.25))
        self.assertEqual(follow_up(women, 210), dict(entrants=4, mothers=2))
        self.assertEqual(follow_up(women, 240), dict(entrants=None, mothers=None))
