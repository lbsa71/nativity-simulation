import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from nativity.explore import Archive
from nativity.flow import run
from nativity.flow_people import Config
from nativity.livslopp import PAGE, Selection, connect, manifest, read_page
from nativity.naming import NameBook
from nativity.storage import record


class ArchiveTests(unittest.TestCase):
    def test_warmup(self) -> None:
        # @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
        cfg = Config(
            population=3, ticks=4, years=1, warmup="deaths", rates=dict(die=1, immigrate=1)
        )
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "study.sqlite"
            with record(path, 3) as database:
                result = run(cfg, observer=database.observe)
            with closing(connect(path)) as db:
                info = manifest(db)
                scenario = info["scenario"]
                self.assertEqual(info["warmup"]["study_tick"], 1)
                self.assertEqual([r["tick"] for r in info["frames"]], [0, 1, 3, 5])
                self.assertEqual(result["opening"]["population"], 3)
                for t, group, origin, n in [
                    (0, "", "founder", 3),
                    (1, "", "later", 3),
                    (1, "", "birth", 0),
                    (1, "", "immigrant", 3),
                    (1, "exit", "founder", 3),
                    (5, "", "founder", 0),
                ]:
                    q = Selection.parse(dict(tick=str(t), filter=group, origin=origin))
                    self.assertEqual(read_page(db, scenario, q)["count"], n)
                self.assertTrue(read_page(db, scenario, Selection(0))["people"][1]["warmup"])
                with self.assertRaises(ValueError):
                    Selection.parse(dict(origin="invalid"))

    def test_numeric_history_and_family_links(self) -> None:
        # @spec SPEC-042#REQ-001 @adr ADR-017#DEC-001
        cfg = Config(
            population=75, years=6, ticks=4, family={"solo": 1.0}, rates={"emigrate": 0.04}
        )
        archive = Archive(5)
        reference = run(cfg, observer=archive.observe)
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "test å.sqlite"
            with record(path, 5) as database:
                self.assertEqual(reference, run(cfg, observer=database.observe))
            with closing(connect(path)) as db:
                info = manifest(db)
                scenario = info["scenario"]
                self.assertEqual([x["tick"] for x in info["frames"]], [0, 5, 10, 15, 20, 24])
                for shot in archive.data["frames"]:
                    tick = shot["tick"]
                    captured = {}
                    # @spec SPEC-049#REQ-002 @adr ADR-023#DEC-002
                    by_age = read_page(db, scenario, Selection(tick, search="#2", pyramid=True))
                    self.assertEqual(sum(by_age["pyramid"]), len(shot["states"]))
                    first = read_page(db, scenario, Selection(tick))
                    self.assertLessEqual(len(first["ids"]), PAGE)
                    for n in range(first["pages"]):
                        page = read_page(db, scenario, Selection(tick, page=n))
                        captured.update(page["states"])
                    self.assertEqual(captured, shot["states"])
                for pid, p in archive.people.items():
                    data = read_page(db, scenario, Selection(24, pid=pid))
                    self.assertEqual(data["people"][pid]["events"], p["events"])
                    self.assertEqual(data["people"][pid]["exit"], p["exit"])
                    for _, _, peer, _ in p["events"]:
                        if peer:
                            self.assertIn(peer, data["people"])
                # @spec SPEC-042#REQ-002 @adr ADR-017#DEC-002
                self.assertEqual(read_page(db, scenario, Selection(0, search="#2"))["ids"], [2])
                self.assertEqual(read_page(db, scenario, Selection(0, group="solo"))["count"], 0)
                self.assertGreater(read_page(db, scenario, Selection(24, group="solo"))["count"], 0)
                self.assertEqual(
                    read_page(db, scenario, Selection(0, pid=2))["people"][2]["events"], []
                )
                self.assertGreater(read_page(db, scenario, Selection(24, group="exit"))["count"], 0)
                with self.assertRaises(sqlite3.OperationalError):
                    db.execute("UPDATE frames SET population=0")
                with self.assertRaises(ValueError):
                    read_page(db, scenario, Selection(1))
            with self.assertRaises(FileExistsError), record(path, 1):
                self.fail("overwrote a completed archive")

    def test_dated_names_in_both_archives(self) -> None:
        # @spec SPEC-043#REQ-002 @adr ADR-018#DEC-002
        cfg = Config(population=60, years=6, ticks=4, family={"marry": 1.0})
        archive = Archive(1, NameBook.load(cfg.seed))
        self.assertEqual(run(cfg, observer=archive.observe), run(cfg))
        changed = [
            (pid, e)
            for pid, p in archive.people.items()
            for e in p["events"]
            if e[1] == "name_change"
        ]
        self.assertTrue(changed)
        pid, event = changed[0]
        before = archive.people[pid]["name"]
        after = event[3]
        self.assertNotEqual(before, after)
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "names.sqlite"
            with record(path, 1, NameBook.load(cfg.seed)) as rec:
                run(cfg, observer=rec.observe)
            with closing(connect(path)) as db:
                info = manifest(db)
                for tick, name, other in [(event[0] - 1, before, after), (event[0], after, before)]:
                    result = read_page(db, info["scenario"], Selection(tick, pid=pid, search=name))
                    self.assertIn(pid, result["ids"])
                    self.assertEqual(result["people"][pid]["name"], name)
                    self.assertNotIn(
                        pid, read_page(db, info["scenario"], Selection(tick, search=other))["ids"]
                    )
                for i, p in archive.people.items():
                    result = read_page(db, info["scenario"], Selection(24, pid=i))
                    self.assertEqual(result["people"][i]["events"], p["events"])

    def test_reject_incomplete(self) -> None:
        # @spec SPEC-042#REQ-001 @adr ADR-017#DEC-001
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "incomplete.sqlite"
            with record(path, 1):
                pass
            with closing(connect(path)) as db, self.assertRaises(ValueError):
                manifest(db)
