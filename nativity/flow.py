"""Run, describe and inspect the exploratory family model."""

import argparse
import json
import sqlite3
from collections import Counter, defaultdict
from collections.abc import Callable
from contextlib import ExitStack
from dataclasses import asdict
from pathlib import Path
from typing import Any

from .explore import Archive, render
from .flow_events import World
from .flow_graph import EDGES, NAMES
from .flow_people import MOTIVES, Config, Person
from .naming import NameBook
from .storage import record

# @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
type Record = dict[str, Any]
type Writer = Callable[[Record], None]
FLOWS = (
    "born",
    "deaths",
    "immigrants",
    "emigrants",
    "attempts",
    # @spec SPEC-039#REQ-002 @adr ADR-015#DEC-004
    "first_attempts",
    "later_attempts",
    "planned_conceptions",
    "default_conceptions",
    "planned_born",
    "default_born",
    "loss",
    "termination",
    "first",
    "siblings",
    "deliveries",
    "twins",
    "matches",
    "separations",
    "moves",
    "pregnancy_exit",
    # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
    "marriages",
    "divorces",
    "cohab_splits",
    "blended_matches",
    "first_shared_deliveries",
    "children_separated",
    # @spec SPEC-040#REQ-002 @adr ADR-016#DEC-001
    "ivf_starts",
    "iui_starts",
    "ivf_conceptions",
    "iui_conceptions",
    "ivf_born",
    "iui_born",
    "unpartnered_born",
)


def observe(w: World) -> Record:
    # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
    women = [p for p in w.people.values() if p.female and 18 <= w.time - p.born < 50]
    signals = {}
    regions = {}
    for zone, events in w.regional.items():
        local = [p for p in women if p.zone == zone]
        regions[zone] = dict(
            women=len(local),
            born=events["born"],
            attempts=events["attempts"],
            residents=sum(p.zone == zone for p in w.people.values()),
            longing=sum(p.wish["F"] for p in local) / len(local) if local else None,
            avoidance=sum(p.wish["G"] for p in local) / len(local) if local else None,
        )
    for group in ("wish", "birth"):
        signals[group] = {
            key: sum(getattr(p, group)[key] for p in women) / len(women) if women else None
            for key in NAMES[group]
        }
    return dict(
        tick=w.index,
        digital=w.digital,
        regions=regions,
        end=w.time,
        population=len(w.people),
        women=len(women),
        pregnant=sum(bool(p.pregnancy) for p in w.people.values()),
        trying=sum(p.trying for p in women),
        place=w.place.copy(),
        # @spec SPEC-039#REQ-002 @adr ADR-015#DEC-004
        norm=w.norm.copy(),
        signals=signals,
        **({k: 0 for k in FLOWS} | dict(w.events)),
    )


def cohorts(w: World) -> list[Record]:
    # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
    groups: dict[int, list[Person]] = defaultdict(list)
    for p in w.people.values():
        groups[p.cohort].append(p)
    rows = []
    for year, group in sorted(groups.items()):
        women = [p for p in group if p.female]
        counts = Counter(min(6, p.parity) for p in women)
        rows.append(
            dict(
                year=year,
                residents=len(group),
                women=len(women),
                parity_0_to_6plus=[counts[i] for i in range(7)],
                children=sum(p.parity for p in women),
            )
        )
    return rows


def run(
    cfg: Config, write: Writer | None = None, *, observer: Callable[[World], None] | None = None
) -> Record:
    # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
    w = World(cfg)
    # @spec SPEC-046#REQ-002 @adr ADR-020#DEC-002
    opening = observe(w) if cfg.opening else None
    # @spec SPEC-041#REQ-001 @adr ADR-016#DEC-003
    w.record = write is not None or observer is not None
    if observer:
        observer(w)
    rows = []
    totals: Counter[str] = Counter(dict.fromkeys(FLOWS, 0))
    # @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
    before: list[Record] = []
    initial = opening
    prior: Counter[str] = Counter()
    if w.burn:
        initial = observe(w)
        opening = None
    while not w.finished:
        warming = w.burn is not None and w.burn.study_tick is None
        w.tick()
        row = observe(w)
        if warming and w.burn:
            before.append(row | {"founders": w.burn.report()})
            prior.update(w.events)
            if w.boundary:
                opening = row | {k: 0 for k in set(FLOWS) | set(w.events)}
        else:
            rows.append(row)
            totals.update(w.events)
        if observer:
            observer(w)
        if write:
            # @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
            phase = {"phase": "warmup" if warming else "study"} if w.burn else {}
            for event in w.log:
                write(event | phase)
            for person in w.people.values():
                write(dict(tick=w.index, event="state", state=asdict(person), **phase))
    return dict(
        synthetic=True,
        scenario=asdict(cfg),
        weights=w.net.weights,
        opening=opening,
        names=NAMES,
        motives=MOTIVES,
        totals=dict(totals),
        ticks=rows,
        cohorts=cohorts(w) if rows else [],
        **(
            {"warmup": w.burn.report() | dict(opening=initial, ticks=before, totals=dict(prior))}
            if w.burn
            else {}
        ),
    )


