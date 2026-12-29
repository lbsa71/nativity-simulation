import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from nativity.explore import Archive
from nativity.flow import run
from nativity.flow_people import Config
from nativity.livslopp import PAGE, Selection, connect, manifest, read_page
from nativity.storage import record


class ArchiveTests(unittest.TestCase):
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

    def test_reject_incomplete(self) -> None:
        # @spec SPEC-042#REQ-001 @adr ADR-017#DEC-001
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "incomplete.sqlite"
            with record(path, 1):
                pass
            with closing(connect(path)) as db, self.assertRaises(ValueError):
                manifest(db)
