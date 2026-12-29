import unittest

from nativity.ancestry import close_kin, survival
from nativity.flow_people import Config


class AncestorTests(unittest.TestCase):
    def test_only_preopening_exposure(self) -> None:
        # @spec SPEC-053#REQ-001 @adr ADR-027#DEC-001
        q = {(True, 30, 1960): 0.10, (True, 31, 1961): 0.20, (True, 32, 1962): 1.0}
        self.assertAlmostEqual(survival(q, True, 30, 1960, 1962) or 0, 0.72)
        self.assertIsNone(survival(q, False, 30, 1960, 1962))
        self.assertTrue(Config(opening="SE2024", family={}).ancestry)
        self.assertFalse(Config().ancestry)
        with self.assertRaises(ValueError):
            Config(ancestry=True)

    def test_known_relatives(self) -> None:
        # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
        self.assertTrue(close_kin(1, {2, 3}, 4, {1, 5}))
        self.assertTrue(close_kin(1, {2, 3}, 4, {3, 5}))
        self.assertFalse(close_kin(1, {2, 3}, 4, {6, 5}))
