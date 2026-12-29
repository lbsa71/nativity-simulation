import json
import unittest
from io import StringIO
from unittest.mock import mock_open, patch

from nativity.flow import main, run
from nativity.flow_events import World
from nativity.flow_graph import EDGES, NAMES, Network
from nativity.flow_people import Config, tick_probability


class FlowTests(unittest.TestCase):
    def test_template_is_a_runnable_scenario(self) -> None:
        # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
        with (
            patch("sys.argv", ["flow", "--template"]),
            patch("sys.stdout", new_callable=StringIO) as out,
        ):
            main()
        cfg = Config.parse(out.getvalue())
        self.assertEqual(cfg.weights, EDGES)
        self.assertEqual(len(cfg.motives), 10)

    def test_default_and_planned_ledgers_balance(self) -> None:
        # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
        for ticks in (1, 4, 12, 52):
            report = run(Config(population=40, years=2, ticks=ticks, seed=12))
            t = report["totals"]
            self.assertEqual(
                t["planned_conceptions"] + t["default_conceptions"],
                t["loss"]
                + t["termination"]
                + t["deliveries"]
                + t["pregnancy_exit"]
                + report["ticks"][-1]["pregnant"],
            )
            self.assertEqual(t["born"], t["first"] + t["siblings"])

    def test_scenario_cli_with_history(self) -> None:
        # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
        args = [
            "flow",
            "--config",
            "case.json",
            "--cohorts",
            "1990:1,1995:2",
            "--population",
            "30",
            "--ticks",
            "4",
            "--years",
            "2",
            "--output",
            "run.json",
            "--history",
            "hist.jsonl",
        ]
        history = mock_open()
        with (
            patch("sys.argv", args),
            patch("sys.stdout", new_callable=StringIO) as stdout,
            patch("pathlib.Path.resolve", lambda p: p),
            patch("pathlib.Path.mkdir"),
            patch(
                "pathlib.Path.read_text", return_value='{"weights":{"place.K>L":0},"population":50}'
            ),
            patch("pathlib.Path.write_text") as save,
            patch("pathlib.Path.open", history),
        ):
            main()
        result = json.loads(save.call_args.args[0])
        self.assertEqual(json.loads(stdout.getvalue())["totals"], result["totals"])
        self.assertEqual(result["weights"]["place.K>L"], 0)
        self.assertEqual(result["scenario"]["population"], 30)
        self.assertEqual(len(result["ticks"]), 8)
        rows = [json.loads(c.args[0]) for c in history().write.call_args_list]
        states = [o["state"] for o in rows if o["event"] == "state"]
        self.assertEqual(len(states), sum(t["population"] for t in result["ticks"]))
        self.assertEqual(len(states[0]["motives"]), 10)

    def test_waiting_time_does_not_spend_the_same_year_twice(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        from nativity.flow_events import delay

        self.assertAlmostEqual(delay(0.75, 0.5), 0.5)
        self.assertEqual(delay(1.0, 0.4), 0)
        self.assertGreater(delay(0.0, 0.4), 100)
        w = self.couple()
        p, q = w.people.values()
        w.cfg.ticks = 1
        w.index = 1
        w.conceive(p, q, "planned", 0.5)
        self.assertIsNotNone(p.pregnancy)
        assert p.pregnancy
        self.assertEqual(p.pregnancy.due, 2)

    def test_calendar_path_and_local_counts(self) -> None:
        # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
        cfg = Config.parse('{"population":120,"years":3,"ticks":4,"digital":0,"digital_end":1}')
        result = run(cfg)
        self.assertEqual(result["ticks"][0]["digital"], 0)
        self.assertEqual(result["ticks"][-1]["digital"], 1)
        for row in result["ticks"]:
            self.assertEqual(sum(r["born"] for r in row["regions"].values()), row["born"])
            self.assertEqual(row["first"] + row["siblings"], row["born"])
            self.assertEqual(row["planned_born"] + row["default_born"], row["born"])
            self.assertEqual(row["deliveries"] + row["twins"], row["born"])
        self.assertEqual(result, run(Config.parse(json.dumps(result["scenario"]))))

    def test_joint_decision_can_change_when_one_partner_disagrees(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        w = self.couple(attempt=0.0)
        p, q = w.people.values()
        p.trying = False
        p.wish.update(F=1.0, G=0.0, I=0.0)
        q.wish.update(F=0.0, G=1.0, I=1.0)
        w.decide(p, q)
        self.assertFalse(p.intention)
        w.cfg.agreement = "mean"
        w.decide(p, q)
        self.assertTrue(p.intention)

    def test_recorded_health_and_transitions(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        w = self.couple()
        w.record = True
        p = w.people[1]
        for _ in range(9):
            w.tick()
        delivery = next(e for e in w.log if e["event"] == "deliveries")
        self.assertEqual(delivery["experience"], p.experience)
        self.assertFalse(delivery["actual_home"] and delivery["transfer"])
        self.assertFalse(delivery["actual_home"] and delivery["eda"])
        self.assertEqual(delivery["route"], "planned")

    def test_calendar_boundaries_and_newborn_cohort(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        w = self.couple()
        for _ in range(3):
            w.people[1].trying = False
            w.tick()
        w.people[1].trying = True
        for _ in range(9):
            w.tick()
        self.assertEqual(w.people[3].cohort, 2024)

    def test_three_graphs_and_components_reach_decisions(self) -> None:
        # @spec SPEC-038#REQ-001 @adr ADR-015#DEC-001
        def score(key: str, level: float) -> float:
            w = World(Config(population=1, cohorts={1995: 1}, fixed={key: level}))
            p = w.people[1]
            p.female = True
            w.preferences()
            return w.readiness(p)

        for key in ("place.Q", "wish.G", "birth.U"):
            self.assertGreater(score(key, 0), score(key, 1))
        w = self.couple()
        w.preferences()
        self.assertEqual(len(w.people[1].motives), 10)
        self.assertEqual(w.people[1].motives["D10"], (0.5, 0.5))

    def test_split_order_and_pair_integrity(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        for before in (True, False):
            w = self.couple(split=1.0)
            w.cfg.split_first = before
            w.tick()
            self.assertEqual(w.people[1].pregnancy is None, before)
            self.assertTrue(all(not p.partner and not p.trying for p in w.people.values()))

    def test_household_housing_is_independent_of_partner_id(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        w = self.couple()
        a, b = w.people.values()
        a.owner, b.owner = False, True
        w.economy()
        first = a.housing
        a.owner, b.owner = True, False
        w.economy()
        self.assertEqual(first, a.housing)

    def test_empty_population_and_history(self) -> None:
        # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
        logs: list[dict[str, object]] = []
        report = run(
            Config(population=3, years=1, ticks=4, rates={"die": 1.0, "immigrate": 0.0}),
            logs.append,
        )
        self.assertEqual(len(logs), 3)
        self.assertEqual(report["ticks"][-1]["population"], 0)
        self.assertIsNone(report["ticks"][-1]["signals"]["wish"]["F"])

    def couple(self, **rates: float) -> World:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        base = dict(
            immigrate=0.0,
            emigrate=0.0,
            die=0.0,
            move=0.0,
            meet=0.0,
            split=0.0,
            loss=0.0,
            termination=0.0,
            twins=0.0,
            conceive=1.0,
            default=0.0,
        )
        w = World(Config(population=2, cohorts={1995: 1}, rates=base | rates))
        p, q = w.people.values()
        p.female, q.female = True, False
        p.partner, q.partner = 2, 1
        p.zone = q.zone = "city"
        p.trying = True
        return w

    def test_pregnancy_crosses_separation(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        w = self.couple(twins=1.0)
        p = w.people[1]
        w.tick()
        self.assertIsNotNone(p.pregnancy)
        w.disconnect(p)
        for _ in range(7):
            w.tick()
        self.assertEqual(p.parity, 0)
        w.tick()
        self.assertEqual((p.parity, w.people[2].parity, len(w.people)), (2, 2, 4))
        self.assertEqual(w.events["planned_born"], 2)
        self.assertEqual(w.events["deliveries"], 1)
        w.tick()
        self.assertEqual(p.supplement, 150)

    def test_losses_and_default(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        for result in ("loss", "termination"):
            w = self.couple(**{result: 1.0})
            for _ in range(3):
                w.tick()
            self.assertEqual(w.events[result], 1)
            self.assertEqual(w.people[1].parity, 0)
        w = self.couple(default=1.0, attempt=0.0)
        w.people[1].trying = False
        w.people[1].drive = 0
        w.people[1].wish["F"] = 0
        for _ in range(9):
            w.tick()
        self.assertEqual(w.events["default_born"], 1)

    def test_norm_exposure_lags_birth_and_stays_local(self) -> None:
        # @spec SPEC-039#REQ-001 @adr ADR-015#DEC-004
        w = self.couple()
        w.tick()
        first = w.norm["city"]
        self.assertGreater(first["A"], 0.5)
        self.assertEqual(first["B"], 0.5)
        self.assertEqual(w.norm["rural"], Network().start("norm"))
        for _ in range(8):
            w.tick()
        self.assertEqual(w.events["first"], 1)
        before = w.norm["city"]
        self.assertGreater(before["B"], 0.5)
        w.tick()
        self.assertLess(w.norm["city"]["A"], before["A"])

    def test_norm_pressures_and_rewards_are_independent(self) -> None:
        # @spec SPEC-039#REQ-001 @adr ADR-015#DEC-004
        def signal(source: str, dest: str, level: float = 1.0) -> float:
            net = Network(fixed={"norm." + source: level})
            state = net.start("norm")
            for _ in range(12):
                state = net.step("norm", state, {}, 1)
            return state[dest]

        self.assertLess(signal("L", "F"), 0.5)
        self.assertEqual(signal("L", "S"), 0.5)
        self.assertLess(signal("T", "S"), 0.5)
        self.assertEqual(signal("T", "F"), 0.5)
        self.assertGreater(signal("J", "S"), 0.5)
        self.assertGreater(signal("J", "F"), 0.5)
        self.assertGreater(signal("R", "F"), 0.5)
        self.assertLess(signal("P", "F"), 0.5)
        self.assertEqual(signal("L", "J", 0), 0.5)
        self.assertGreater(signal("D", "F"), 0.5)

    def test_thresholds_are_opt_in_by_own_parity(self) -> None:
        # @spec SPEC-039#REQ-002 @adr ADR-015#DEC-004
        w = self.couple()
        p = w.people[2]
        wish = p.wish.copy()
        base = w.readiness(p)
        w.norm[p.zone].update(F=1.0, S=0.0)
        self.assertEqual(w.readiness(p), base)
        w.cfg.norm_first = 0.2
        self.assertAlmostEqual(w.readiness(p), base - 0.1)
        p.parity = 1
        next_base = w.readiness(p)
        w.cfg.norm_first = 0.0
        self.assertEqual(w.readiness(p), next_base)
        w.cfg.norm_next = 0.2
        self.assertAlmostEqual(w.readiness(p), next_base + 0.1)
        self.assertEqual(p.wish, wish)
        for raw in ('{"norm_first":true}', '{"norm_next":-1}', '{"norm_first":1.1}'):
            with self.assertRaises(ValueError):
                Config.parse(raw)

    def test_neutral_norm_replay_and_reporting(self) -> None:
        # @spec SPEC-039#REQ-002 @adr ADR-015#DEC-004
        cfg = Config(population=60, years=4, ticks=4)
        base = run(cfg)
        self.assertEqual((base["totals"]["attempts"], base["totals"]["born"]), (19, 8))
        cfg.fixed = {"norm.F": 1.0, "norm.S": 1.0}
        self.assertEqual(run(cfg)["totals"], base["totals"])
        cfg.norm_first = 1.0
        report = run(cfg)
        self.assertLess(report["totals"]["attempts"], 19)
        self.assertEqual(report["ticks"][0]["norm"]["city"]["F"], 1.0)
        for row in base["ticks"]:
            self.assertEqual(row["attempts"], row["first_attempts"] + row["later_attempts"])

    def test_links_are_live_and_isolated(self) -> None:
        # @spec SPEC-038#REQ-001 @adr ADR-015#DEC-001
        # @spec SPEC-039#REQ-001 @adr ADR-015#DEC-004
        self.assertEqual((sum(map(len, NAMES.values())), len(EDGES)), (66, 91))
        for link, weight in EDGES.items():
            group, arrow = link.split(".")
            source, dest = arrow.split(">")
            before = dict.fromkeys(NAMES[group], 0.5)
            before[source] = 0.75
            active = Network().step(group, before, {}, 1)
            off = Network(weights={link: 0}).step(group, before, {}, 1)
            self.assertGreater((active[dest] - off[dest]) * weight, 0, link)
            for key in before.keys() - {dest}:
                self.assertEqual(active[key], off[key], link)

    def test_time_and_sizes(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        for steps in (1, 4, 12, 52):
            self.assertAlmostEqual((1 - tick_probability(0.27, steps)) ** steps, 0.73)
        world = World(Config(population=40, cohorts={1990: 1, 1995: 3}))
        self.assertEqual(sum(p.born == 1990 for p in world.people.values()), 10)

    def test_conservation_and_replay(self) -> None:
        # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
        cfg = Config(population=80, years=3, ticks=4, seed=7)
        data = run(cfg)
        self.assertEqual(data, run(cfg))
        self.assertTrue(data["synthetic"])
        self.assertEqual(len(data["ticks"]), 12)
        n = 80
        for row in data["ticks"]:
            n += row["born"] + row["immigrants"] - row["deaths"] - row["emigrants"]
            self.assertEqual(n, row["population"])
        self.assertEqual(n, sum(row["residents"] for row in data["cohorts"]))

    def test_bad_parameters(self) -> None:
        # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
        for raw in (
            '{"ticks":0}',
            '{"years":-1}',
            '{"cohorts":{}}',
            '{"cohorts":{"2030":1}}',
            '{"weights":{"place.P>Z":1}}',
            '{"rates":{"twins":1.1}}',
            '{"invented":1}',
            '{"population":true}',
        ):
            with self.assertRaises(ValueError, msg=raw):
                Config.parse(raw)
