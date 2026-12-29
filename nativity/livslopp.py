"""Read one completed SQLite archive in the local Livslopp viewer."""

import argparse
import json
import secrets
import sqlite3
import webbrowser
from contextlib import closing
from dataclasses import dataclass
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl, urlsplit

from .explore import FIELDS, render
from .pyramid import bins

# @spec SPEC-042#REQ-002 @adr ADR-017#DEC-002
PAGE = 50
# @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
ORIGINS = {
    "": "1",
    "founder": "p.entered=0",
    "later": "p.entered>0",
    "birth": "EXISTS (SELECT 1 FROM events e WHERE e.id=p.id AND e.kind='born' AND e.tick<=:t)",
    "immigrant": (
        "EXISTS (SELECT 1 FROM events e WHERE e.id=p.id AND e.kind='immigrants' AND e.tick<=:t)"
    ),
}
EVENTS = {
    "divorces": "kind='divorces'",
    "separations": "kind='separations'",
    "children_separated": "kind='children_separated'",
    "blended": "detail='blended'",
    "solo": "kind IN ('ivf_starts','iui_starts')",
    "soloChild": "kind='child' AND detail IN ('ivf','iui')",
}
FILTERS = {
    "": "1",
    "exit": "1",
    "single": "s.partner=0 AND p.born<=:adult",
    "partner": "s.partner<>0",
    "married": "s.married=1",
    "parent": "s.parity>0",
    "minor": "p.born>:adult",
}


@dataclass(frozen=True)
class Selection:
    tick: int
    pid: int = 0
    page: int = 0
    search: str = ""
    group: str = ""
    zone: str = ""
    cohort: int = 0
    random: bool = False
    # @spec SPEC-049#REQ-002 @adr ADR-023#DEC-002
    pyramid: bool = False
    # @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
    origin: str = ""

    @classmethod
    def parse(cls, q: dict[str, str]) -> "Selection":
        # @spec SPEC-042#REQ-002 @adr ADR-017#DEC-002
        numbers = [int(q.get(k) or 0) for k in ("tick", "id", "page", "cohort")]
        group = q.get("filter", "")
        zone = q.get("zone", "")
        if (
            min(numbers) < 0
            or max(numbers) > 2**53
            or zone not in ("", "city", "rural")
            or q.get("origin", "") not in ORIGINS
            or group not in EVENTS
            and group not in FILTERS
        ):
            raise ValueError("Invalid selection")
        t, pid, page, cohort = numbers
        return cls(
            t,
            pid,
            page,
            q.get("search", "").strip(),
            group,
            zone,
            cohort,
            q.get("random") == "1",
            q.get("pyramid") == "1",
            q.get("origin", ""),
        )


def connect(path: Path) -> sqlite3.Connection:
    # @spec SPEC-042#REQ-002 @adr ADR-017#DEC-002
    db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    # @spec SPEC-043#REQ-002 @adr ADR-018#DEC-002
    db.create_function("name_lower", 1, str.lower, deterministic=True)
    db.execute("PRAGMA query_only=ON")
    db.execute("PRAGMA trusted_schema=OFF")
    # @spec SPEC-042#REQ-003 @adr ADR-017#DEC-003
    # Hold a single read snapshot. Pages are mapped on demand when SQLite supports it.
    db.execute("PRAGMA mmap_size=536870912")
    db.execute("BEGIN")
    return db


def manifest(db: sqlite3.Connection) -> dict[str, Any]:
    # @spec SPEC-042#REQ-001 @adr ADR-017#DEC-001
    row = db.execute("SELECT version,scenario,fields FROM metadata").fetchone()
    # @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
    if not row or row[0] not in (1, 2, 3) or json.loads(row[2]) != list(FIELDS):
        raise ValueError("Incomplete or incompatible life archive")
    return dict(
        scenario=json.loads(row[1]),
        warmup=json.loads(db.execute("SELECT summary FROM warmup").fetchone()[0])
        if row[0] == 3
        else None,
        fields=FIELDS,
        people={},
        sqlite=True,
        # @spec SPEC-043#REQ-002 @adr ADR-018#DEC-002
        naming=json.loads(db.execute("SELECT options FROM naming").fetchone()[0])
        if row[0] >= 2
        else None,
        frames=[dict(f) for f in db.execute("SELECT * FROM frames ORDER BY tick")],
        cohorts=[r[0] for r in db.execute("SELECT DISTINCT cohort FROM people ORDER BY cohort")],
    )


