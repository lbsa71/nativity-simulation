import re
import unittest
from pathlib import Path

from nativity.flow_graph import EDGES, NAMES


class DiagramTests(unittest.TestCase):
    def test_documented_topology(self) -> None:
        # @spec SPEC-038#REQ-001 @adr ADR-015#DEC-001
        for name, file in (
            ("wish", "barnonskan"),
            ("place", "aterkopplingar"),
            ("birth", "forlossning"),
            # @spec SPEC-039#REQ-001 @adr ADR-015#DEC-004
            ("norm", "normer"),
        ):
            text = (Path(__file__).parents[2] / "docs" / f"{file}.md").read_text(encoding="utf-8")
            chart = text.split("```mermaid")[1].split("```")[0]
            clean = re.sub(r"\[.*?\]|\|.*?\|", "", chart)
            links = re.findall(r"([A-Z])\s+(?:-->|-\.->)\s+([A-Z])", clean)
            self.assertCountEqual(
                [f"{name}.{a}>{b}" for a, b in links],
                [e for e in EDGES if e.startswith(name + ".")],
            )
            self.assertEqual(set(NAMES[name]), {v for pair in links for v in pair})
