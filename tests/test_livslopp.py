import unittest

from nativity.explore import display_name, event_rows
from nativity.livslopp import Selection


class ProjectionTests(unittest.TestCase):
    def test_links_and_exits(self) -> None:
        # @spec SPEC-042#REQ-001 @adr ADR-017#DEC-001
        event = dict(person=3, tick=5, event="born", mother=1, father=2, route="planned")
        self.assertEqual(
            list(event_rows(event, {1, 3})),
            [(3, 5, "born", 0, "planned"), (1, 5, "child", 3, "planned")],
        )
        self.assertEqual(
            list(
                event_rows(
                    dict(person=1, tick=6, event="separations", married=True, partner=2), {1, 2}
                )
            ),
            [(1, 6, "divorces", 2, ""), (2, 6, "divorces", 1, "")],
        )

    def test_names_and_selection(self) -> None:
        # @spec SPEC-042#REQ-002 @adr ADR-017#DEC-002
        self.assertEqual(display_name(2, True, 71), "Ellen Karlsson")
        self.assertEqual(Selection.parse({"tick": "5", "search": " #2 "}).search, "#2")
        for data in (
            {"tick": "-1"},
            {"tick": "0", "page": "-1"},
            {"tick": "5", "filter": "unknown"},
        ):
            with self.assertRaises(ValueError):
                Selection.parse(data)