# @spec SPEC-043#REQ-002 @adr ADR-018#DEC-002
AS_OF = """coalesce((SELECT detail FROM events e WHERE e.id=p.id AND e.kind='name_change'
             AND e.tick<=:t ORDER BY e.tick DESC,e.rowid DESC LIMIT 1),p.name)"""


def selection_sql(q: Selection, now: float) -> tuple[str, dict[str, Any]]:
    # @spec SPEC-042#REQ-002 @adr ADR-017#DEC-002
    params: dict[str, Any] = dict(t=q.tick, adult=now - 18 + 1e-8, zone=q.zone, cohort=q.cohort)
    if q.group == "exit":
        src = " FROM people p WHERE p.exit<=:t"
    else:
        src = " FROM states s JOIN people p ON p.id=s.id WHERE s.tick=:t"
        if q.zone:
            src += " AND s.zone=:zone"
    if q.group in EVENTS:
        # @spec SPEC-042#REQ-003 @adr ADR-017#DEC-003
        # Scan events once per group, avoiding a history scan for each resident.
        src += " AND s.id IN (SELECT id FROM events WHERE tick<=:t AND " + EVENTS[q.group] + ")"
    else:
        src += " AND " + FILTERS[q.group]
    # @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
    if q.origin:
        src += " AND " + ORIGINS[q.origin]
    if q.cohort:
        src += " AND p.cohort=:cohort"
    if q.search:
        digits = q.search.removeprefix("#")
        if digits.isascii() and digits.isdecimal():
            src += " AND p.id=:pid"
            params["pid"] = digits if not digits.startswith("0") else "none"
        else:
            # @spec SPEC-043#REQ-002 @adr ADR-018#DEC-002
            src += f" AND instr(name_lower({AS_OF}),:term)>0"
            params["term"] = q.search.lower()
    return src, params


