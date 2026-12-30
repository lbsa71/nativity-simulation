"""Check the frozen replay, waiting windows and full-cohort interventions."""

import argparse
import csv
from collections import Counter
from pathlib import Path
from statistics import mean

from .age_panel import ROOT, SEEDS, Row
from .decision_panel import RULES, design
from .first_report import spread
from .parity_report import read
from .progression_report import comparisons, reconcile, verify


def check_counts(prior: int, n: int) -> None:
    # @spec SPEC-066#REQ-001 @adr ADR-040#DEC-001
    if n != {1: 1092, 2: 369}[prior]:
        raise ValueError("Selection differs from SPEC-065")


def waiting(rows: list[Row]) -> list[Row]:
    # @spec SPEC-066#REQ-001 @adr ADR-040#DEC-001
    result = []
    categories = ("plan", "age", "mother", "partner", "both", "waiting", "outside")
    flags = ("different", "faster", "low", "added", "attempt8", "pregnant8", "birth8", "exit8")
    for prior in (1, 2):
        sample = [r for r in rows if int(r["prior"]) == prior]
        check_counts(prior, len(sample))
        for r in sample:
            if abs(sum(float(r[k]) for k in categories) - 30) > 1e-6 or r["rule"] != "control":
                raise ValueError("Invalid exposure")
        for label in ("all", "never", "intermittent", "full"):
            group = [
                r
                for r in sample
                if label == "all"
                or label
                == (
                    "never"
                    if float(r["waiting"]) < 1e-7
                    else "full"
                    if float(r["waiting"]) > 30 - 1e-7
                    else "intermittent"
                )
            ]
            if group:
                times = {k: mean(float(r[k]) for r in group) for k in categories}
                counts = {k: sum(int(r[k]) for r in group) for k in flags}
                result.append(dict(prior=prior, group=label, n=len(group), **times, **counts))
    return result


def stages(rows: list[Row], rules: tuple[str, ...] = RULES) -> list[Row]:
    # @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
    data = {}
    for r in rows:
        reconcile(r)
        key = (r["rule"], int(r["prior"]), int(r["months"]), int(r["seed"]))
        if key in data or (r["mode"], r["group"], r["label"]) != ("live", "birth", "all"):
            raise ValueError("Invalid cohort")
        data[key] = Counter(
            {
                k: int(v)
                for k, v in r.items()
                if k not in ("seed", "arm", "mode", "rule", "prior", "group", "label", "months")
            }
        )
    reference = {
        (int(r["prior"]), int(r["months"])): r
        for r in read(ROOT / "docs/stages65.csv")
        if r["rule"] == "control" and r["label"] == "all" and r["group"] == "birth"
    }
    result = []
    # @spec SPEC-067#REQ-003 @adr ADR-041#DEC-003
    for rule in rules:
        for prior in (1, 2):
            for m in (12, 24, 36, 60, 96):
                totals: Counter[str] = Counter()
                control: Counter[str] = Counter()
                for s in SEEDS:
                    cell = data[rule, prior, m, s]
                    if cell["n"] != data[rule, prior, 12, s]["n"]:
                        raise ValueError("Follow-up truncated")
                    totals.update(cell)
                    control.update(data["control", prior, m, s])
                if any(int(reference[prior, m][k]) != v for k, v in control.items()):
                    raise ValueError("Control differs from SPEC-065")
                row: Row = dict(rule=rule, prior=prior, months=m, **totals)
                for k in ("attempt", "pregnant", "delivery"):
                    effects = []
                    for omit in (None, *SEEDS):
                        new = data[rule, prior, m, omit] if omit is not None else Counter()
                        old = data["control", prior, m, omit] if omit is not None else Counter()
                        effects.append(
                            100
                            * (
                                (totals[k] - new[k]) / (totals["n"] - new["n"])
                                - (control[k] - old[k]) / (control["n"] - old["n"])
                            )
                        )
                    row[k + "_delta_pp"] = effects[0]
                    row[k + "_paired_two_se"] = spread(effects[1:])
                result.append(row)
    if len(data) != len(result) * len(SEEDS):
        raise ValueError("Unexpected follow-up")
    return result


def main() -> None:
    # @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    folder = args.folder
    selected = waiting(read(folder / "picked66.csv"))
    follow = stages(read(folder / "follow66.csv"))
    groups = verify(read(folder / "panel66.csv"), design())
    paths, scores, checks = comparisons(groups, read(folder / "cohorts66.csv"), args.archive, RULES)
    for name, rows in [
        ("waiting66", selected),
        ("stages66", follow),
        ("paths66", paths),
        ("contrasts66", scores),
        ("rates66", checks),
    ]:
        with (folder / (name + ".csv")).open("x", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
