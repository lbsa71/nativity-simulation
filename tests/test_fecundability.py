import unittest


class FertilityTests(unittest.TestCase):
    def test_bounds_and_month(self) -> None:
        # @spec SPEC-067#REQ-001 @adr ADR-041#DEC-001
        from nativity.fecundability import adjusted

        for annual in (0.0, 0.04, 0.75, 1.0):
            self.assertEqual(adjusted(annual, 0), annual)
            for x in (-1.0, 1.0):
                rate = adjusted(annual, x)
                self.assertTrue(0 <= rate <= 1)
        p = 0.08
        annual = 1 - (1 - p) ** 12
        self.assertAlmostEqual(
            sum(1 - (1 - adjusted(annual, s)) ** (1 / 12) for s in (-0.8, 0.8)) / 2, p
        )

    def test_key_and_reunion(self) -> None:
        # @spec SPEC-067#REQ-001 @adr ADR-041#DEC-001
        from nativity.fecundability import score

        a = {"individual": 0.2}
        b = {"pair": 0.2}
        original = score(123, 1, 2, b)
        self.assertGreater(len({score(123, 1, i, b) for i in range(2, 30)}), 1)
        self.assertEqual(original, score(123, 2, 1, b))
        self.assertEqual(
            score(123, 1, 2, a) + score(123, 3, 4, a), score(123, 1, 4, a) + score(123, 3, 2, a)
        )
        self.assertAlmostEqual(score(123, 1, 2, a | b), score(123, 1, 2, a) + original)

    def test_settings(self) -> None:
        # @spec SPEC-067#REQ-001 @adr ADR-041#DEC-001
        from nativity.flow_people import Config

        self.assertIsNone(Config().fecundability)
        invalid: tuple[dict[str, float], ...] = (
            {"individual": 0.4, "pair": 0.2},
            {"pair": -1.0},
            {"pair": True},
            {"unknown": 0.1},
        )
        for settings in invalid:
            with self.assertRaises(ValueError):
                Config(fecundability=settings)
        self.assertEqual(
            Config.parse('{"fecundability":{"individual":0.2}}').fecundability, {"individual": 0.2}
        )

    def test_design(self) -> None:
        # @spec SPEC-067#REQ-003 @adr ADR-041#DEC-003
        from nativity.fecundity_panel import design

        self.assertEqual(len(set(design())), 360)

    def test_equal_variation(self) -> None:
        # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
        from nativity.partner_controls import experiment

        a = experiment("matched", "failed")
        b = experiment("pair", "failed")
        self.assertAlmostEqual(a["same12"], b["same12"])
        self.assertGreater(b["new12"], a["new12"])
        self.assertGreater(a["both_birth24"], 0)
        base = experiment("control", "failed")
        self.assertAlmostEqual(base["new12"], base["same12"])
        self.assertAlmostEqual(base["both_birth24"], base["new_birth24"] ** 2)
        self.assertLess(experiment("pair", "one")["new12"], experiment("pair", "one")["same12"])

    def test_ex_partners(self) -> None:
        # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
        from nativity.partner_follow import former

        # A previous conception with the ex cannot be credited to a new pairing.
        row = former(
            [
                (2015.0, 1, 2, "attempts"),
                (2016.2, 1, 2, "separations"),
                (2017.0, 1, 3, "matches"),
                (2017.1, 1, 3, "attempts"),
                (2018.0, 1, 2, "born"),
            ]
        )
        self.assertEqual(row["failed"], 1)
        self.assertEqual(row["separated"], 1)
        self.assertEqual(row["both_attempt"], 0)
        self.assertEqual(row["either_birth"], 0)
        row = former([(2012.0, 1, 2, "attempts"), (2012.5, 1, 2, "planned_conceptions")])
        self.assertEqual(row["failed"], 0)

    def test_follow(self) -> None:
        # @spec SPEC-067#REQ-003 @adr ADR-041#DEC-003
        from nativity.partner_follow import progression

        rows = progression(
            [
                (2012.0, 1, 2, "born"),
                (2013.0, 1, 3, "attempts"),
                (2014.0, 1, 3, "planned_conceptions"),
                (2014.75, 1, 3, "born"),
            ]
        )
        self.assertEqual(rows[1, "different"]["birth24"], 1)
        self.assertEqual(rows[2, "no_start"]["n"], 1)
        twins = progression([(2012.0, 1, 2, "born"), (2012.0, 1, 2, "born")])
        self.assertEqual(twins[2, "no_start"]["n"], 1)
        self.assertEqual(twins[1, "no_start"]["n"], 0)

    def test_both_new_parents(self) -> None:
        # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
        from nativity.partner_follow import former

        row = former(
            [
                (2015.0, 1, 2, "attempts"),
                (2016.2, 1, 2, "separations"),
                (2017.0, 1, 3, "matches"),
                (2017.0, 4, 2, "matches"),
                (2017.2, 1, 3, "attempts"),
                (2017.4, 4, 2, "attempts"),
                (2017.7, 1, 3, "planned_conceptions"),
                (2017.8, 4, 2, "planned_conceptions"),
                (2018.45, 1, 3, "born"),
                (2018.55, 4, 2, "born"),
            ]
        )
        self.assertEqual(row["both_birth_no_shared"], 1)
        self.assertEqual(row["both_attempt"], 1)

    def test_matched_contrast(self) -> None:
        # @spec SPEC-067#REQ-003 @adr ADR-041#DEC-003
        from nativity.fecundity_report import paired

        delta, error = paired([(1, 4), (2, 8), (3, 12)], [(1, 2), (2, 4), (3, 6)])
        self.assertEqual(delta, -25.0)
        self.assertEqual(error, 0.0)

    def test_childless(self) -> None:
        # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
        from nativity.partner_follow import former

        events = [
            (2012.1, 1, 2, "born"),
            (2013.0, 1, 3, "attempts"),
            (2013.0, 4, 2, "attempts"),
            (2013.0, 5, 6, "attempts"),
            (2014.8, 5, 6, "born"),
        ]
        self.assertEqual(former(events, opening_parents=set())["n"], 1)
        self.assertEqual(former(events, opening_parents={5})["n"], 0)
