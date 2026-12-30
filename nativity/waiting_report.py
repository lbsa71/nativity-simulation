"""Audit exposure and compare sibling trajectories under paired response policies."""

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path

from .age_panel import ROOT, SEEDS, Row
from .decision_report import stages
from .first_report import spread
from .parity_report import read
from .progression_report import comparisons, verify
from .waiting_panel import EVENTS, RULES, design


def summarize(rows: list[Row]) -> list[Row]:
    # @spec SPEC-068#REQ-002 @adr ADR-042#DEC-002
    totals: dict[tuple[str, str, str, int], Counter[str]] = defaultdict(Counter)
    expected = {(seed, a, m, r, p) for seed, a, m, r in design() for p in range(4)}
    for row in rows:
        a, m, r, p = row["arm"], row["mode"], row["rule"], int(row["prior"])
        key = (int(row["seed"]), a, m, r, p)
        if key not in expected:
            raise ValueError("Unexpected activity")
        expected.remove(key)
        c = Counter({k: int(row[k]) for k in EVENTS})
        if not (
            0 <= c["wait_restart"] <= c["wait_pause"] <= c["wait_review"]
            and 0 <= c["wait_split"] <= c["wait_exposed"]
        ):
            raise ValueError("Inconsistent reviews")
        totals[a, m, r, p].update(c)
    if expected:
        raise ValueError("Missing activity")
    return [dict(arm=a, mode=m, rule=r, prior=p, **c) for (a, m, r, p), c in totals.items()]


def effects(rows: list[Row]) -> list[Row]:
    # @spec SPEC-068#REQ-002 @adr ADR-042#DEC-002
    groups = {(r["rule"], int(r["prior"]), int(r["months"]), int(r["seed"])): r for r in rows}
    result = []
    for p in (1, 2):
        for m in (12, 24, 36, 60, 96):
            for outcome in ("attempt", "pregnant", "retry", "separation", "delivery"):
                rates = {}
                for rule in RULES:
                    cells = [groups[rule, p, m, s] for s in SEEDS]
                    n = sum(int(c["n"]) for c in cells)
                    k = sum(int(c[outcome]) for c in cells)
                    rates[rule] = [100 * k / n] + [
                        100 * (k - int(c[outcome])) / (n - int(c["n"])) for c in cells
                    ]
                for rule, ref in (
                    ("pause", "pair"),
                    ("strain", "pair"),
                    ("support", "pair"),
                    ("both", "pair"),
                    ("matched_both", "matched"),
                    ("both", "matched_both"),
                    ("both", "pause"),
                    ("interaction", "additive"),
                ):
                    # @spec SPEC-068#REQ-002 @adr ADR-042#DEC-002
                    if rule == "interaction":
                        delta = [
                            b - x - y + z
                            for b, x, y, z in zip(
                                rates["both"],
                                rates["pause"],
                                rates["strain"],
                                rates["pair"],
                                strict=True,
                            )
                        ]
                    else:
                        delta = [x - y for x, y in zip(rates[rule], rates[ref], strict=True)]
                    result.append(
                        dict(
                            rule=rule,
                            reference=ref,
                            prior=p,
                            months=m,
                            outcome=outcome,
                            delta_pp=delta[0],
                            paired_two_se=spread(delta[1:]),
                        )
                    )
    return result


def main() -> None:
    # @spec SPEC-068#REQ-002 @adr ADR-042#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    folder = args.folder
    groups = verify(read(folder / "panel68.csv"), design())
    activity = summarize(read(folder / "activity68.csv"))
    follow = read(folder / "follow68.csv")
    cohort = stages(follow, RULES)
    previous = {(r["rule"], r["prior"], r["months"]): r for r in read(ROOT / "docs/stages67.csv")}
    for row in cohort:
        if row["rule"] in ("control", "pair", "matched"):
            old = previous[row["rule"], str(row["prior"]), str(row["months"])]
            if any(float(old[k]) != v for k, v in row.items() if k != "rule"):
                raise ValueError("Reference cohort changed")
    paths, scores, rates = comparisons(groups, read(folder / "cohorts68.csv"), args.archive, RULES)
    for name, rows in (
        ("reviews", activity),
        ("stages", cohort),
        ("effects", effects(follow)),
        ("paths", paths),
        ("contrasts", scores),
        ("rates", rates),
    ):
        with (folder / (name + "68.csv")).open("x", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
