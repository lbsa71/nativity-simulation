import unittest

from nativity.catch_up import envelope, profile


class CatchUpTests(unittest.TestCase):
    def test_follow_up(self) -> None:
        # @spec SPEC-058#REQ-001 @adr ADR-032#DEC-001
        rows = {2022: {"w14": 10}, 2023: {"w15": 10, "b15": 2}, 2024: {"w16": 10, "b16": 3}}
        self.assertEqual(profile(rows, 2008), {15: 0.2, 16: 0.5})

    def test_envelope(self) -> None:
        # @spec SPEC-058#REQ-002 @adr ADR-032#DEC-002
        data = {y: {30: 1.0, 45: 2.0} for y in range(1953, 1958)}
        data[1958] = {30: 0.0, 45: 9.0}
        self.assertEqual(envelope(data, 30, 2002), 1.0)
        self.assertEqual(envelope(data, 30, 2003), 9.0)
        with self.assertRaises(ValueError):
            envelope(data, 30, 2001)
