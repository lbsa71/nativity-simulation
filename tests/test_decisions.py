import unittest


class DecisionTests(unittest.TestCase):
    def test_isolated_changes(self) -> None:
        # @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
        from nativity.decision_panel import design, settings
        from nativity.parity import hazard

        self.assertEqual(len(set(design())), 504)
        levels, factors = settings("low_second")
        self.assertEqual(levels, {1: 0.26})
        self.assertIsNone(factors)
        levels, factors = settings("fast")
        self.assertFalse(levels)
        self.assertAlmostEqual(hazard(0.4, factors, 1), 0.64)
        self.assertAlmostEqual(hazard(0.4, factors, 2), 0.64)
        self.assertAlmostEqual(hazard(0.4, factors, 0), 0.4)
        self.assertAlmostEqual(hazard(0.4, factors, 3), 0.4)
        with self.assertRaises(ValueError):
            settings("other")

    def test_threshold(self) -> None:
        # @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
        from nativity.flow_events import World
        from nativity.flow_people import Config

        w = World(Config(population=2, start=2012, cohorts={1980: 1}, clock="continuous"))
        p, q = w.people.values()
        p.parity = 1
        self.assertEqual(w.threshold(p), 0.36)
        w.attempt_thresholds = {1: 0.26}
        self.assertEqual(w.threshold(p), 0.26)
        q.parity = 2
        self.assertEqual(w.threshold(q), 0.36)

    def test_decision_time(self) -> None:
        # @spec SPEC-066#REQ-001 @adr ADR-040#DEC-001
        from nativity.decision_history import Opportunity

        d = Opportunity(1, 2014.875, 2015.125, 7, True, False, 0.42, 0.55, 0.2)
        self.assertEqual(d.reason(), "waiting")
        self.assertEqual(d.duration(2012), 0.125)
        self.assertTrue(d.faster(2012))
        d.delay = 0.3
        self.assertFalse(d.faster(2012))
        d.a = 0.32
        self.assertEqual(d.reason(), "mother")
        d.b = 0.2
        self.assertEqual(d.reason(), "both")
        d.closed = True
        self.assertEqual(d.reason(), "age")
        d.open_plans = False
        self.assertEqual(d.reason(), "plan")

    def test_frozen_comparison(self) -> None:
        # @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
        from nativity.decision_report import check_counts

        check_counts(1, 1092)
        check_counts(2, 369)
        with self.assertRaises(ValueError):
            check_counts(1, 1091)
