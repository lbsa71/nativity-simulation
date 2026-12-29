"""Check paired age experiments against Swedish births and decompose changes."""

import argparse
import csv
from collections.abc import Sequence
from itertools import permutations
from math import isclose, sqrt
from pathlib import Path
from statistics import mean, stdev

from .age_panel import ROOT, SEEDS, SIZE, YEARS, Row, scenarios
from .migration import OPENING

# @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
FACTORIAL = ("none", "D", "P", "B", "DP", "DB", "PB", "DPB")
SCALE = OPENING / SIZE
type Panel = dict[tuple[int, str, int], Row]


def check(rows: list[Row]) -> Panel:
    # @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
    panel = {(int(r["seed"]), r["case"], int(r["year"])): r for r in rows}
    keys = {(s, k, y) for s in SEEDS for k in scenarios() for y in YEARS}
    if set(panel) != keys or len(rows) != len(keys):
        raise ValueError("Incomplete panel or duplicated rows")
    for s in SEEDS:
        for c in scenarios():
            n = SIZE
            for y in YEARS:
                r = panel[s, c, y]
                if int(r["opening"]) != n:
                    raise ValueError("Opening mismatch")
                n += int(r["born"]) - int(r["deaths"]) + int(r["immigrants"]) - int(r["emigrants"])
                if (
                    int(r["closing"]) != n
                    or int(r["born"]) != int(r["first"]) + int(r["siblings"])
                    or int(r["born"])
                    != sum(int(r[k]) for k in ("under30", "age30_34", "age35plus"))
                ):
                    raise ValueError("Inconsistent totals")
    return panel


def interval(x: Sequence[float]) -> tuple[float, float]:
    # @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
    return mean(x), 2 * stdev(x) / sqrt(len(x))


def contrast(before: Sequence[float], after: Sequence[float]) -> float:
    # @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
    return mean(before) - mean(after)


def fit(value: float, spread: float, observed: float, percent: float) -> str:
    # @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
    bias = abs(value - observed)
    margin = observed * percent / 100
    if bias + spread <= margin:
        return "pass"
    return "miss" if bias - spread > margin else "uncertain"


def attribution(arms: dict[str, float]) -> dict[str, float]:
    # @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
    if not set(FACTORIAL) <= arms.keys():
        raise ValueError("Missing factorial arm")
    base = arms["none"]
    full = arms["DPB"]
    result = dict(extra=full - base, interaction=full - base - sum(arms[k] - base for k in "DPB"))
    for k in "DPB":
        result[k] = 0.0
        result["without_" + k] = full - arms["DPB".replace(k, "")]
    for order in permutations("DPB"):
        previous = "none"
        for k in order:
            new = "".join(j for j in "DPB" if j in previous or j == k)
            result[k] += (arms[new] - arms[previous]) / 6
            previous = new
    if not isclose(sum(result[k] for k in "DPB"), full - base, abs_tol=1e-8):
        raise ValueError("Contributions do not reconcile")
    for name in arms.keys() - set(FACTORIAL):
        result["vs_" + name] = full - arms[name]
    return result


def targets() -> dict[int, dict[str, int]]:
    # @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
    result = {}
    with (ROOT / "docs/scb-cohorts57.csv").open(encoding="utf-8") as stream:
        for r in csv.DictReader(stream):
            y = int(r["year"])
            if y not in YEARS:
                continue
            result[y] = dict(
                born=int(r["total"]),
                under30=int(r["young"]) + sum(int(r[f"b{a}"]) for a in range(15, 30)),
                age30_34=sum(int(r[f"b{a}"]) for a in range(30, 35)),
                age35plus=int(r["old"]) + sum(int(r[f"b{a}"]) for a in range(35, 49)),
            )
    return result


def evaluate(rows: list[Row]) -> list[Row]:
    # @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
    panel = check(rows)
    observed = targets()
    output: list[Row] = []
    for y in YEARS:
        for arm in scenarios():
            for metric, actual in observed[y].items():
                estimate, spread = interval([SCALE * int(panel[s, arm, y][metric]) for s in SEEDS])
                output.append(
                    dict(
                        period=str(y),
                        kind=metric,
                        arm=arm,
                        value=estimate,
                        two_se=spread,
                        observed=actual,
                        share=None,
                        share_two_se=None,
                        status=fit(estimate, spread, actual, 5 if metric == "born" else 15),
                    )
                )
    # @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
    for name, before, after in [
        ("endpoints", [2016], [2024]),
        ("triennia", [2016, 2017, 2018], [2022, 2023, 2024]),
    ]:
        target = contrast(
            [observed[y]["born"] for y in before], [observed[y]["born"] for y in after]
        )
        changes = []
        extras = []
        for s in SEEDS:
            arms = {}
            for arm in scenarios():
                left = [SCALE * int(panel[s, arm, y]["born"]) for y in before]
                right = [SCALE * int(panel[s, arm, y]["born"]) for y in after]
                arms[arm] = contrast(left, right)
            changes.append(arms)
            extras.append(attribution(arms))
        for kind, batch in (("decline", changes), ("contrast", extras)):
            for key in sorted(batch[0]):
                v, e = interval([r[key] for r in batch])
                output.append(
                    dict(
                        period=name,
                        kind=kind,
                        arm=key,
                        value=v,
                        two_se=e,
                        observed=target,
                        share=100 * v / target,
                        share_two_se=100 * e / target,
                        status="",
                    )
                )
    return output


def main() -> None:
    # @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("panel", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with args.panel.open(encoding="utf-8", newline="") as stream:
        output = evaluate(list(csv.DictReader(stream)))
    with args.output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(output[0]))
        writer.writeheader()
        writer.writerows(output)
    for r in output:
        if r["period"] == "endpoints":
            print(r["kind"], r["arm"], round(r["share"], 1), round(r["share_two_se"], 1))


if __name__ == "__main__":
    main()