def main() -> None:
    # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path)
    # @spec SPEC-045#REQ-002 @adr ADR-019#DEC-002
    parser.add_argument("--clock", choices=["step", "continuous"])
    # @spec SPEC-054#REQ-001 @adr ADR-028#DEC-001
    parser.add_argument("--warmup", choices=["none", "residents", "deaths"])
    parser.add_argument("--warmup-limit", type=int)
    parser.add_argument("--describe", action="store_true")
    parser.add_argument("--template", action="store_true", help="Print a runnable JSON scenario")
    parser.add_argument("--history", type=Path)
    # @spec SPEC-041#REQ-001 @adr ADR-016#DEC-003
    # @spec SPEC-042#REQ-001 @adr ADR-017#DEC-001
    # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
    parser.add_argument(
        "--naming", type=Path, help="Optional naming traditions JSON for either viewer"
    )
    viewer = parser.add_mutually_exclusive_group()
    viewer.add_argument("--explore", type=Path, help="Standalone HTML life viewer")
    viewer.add_argument("--sqlite", type=Path, help="Create a new SQLite life archive")
    parser.add_argument(
        "--stride", type=int, help="Ticks between viewer snapshots (default one year)"
    )
    parser.add_argument("--output", type=Path)
    parser.add_argument("--cohorts", help="Birth year weights, e.g. 1990:1,1995:2")
    for key in ("population", "start", "years", "ticks", "seed"):
        parser.add_argument("--" + key, type=int)
    args = parser.parse_args()
    if args.template:
        print(json.dumps(asdict(Config(weights=EDGES.copy())), indent=2))
        return
    if args.describe:
        print(
            json.dumps(
                dict(names=NAMES, weights=EDGES, motives=MOTIVES, scenario=asdict(Config())),
                indent=2,
            )
        )
        return
    try:
        paths = [
            file.resolve()
            for file in (
                args.output,
                args.config,
                args.history,
                args.explore,
                args.sqlite,
                args.naming,
            )
            if file
        ]
        if args.stride is not None and not (args.explore or args.sqlite):
            raise ValueError("--stride requires --explore or --sqlite")
        if len(set(paths)) != len(paths):
            raise ValueError("config, output, history and explorer must be distinct files")
        data = json.loads(args.config.read_text(encoding="utf-8-sig")) if args.config else {}
        if not isinstance(data, dict):
            raise ValueError("scenario must be an object")
        for key in ("population", "start", "years", "ticks", "seed"):
            if getattr(args, key) is not None:
                data[key] = getattr(args, key)
        if args.warmup:
            data["warmup"] = args.warmup
        if args.warmup_limit is not None:
            data["warmup_limit"] = args.warmup_limit
        if args.clock:
            data["clock"] = args.clock
        if args.cohorts is not None:
            data["cohorts"] = {
                k: float(v) for k, v in (s.split(":") for s in args.cohorts.split(","))
            }
        cfg = Config.parse(json.dumps(data))
        # @spec SPEC-042#REQ-001 @adr ADR-017#DEC-001
        stride = cfg.ticks if args.stride is None else args.stride
        # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
        if args.naming and not (args.explore or args.sqlite):
            raise ValueError("--naming requires --explore or --sqlite")
        book = NameBook.load(cfg.seed, args.naming) if args.sqlite or args.explore else None
        archive = Archive(stride, book) if args.explore else None
        for path in (args.history, args.output, args.explore, args.sqlite):
            if path:
                path.parent.mkdir(parents=True, exist_ok=True)
        with ExitStack() as stack:
            sink = (
                stack.enter_context(record(args.sqlite, stride, book)) if args.sqlite else archive
            )
            writer = None
            if args.history:
                f = stack.enter_context(args.history.open("w", encoding="utf-8"))

                def emit(row: Record) -> None:
                    f.write(json.dumps(row) + "\n")

                writer = emit
            result = run(cfg, writer, observer=sink.observe if sink else None)
        if args.explore and archive:
            template = Path(__file__).with_name("viewer.html").read_text(encoding="utf-8")
            args.explore.write_text(render(archive.data, template), encoding="utf-8")
        if args.output:
            args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(
            json.dumps(
                dict(
                    synthetic=True,
                    # @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
                    population=(result["ticks"] or result["warmup"]["ticks"])[-1]["population"],
                    warmup={
                        k: v
                        for k, v in result.get("warmup", {}).items()
                        if k not in ("opening", "ticks", "totals")
                    },
                    totals=result["totals"],
                    cohorts=result["cohorts"],
                ),
                indent=2,
            )
        )
    except (ValueError, OSError, sqlite3.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
