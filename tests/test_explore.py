import unittest

from nativity.explore import Archive, render
from nativity.flow import run
from nativity.flow_people import Config


class ExploreTests(unittest.TestCase):
    def test_observer_records_both_partners_and_relatives(self) -> None:
        # @spec SPEC-041#REQ-001 @adr ADR-016#DEC-003
        cfg = Config(population=50, years=4, ticks=4, family={})
        archive = Archive(4)
        result = run(cfg, observer=archive.observe)
        self.assertEqual(result, run(cfg))
        data = archive.data
        self.assertEqual([f["tick"] for f in data["frames"]], [0, 4, 8, 12, 16])
        self.assertEqual(len(data["frames"][-1]["states"]), result["ticks"][-1]["population"])
        people = data["people"]
        children = [i for i, p in people.items() if p["mother"]]
        self.assertEqual(len(children), result["totals"]["born"])
        self.assertTrue(children)
        for i in children:
            m = people[i]["mother"]
            self.assertTrue(any(event[1:3] == ["child", i] for event in people[m]["events"]))
        pairs = [(i, e) for i, p in people.items() for e in p["events"] if e[1] == "matches"]
        self.assertTrue(pairs)
        for i, e in pairs:
            self.assertTrue(any(v[:3] == [e[0], "matches", i] for v in people[e[2]]["events"]))

    def test_exit_and_final_partial_frame(self) -> None:
        # @spec SPEC-041#REQ-001 @adr ADR-016#DEC-003
        archive = Archive(3)
        run(
            Config(population=2, years=1, ticks=4, rates={"die": 1, "immigrate": 0}),
            observer=archive.observe,
        )
        self.assertEqual(archive.data["frames"][-1], {"tick": 4, "states": {}})
        self.assertEqual(archive.data["people"][1]["events"][-1][1], "deaths")
        with self.assertRaises(ValueError):
            Archive(0)

    def test_safe_inline_data(self) -> None:
        # @spec SPEC-041#REQ-002 @adr ADR-016#DEC-003
        html = render({"probe": "</script><img>"}, "<script>const a=__ARCHIVE__</script>")
        self.assertNotIn("</script><img>", html)
        self.assertNotIn("__ARCHIVE__", html)
