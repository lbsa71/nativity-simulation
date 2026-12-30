"""Run stable individual and pair effects with Swedish controls."""

import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from functools import partial
from pathlib import Path

from .age_panel import SEEDS, Row
from .fecundability import check
from .flow_graph import Signals
from .flow_people import Population
from .maternal_panel import simulate
from .progression import Tracker

# @spec SPEC-067#REQ-003 @adr ADR-041#DEC-003
SETTINGS: dict[str, Signals] = {
    "control": {},
    "individual": {"individual": 0.2},
    "mild": {"individual": 0.2, "pair": 0.1},
    "pair": {"individual": 0.2, "pair": 0.2},
    "matched": {"individual": 0.2, "extra_individual": 0.2},
}
RULES = tuple(SETTINGS)
type Job = tuple[int, str, str, str]


def design() -> list[Job]:
    # @spec SPEC-067#REQ-003 @adr ADR-041#DEC-003
    return [
        (s, a, m, r)
        for s in SEEDS
        for r in RULES
        for a, m in (("reference", "live"), ("reference", "free"), ("restart_reference", "free"))
    ]


def events(w: Population) -> list[Row]:
    # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
    out = []
    for e in w.log:
        kind = str(e["event"])
        if kind not in {
            "attempts",
            "matches",
            "separations",
            "born",
            "deaths",
            "emigrants",
            "deliveries",
            "ivf_starts",
            "iui_starts",
            "loss",
            "termination",
        } and not kind.endswith("_conceptions"):
            continue
        person = e["mother"] if kind == "born" else e["person"]
        if kind == "deliveries":
            kind = "prior"
            other = e["prior"]
        elif kind in ("emigrants", "deaths") or kind.endswith("_starts"):
            other = 0
        else:
            other = e.get("father", e.get("partner", 0))
        out.append(dict(at=e["at"], person=person, other=other, event=kind))
    return out


def run(job: Job, bank: Path) -> tuple[list[Row], ...]:
    # @spec SPEC-067#REQ-003 @adr ADR-041#DEC-003
    seed, arm, mode, rule = job
    trace = Tracker()
    history: list[Row] = []

    def observe(w: Population) -> None:
        # @spec SPEC-067#REQ-003 @adr ADR-041#DEC-003
        if w.index == 0:
            check(SETTINGS[rule])
            w.cfg.fecundability = SETTINGS[rule] or None
        elif arm == "reference":
            history.extend(events(w))
        if mode == "live":
            trace.observe(w)

    _, _, years, cells = simulate((seed, arm, mode, "weighted"), bank, observer=observe)
    follow = [r for r in trace.summarize() if r["group"] == "birth" and r["label"] == "all"]
    for row in years + cells + follow + history:
        row.update(seed=seed, arm=arm, mode=mode, rule=rule)
    return years, cells, follow, history


def main() -> None:
    # @spec SPEC-067#REQ-003 @adr ADR-041#DEC-003
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=True)
    jobs = design()
    names = ("panel67", "cohorts67", "follow67", "events67")
    with ExitStack() as stack, ProcessPoolExecutor(args.workers) as pool:
        files = [
            stack.enter_context((args.folder / f"{name}.csv").open("x", newline=""))
            for name in names
        ]
        for i, result in enumerate(pool.map(partial(run, bank=args.bank), jobs), 1):
            if i == 1:
                writers = [
                    csv.DictWriter(f, fieldnames=list(rows[0]))
                    for f, rows in zip(files, result, strict=True)
                ]
                for writer in writers:
                    writer.writeheader()
            for writer, rows in zip(writers, result, strict=True):
                writer.writerows(rows)
            if i % 15 == 0:
                for f in files:
                    f.flush()
                print(i, "of", len(jobs), flush=True)


if __name__ == "__main__":
    main()
