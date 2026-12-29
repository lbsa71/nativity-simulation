import unittest

from nativity.naming import NameBook, Tables, combine


class NamingTests(unittest.TestCase):
    def setUp(self) -> None:
        # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
        self.tables = {
            "F": {"1990": {"Alva": 9}, "1991": {"Liv": 7}},
            "M": {"1990": {"Bo": 6}},
            "S": {"1990": {"Berg": 1}},
        }
        self.custom = {
            "traditions": {"FI": {"F": {"Aino": 1}, "M": {"Eero": 1}, "S": {"Laine": 1}}},
            "immigrant": {"FI": 1},
            "change": 1.0,
        }

    def test_scb_numeric_and_duplicates(self) -> None:
        # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
        a: Tables = {}
        combine(
            a,
            "BE0001T05AR",
            {"20Alice": "Alice", "2Alice": "Alice ", "2Liv": "Liv"},
            [
                {"key": ["2Alice", "2021"], "values": ["1", "30"]},
                {"key": ["20Alice", "2021"], "values": ["1", "30"]},
                {"key": ["2Liv", "2021"], "values": ["..", ".."]},
            ],
        )
        self.assertEqual(a, {"F": {"2021": {"Alice": 30}}})

    def test_coverage_and_custom_origins(self) -> None:
        # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
        book = NameBook(self.tables, 7, self.custom)
        self.assertEqual(book.enter(1, True, 1800, 2024).full, "Alva Berg")
        self.assertEqual(book.enter(2, True, 2100, 2100).full, "Liv Berg")
        self.assertEqual(book.enter(3, False, 1990, 2025, immigrant=True).full, "Eero Laine")
        self.assertEqual(book.enter(4, True, 2026, 2026, mother=3).full, "Aino Laine")
        for options in ({"immigrant": {"Unknown": 1}}, {"change": 2}, {"unknown": 1}):
            with self.assertRaises(ValueError):
                NameBook(self.tables, 7, options)

    def test_marriage_does_not_change_earlier_birth(self) -> None:
        # @spec SPEC-043#REQ-002 @adr ADR-018#DEC-002
        book = NameBook(self.tables, 7, self.custom)
        p = book.enter(1, True, 1990, 2024)
        q = book.enter(2, False, 1990, 2024, immigrant=True)
        child = book.enter(3, True, 2026, 2026, 1, 2)
        self.assertIn(child.surname, [p.surname, q.surname])
        self.assertIsNotNone(book.marry(1, 2, 5))
        self.assertEqual(book.names[1].surname, book.names[2].surname)
        self.assertEqual(book.names[3], child)
        self.assertEqual((p.full, q.full), ("Alva Berg", "Eero Laine"))
        self.assertEqual(book.enter(4, False, 2027, 2027, 1, 2).surname, book.names[1].surname)
        self.assertIsNone(book.marry(1, 2, 8))