def read_page(db: sqlite3.Connection, cfg: dict[str, Any], q: Selection) -> dict[str, Any]:
    # @spec SPEC-042#REQ-002 @adr ADR-017#DEC-002
    row = db.execute("SELECT population FROM frames WHERE tick=?", (q.tick,)).fetchone()
    if not row:
        raise ValueError("Unknown tick")
    src, params = selection_sql(q, cfg["start"] + q.tick / cfg["ticks"])
    if not (q.group or q.search or q.cohort or q.zone or q.origin):
        count = row[0]
    else:
        count = db.execute("SELECT count(*)" + src, params).fetchone()[0]
    target = secrets.randbelow(count) if q.random and count else None
    page = target // PAGE if target is not None else min(q.page, max(0, (count - 1) // PAGE))
    params["offset"] = page * PAGE
    params["size"] = PAGE
    ids = [
        r[0]
        for r in db.execute(
            "SELECT p.id"
            + src
            + " ORDER BY "
            + ("p.id" if q.group == "exit" else "s.id")
            + " LIMIT :size OFFSET :offset",
            params,
        )
    ]
    selected = ids[target % PAGE] if target is not None else q.pid or (ids[0] if ids else 0)
    people: dict[int, dict[str, Any]] = {}
    states = {}
    series = {}
    for pid in set(ids + [selected]) - {0}:
        # @spec SPEC-043#REQ-002 @adr ADR-018#DEC-002
        person = db.execute(
            f"SELECT p.*,{AS_OF} AS current FROM people p WHERE p.id=:id", {"id": pid, "t": q.tick}
        ).fetchone()
        if not person:
            raise ValueError("Unknown person")
        people[pid] = dict(person)
        people[pid]["name"] = people[pid].pop("current")
        people[pid].pop("search")
        if person["exit"] is not None and person["exit"] > q.tick:
            people[pid]["exit"] = None
        current = db.execute(
            "SELECT data FROM states WHERE tick=? AND id=?", (q.tick, pid)
        ).fetchone()
        if current:
            states[pid] = json.loads(current[0])
    if selected:
        p = people[selected]
        events = db.execute(
            "SELECT tick,kind,peer,detail FROM events WHERE id=? AND tick<=? ORDER BY tick,rowid",
            (selected, q.tick),
        )
        p["events"] = [list(e) for e in events]
        # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
        p["parent_exits"] = {
            pid: [tick, kind]
            for pid, tick, kind in db.execute(
                """SELECT id,tick,kind FROM events WHERE id IN (?,?) AND tick<=?
                AND kind IN ('deaths','emigrants')""",
                (p["mother"], p["father"], q.tick),
            )
        }
        relatives = {p["mother"], p["father"], *(event[2] for event in p["events"])}
        if selected in states:
            relatives.add(states[selected][FIELDS.index("partner")])
            series = {
                tick: json.loads(data)
                for tick, data in db.execute(
                    "SELECT tick,data FROM states WHERE id=? AND tick<=?", (selected, q.tick)
                )
            }
        for pid in relatives - {0} - people.keys():
            people[pid] = dict(
                db.execute(
                    f"SELECT born,female,{AS_OF} AS name FROM people p WHERE p.id=:id",
                    {"id": pid, "t": q.tick},
                ).fetchone()
            )
    # @spec SPEC-049#REQ-002 @adr ADR-023#DEC-002
    pyramid = None
    if q.pyramid:
        now = cfg["start"] + q.tick / cfg["ticks"]
        cells = db.execute(
            """SELECT p.female, CAST(?-p.born+1e-8 AS INTEGER) AS age, count(*)
            FROM states s JOIN people p ON p.id=s.id WHERE s.tick=? GROUP BY p.female,age""",
            (now, q.tick),
        )
        pyramid = bins((r[0], r[1], r[2]) for r in cells)
    return dict(
        pyramid=pyramid,
        ids=ids,
        people=people,
        states=states,
        series=series,
        page=page,
        pages=(count + PAGE - 1) // PAGE,
        count=count,
        selected=selected,
    )


def serve(path: Path, port: int, open_browser: bool) -> None:
    # @spec SPEC-042#REQ-002 @adr ADR-017#DEC-002
    with closing(connect(path)) as db:
        data = manifest(db)
        template = Path(__file__).with_name("viewer.html").read_text(encoding="utf-8")
        html = render(data, template).encode()

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self) -> None:
                # @spec SPEC-042#REQ-002 @adr ADR-017#DEC-002
                if self.headers.get("Host") != address:
                    self.send_error(403)
                    return
                url = urlsplit(self.path)
                if url.path == "/":
                    body, mime = html, "text/html"
                elif url.path == "/page":
                    try:
                        q = Selection.parse(dict(parse_qsl(url.query, max_num_fields=12)))
                        body = json.dumps(read_page(db, data["scenario"], q)).encode()
                        mime = "application/json"
                    except (ValueError, OverflowError):
                        self.send_error(400)
                        return
                else:
                    self.send_error(404)
                    return
                self.send_response(200)
                self.send_header("Content-Type", mime + "; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.send_header("Cache-Control", "no-store")
                self.send_header("Cross-Origin-Resource-Policy", "same-origin")
                self.end_headers()
                try:
                    self.wfile.write(body)
                except ConnectionError:
                    pass

        with HTTPServer(("127.0.0.1", port), Handler) as server:
            address = f"127.0.0.1:{server.server_port}"
            print(f"http://{address}/", flush=True)
            if open_browser:
                webbrowser.open(f"http://{address}/")
            server.serve_forever()


def main() -> None:
    # @spec SPEC-042#REQ-002 @adr ADR-017#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("--port", type=int, default=0)
    parser.add_argument("--open", action="store_true")
    args = parser.parse_args()
    try:
        serve(args.database, args.port, args.open)
    except KeyboardInterrupt:
        pass
    except (OSError, ValueError, sqlite3.Error, OverflowError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
