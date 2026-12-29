"""Stream synthetic life histories into one versioned archive per run."""

import json
import sqlite3
from collections.abc import Iterator
from contextlib import closing, contextmanager
from dataclasses import asdict
from pathlib import Path
from typing import cast

from .explore import FIELDS, event_rows, person_label, snapshot
from .flow_events import World
from .flow_people import Person
from .naming import NameBook

# @spec SPEC-042#REQ-001 @adr ADR-017#DEC-001
SCHEMA = """
CREATE TABLE metadata (version INTEGER, scenario TEXT, fields TEXT);
CREATE TABLE people (
 -- @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
 id INTEGER PRIMARY KEY, warmup INTEGER, born REAL, cohort INTEGER, female INTEGER, mother INTEGER,
 father INTEGER, entered INTEGER, exit INTEGER, name TEXT, search TEXT, source TEXT
);
CREATE TABLE frames (
 tick INTEGER PRIMARY KEY, population INTEGER, minors INTEGER, pairs INTEGER,
 married INTEGER, remaining INTEGER
);
CREATE TABLE states (
 tick INTEGER, id INTEGER, zone TEXT, partner INTEGER, married INTEGER, parity INTEGER,
 data TEXT, PRIMARY KEY(tick,id)
) WITHOUT ROWID;
CREATE INDEX life ON states(id,tick);
CREATE TABLE events (id INTEGER, tick INTEGER, kind TEXT, peer INTEGER, detail TEXT);
CREATE INDEX timeline ON events(id,tick);
-- @spec SPEC-043#REQ-002 @adr ADR-018#DEC-002
CREATE INDEX renames ON events(id,tick) WHERE kind='name_change';
CREATE TABLE naming(options TEXT);
CREATE TABLE warmup(summary TEXT);
"""


class Recorder:
    def __init__(self, db: sqlite3.Connection, stride: int, book: NameBook | None):
        # @spec SPEC-042#REQ-001 @adr ADR-017#DEC-001
        self.db = db
        self.book = book
        self.stride = stride

    def enter(self, p: Person, w: World) -> None:
        # @spec SPEC-042#REQ-001 @adr ADR-017#DEC-001
        # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
        name, source = person_label(p, w, self.book)
        self.db.execute(
            # @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
            "INSERT INTO people VALUES (?,?,?,?,?,?,?,?,NULL,?,?,?)",
            (
                p.id,
                p.warmup,
                p.born,
                p.cohort,
                p.female,
                p.mother,
                p.father,
                w.index,
                name,
                name.lower(),
                source,
            ),
        )

    def observe(self, w: World) -> None:
        # @spec SPEC-042#REQ-001 @adr ADR-017#DEC-001
        db = self.db
        if not w.index:
            for p in w.people.values():
                self.enter(p, w)
        for e in w.log:
            if e["event"] in ("born", "immigrants"):
                self.enter(w.people[cast(int, e["person"])], w)
            elif e["event"] in ("deaths", "emigrants"):
                db.execute("UPDATE people SET exit=? WHERE id=?", (w.index, e["person"]))
            db.executemany(
                "INSERT INTO events VALUES (?,?,?,?,?)", event_rows(e, w.people, self.book)
            )
        # @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
        final = w.finished
        if w.index % self.stride and not final and not w.boundary:
            return
        residents = w.people.values()
        db.execute(
            "INSERT INTO frames VALUES(?,?,?,?,?,?)",
            (
                w.index,
                len(residents),
                sum(w.time - p.born + 1e-8 < 18 for p in residents),
                sum(p.partner > p.id for p in residents),
                sum(p.married and p.partner > p.id for p in residents),
                w.burn.remaining if w.burn else None,
            ),
        )
        db.executemany(
            "INSERT INTO states VALUES(?,?,?,?,?,?,?)",
            (
                (
                    w.index,
                    p.id,
                    p.zone,
                    p.partner,
                    p.married,
                    p.parity,
                    json.dumps(snapshot(p), separators=(",", ":")),
                )
                for p in residents
            ),
        )
        if final:
            # @spec SPEC-043#REQ-002 @adr ADR-018#DEC-002
            db.execute(
                "INSERT INTO naming VALUES(?)",
                (json.dumps(self.book.options if self.book else None),),
            )
            db.execute(
                "INSERT INTO metadata VALUES(3,?,?)",
                (json.dumps(asdict(w.cfg)), json.dumps(FIELDS)),
            )
            db.execute(
                "INSERT INTO warmup VALUES(?)", (json.dumps(w.burn.report() if w.burn else None),)
            )
        db.commit()


@contextmanager
def record(path: Path, stride: int, book: NameBook | None = None) -> Iterator[Recorder]:
    # @spec SPEC-042#REQ-001 @adr ADR-017#DEC-001
    if stride < 1:
        raise ValueError("stride must be positive")
    path.touch(exist_ok=False)
    with closing(sqlite3.connect(path)) as db:
        db.executescript(SCHEMA)
        yield Recorder(db, stride, book)
