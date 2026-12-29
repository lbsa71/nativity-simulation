import unittest

from nativity.flow import run
from nativity.flow_events import World
from nativity.flow_people import Config


def home(**settings: float) -> World:
    # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
    rates = dict.fromkeys(
        [
            "meet",
            "move",
            "die",
            "immigrate",
            "emigrate",
            "split",
            "loss",
            "termination",
            "default",
            "attempt",
            "twins",
        ],
        0.0,
    )
    w = World(
        Config(
            population=2,
            cohorts={1994: 1},
            rates=rates,
            ticks=4,
            family={"solo": 0.0, "marry": 0.0} | settings,
        )
    )
    p, q = w.people.values()
    p.zone = q.zone = "city"
    p.female, q.female = True, False
    w.record = True
    return w


class FamilyTests(unittest.TestCase):
    def test_divorce_is_a_subset_of_separation(self) -> None:
        # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
        w = home(marry=1, divorce=1)
        p, q = w.people.values()
        p.partner, q.partner = 2, 1
        child = w.create(w.time - 4, p, q.id)
        w.tick()
        self.assertTrue(p.married and q.married)
        self.assertEqual(w.events["marriages"], 1)
        w.tick()
        self.assertEqual((w.events["divorces"], w.events["separations"]), (1, 1))
        self.assertFalse(p.married or q.married or p.partner or q.partner)
        self.assertEqual(w.events["children_separated"], 1)
        self.assertEqual(child.parental_splits, 1)
        self.assertGreater(w.risk_seen(p), 0)

    def test_new_spouse_does_not_replace_father_after_split_in_pregnancy(self) -> None:
        # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
        w = home(marry=1, divorce=1)
        p, q = w.people.values()
        p.partner, q.partner = 2, 1
        p.married = q.married = True
        w.index = 1
        w.conceive(p, q, "planned", 0)
        w.separate()
        other = w.create(w.time - 30)
        other.female = False
        other.zone = p.zone
        p.partner, other.partner = other.id, p.id
        w.separate()
        self.assertTrue(p.married and other.married)
        assert w.cfg.family is not None
        w.cfg.family["divorce"] = 0.0
        w.tick()
        w.tick()
        self.assertEqual((w.people[4].father, q.parity, other.parity), (2, 1, 0))
        self.assertEqual(p.coparents, [2])
        self.assertEqual(w.events["unpartnered_born"], 0)

    def test_shared_child_incentive_ends_after_joint_birth(self) -> None:
        # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
        w = home(shared_child=0.1)
        p, q = w.people.values()
        p.partner, q.partner = 2, 1
        p.parity = 1
        before = w.readiness(q)
        p.coparents.append(2)
        q.coparents.append(1)
        self.assertAlmostEqual(before - w.readiness(q), 0.1)
        p.married = q.married = True
        w.disconnect(p)
        self.assertFalse(q.married)
        self.assertEqual(w.events["divorces"], 0)

    def test_treatment_is_not_a_birth_and_has_no_invented_father(self) -> None:
        # @spec SPEC-040#REQ-002 @adr ADR-016#DEC-001
        w = home(solo=1, ivf_share=1, ivf_success=1)
        w.cfg.rates["twins"] = 1
        p, q = w.people.values()
        p.drive = 1
        w.tick()
        self.assertEqual(w.events["ivf_starts"], 1)
        self.assertEqual(w.events["born"], 0)
        self.assertIsNotNone(p.pregnancy)
        p.partner, q.partner = 2, 1
        w.tick()
        w.tick()
        self.assertEqual((w.events["ivf_born"], w.events["unpartnered_born"]), (2, 0))
        self.assertEqual([w.people[i].father for i in [3, 4]], [0, 0])
        self.assertEqual((q.parity, p.parity), (0, 2))

    def test_failed_treatment_and_no_spontaneous_solo_birth(self) -> None:
        # @spec SPEC-040#REQ-002 @adr ADR-016#DEC-001
        w = home(solo=1, ivf_share=0, iui_success=0)
        w.people[1].drive = 1
        w.tick()
        self.assertEqual(w.events["iui_starts"], 1)
        self.assertIsNone(w.people[1].pregnancy)
        for settings in ({"solo": 2}, {"divorce": -1}, {"maintenance": -1}, {"typo": 1}):
            with self.assertRaises(ValueError):
                Config(family={k: float(v) for k, v in settings.items()})
        report = run(Config(population=100, years=5, ticks=4, family={"solo": 1}))
        t = report["totals"]
        self.assertGreater(t["ivf_starts"] + t["iui_starts"], 0)
        self.assertEqual(
            t["born"], sum(t[k + "_born"] for k in ("planned", "default", "ivf", "iui"))
        )
        self.assertEqual(
            sum(t[k + "_conceptions"] for k in ("planned", "default", "ivf", "iui")),
            t["deliveries"]
            + t["loss"]
            + t["termination"]
            + t["pregnancy_exit"]
            + report["ticks"][-1]["pregnant"],
        )

    def test_two_homes_balance(self) -> None:
        # @spec SPEC-040#REQ-003 @adr ADR-016#DEC-002
        for share in (0, 1):
            w = home(shared_care=share, maintenance=1700)
            p, q = w.people.values()
            p.partner, q.partner = 2, 1
            w.create(w.time - 5, p, q.id)
            w.economy()
            cost = p.child_cost
            self.assertGreater(cost, 0)
            w.cfg.rates["split"] = 1
            w.separate()
            w.economy()
            self.assertEqual(p.child_cost + q.child_cost, cost)
            self.assertEqual(p.allowance + q.allowance, 1250)
            self.assertEqual((p.maintenance, q.maintenance), (0, 0) if share else (1700, -1700))
            self.assertEqual(q.child_cost, cost / 2 if share else 0)
            # Equalize the housing tenure before comparing the two space charges.
            p.owner = q.owner = True
            w.economy()
            self.assertEqual(p.housing - q.housing, 0 if share else 900)
            self.assertEqual(w.events["cohab_splits"], 1)
            self.assertEqual(w.events["divorces"], 0)
