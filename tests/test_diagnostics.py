import unittest

from nativity.diagnostics import birth_clock, diagnose, rounded_tick
from nativity.flow import run
from nativity.flow_people import Config


class DiagnosticsTests(unittest.TestCase):
    def test_population_and_parity(self) -> None:
        # @spec SPEC-044#REQ-001 @adr ADR-018#DEC-003
        cfg = Config(population=45, years=5, ticks=4, family={})
        d = diagnose(cfg)
        r = run(cfg)
        self.assertEqual(d["end"], r["ticks"][-1]["population"])
        self.assertEqual(d["born"], r["totals"]["born"])
        self.assertEqual(d["born"], d["first"] + d["second"] + d["higher"])
        self.assertEqual(d["end"], 45 + d["born"] + d["immigrants"] - d["emigrants"] - d["deaths"])

    def test_shared_schedule(self) -> None:
        # @spec SPEC-044#REQ-002 @adr ADR-018#DEC-003
        waits = [0.25, 0.25, 0.25]
        self.assertEqual(birth_clock(waits, 1), [1, 3, 5])
        self.assertEqual(birth_clock(waits, 4), [1, 2.5, 4])
        self.assertEqual(birth_clock(waits, 0), [1, 2.5, 4])

    def test_end_of_year_counterfactual(self) -> None:
        # @spec SPEC-044#REQ-002 @adr ADR-018#DEC-003
        self.assertEqual([rounded_tick(i, 4) for i in (1, 4, 5, 7, 8)], [4, 4, 8, 8, 8])
        cfg = Config(population=45, years=8, ticks=1, family={})
        self.assertEqual(diagnose(cfg), diagnose(cfg, annual_outcome=True))
