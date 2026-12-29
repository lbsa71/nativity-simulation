import unittest


class ProgressionTests(unittest.TestCase):
    def test_loss_then_retry(self) -> None:
        # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
        from nativity.progression import Tracker

        t = Tracker()
        for kind, at in [
            ("deliveries", 0),
            ("attempts", 0.6),
            ("planned_conceptions", 0.8),
            ("loss", 1.05),
            ("attempts", 1.3),
            ("planned_conceptions", 1.6),
            ("deliveries", 2.35),
        ]:
            t.event(7, kind, 2012 + at, prior=int(at > 0), children=1, born=1980, partner=True)
        s = t.all[0]
        self.assertEqual(len(t.all), 2)
        self.assertEqual(s.counts(12)["pregnant"], 1)
        self.assertEqual(s.counts(24)["loss"], 1)
        self.assertEqual(s.counts(24)["delivery"], 0)
        self.assertEqual(s.counts(36)["retry"], 1)
        self.assertEqual(s.counts(36)["delivery"], 1)
        self.assertEqual(s.counts(36)["unassisted_attempt"], 1)

    def test_twins_exit(self) -> None:
        # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
        from nativity.progression import Tracker

        t = Tracker()
        t.event(1, "deliveries", 2013.0, prior=0, children=2, born=1980, partner=False)
        t.event(1, "default_conceptions", 2014.0)
        t.event(1, "emigrants", 2014.1)
        self.assertEqual(len(t.all), 1)
        self.assertEqual(t.all[0].prior, 2)
        self.assertEqual(t.all[0].counts(24)["exit"], 1)
        self.assertEqual(t.all[0].counts(24)["attempt"], 0)
        self.assertEqual(t.all[0].counts(24)["pregnant"], 1)

    def test_opening(self) -> None:
        # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
        from nativity.progression import Spell

        s = Spell(1, 2012.0, 31, True, "pregnant", 1.0)
        s.add("deliveries", 2012.5)
        self.assertEqual(s.counts(12)["pregnant"], 1)
        self.assertEqual(s.counts(12)["delivery"], 1)
        self.assertEqual(s.counts(12)["without_attempt"], 0)

    def test_lookback(self) -> None:
        # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
        from nativity.progression_panel import design, prior_rate

        self.assertAlmostEqual(
            prior_rate(
                2012, {2009: (0.2, 3.0), 2010: (0.1, 2.0), 2011: (0.1, 5.0), 2012: (0.8, 100.0)}
            ),
            0.13,
        )
        self.assertEqual(len(set(design())), 360)

    def test_removal(self) -> None:
        # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
        from nativity.progression_panel import switches

        self.assertEqual(switches("no_try"), (True, False))
        self.assertEqual(switches("no_preg"), (False, True))
        self.assertEqual(switches("neither"), (True, True))
        with self.assertRaises(ValueError):
            switches("typo")

    def test_accounting(self) -> None:
        # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
        from nativity.progression import Spell
        from nativity.progression_report import reconcile

        row = Spell(1, 2012.0, 32, False).counts(12)
        reconcile(row)
        row["delivery"] = 1
        with self.assertRaises(ValueError):
            reconcile(row)

    def test_remove_actual_flags(self) -> None:
        # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
        from pathlib import Path

        from nativity.flow_events import World
        from nativity.flow_people import Config, Pregnancy
        from nativity.progression_panel import change_opening

        w = World(Config(population=4, start=2012, cohorts={1980: 1}, clock="continuous"))
        a, b, c, d = w.people.values()
        a.female = c.female = d.female = True
        b.female = False
        a.partner = b.id
        b.partner = a.id
        a.parity = 1
        c.parity = 2
        a.trying = b.trying = True
        c.pregnancy = d.pregnancy = Pregnancy(0, 2, 0, "opening", "live", False, False, False)
        change_opening(w, "no_try", Path("."))
        self.assertFalse(a.trying or b.trying)
        self.assertIsNotNone(c.pregnancy)
        change_opening(w, "no_preg", Path("."))
        self.assertIsNone(c.pregnancy)
        self.assertIsNotNone(d.pregnancy)

    def test_attempt_clock(self) -> None:
        # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
        from nativity.progression import Spell
        from nativity.progression_times import clocks

        s = Spell(1, 2012.0, 32, True)
        s.add("attempts", 2014.5)
        s.add("planned_conceptions", 2015.6)
        s.add("loss", 2015.85)
        s.add("attempts", 2016.0)
        s.add("planned_conceptions", 2016.2)
        s.add("deliveries", 2016.95)
        self.assertEqual(clocks(s)["preg12"], 0)
        self.assertEqual(clocks(s)["preg24"], 1)
        self.assertEqual(clocks(s)["first_loss"], 1)
        self.assertEqual(clocks(s)["birth36"], 1)
        s.history.insert(0, ("default_conceptions", 2013.0))
        self.assertEqual(clocks(s)["started"], 0)
