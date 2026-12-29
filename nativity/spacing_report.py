"""Reconcile spacing runs with frozen controls and score Swedish holdouts."""

import argparse
import csv
from pathlib import Path
from statistics import mean

from .age_panel import ROOT, SEEDS, SIZE, Row
from .age_report import interval
from .migration import OPENINGS
from .parity import ORDERS
from .parity_inputs import SOURCE
from .parity_report import ledger, read
from .spacing_panel import ARMS

# @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
type Panel = dict[tuple[str, int, int], Row]


def apart(n: int, reached: int, twins: int) -> float:
    """Remove zero-month spells from both numerator and denominator."""
    # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
    if not 0 <= twins <= reached <= n or twins == n:
        raise ValueError("Invalid nonzero-gap denominator")
    return 100 * (reached - twins) / (n - twins)


def panel(rows: list[Row]) -> Panel:
    # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
    data = {(r["arm"], int(r["seed"]), int(r["year"])): r for r in rows}
    keys = {
        (arm, s, y)
        for arm, (start, _, _) in ARMS.items()
        for s in SEEDS
        for y in range(start, 2025)
    }
    if set(data) != keys or len(data) != len(rows):
        raise ValueError("Missing or repeated annual observations")
    for r in rows:
        ledger(r)
    for name, arm in [("restarts61", "reference"), ("panel61", "fit_reference")]:
        ref = [
            r
            for r in read(ROOT / f"docs/{name}.csv")
            if r["case"] == "DPB" and r["start"] == "2012" and r["variant"] in ("original", "fit")
        ]
        if len(ref) != 13 * len(SEEDS):
            raise ValueError("Incomplete frozen control")
        for r in ref:
            current = data[arm, int(r["seed"]), int(r["year"])]
            if any(current[k] != v for k, v in r.items() if k != "variant"):
                raise ValueError("Neutral setting changed the simulation")
    for r in read(ROOT / "docs/restarts61.csv"):
        if r["start"] == "2020" and r["variant"] == "original":
            data["restart_reference", int(r["seed"]), int(r["year"])] = r
    return data


def progression(rows: list[Row], data: Panel) -> list[Row]:
    # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
    groups = {(r["arm"], int(r["seed"]), int(r["prior"])): r for r in rows}
    keys = {
        (arm, s, i)
        for arm, (start, _, _) in ARMS.items()
        if start == 2012
        for s in SEEDS
        for i in range(1, 4)
    }
    if set(groups) != keys or len(groups) != len(rows):
        raise ValueError("Missing or repeated follow-up")
    output = []
    for arm, i in sorted({(arm, i) for arm, _, i in keys}):
        group = [groups[arm, s, i] for s in SEEDS]
        for s, r in zip(SEEDS, group, strict=True):
            orders = [("b1",), ("b2",), ("b3", "b4plus")][i - 1]
            n = sum(int(data[arm, s, y][k]) for y in range(2012, 2017) for k in orders)
            counts = [int(r[k]) for k in ("m0", "m24", "m36", "m48", "m60", "m72", "m96", "n")]
            if counts != sorted(counts) or n != int(r["n"]):
                raise ValueError("Inconsistent birth cohort")
        summary: Row = dict(arm=arm, prior=i, n=sum(int(r["n"]) for r in group))
        for k in (
            "m0",
            "m24",
            "m36",
            "m48",
            "m60",
            "m72",
            "m96",
            "try12",
            "try24",
            "try36",
            "early_next",
            "apart36",
        ):
            if k == "apart36":
                rates = [apart(int(r["n"]), int(r["m36"]), int(r["m0"])) for r in group]
            else:
                denominator = "early_n" if k == "early_next" else "n"
                rates = [100 * int(r[k]) / int(r[denominator]) for r in group]
            summary[k], summary[k + "_two_se"] = interval(rates)
        for k in ("q25", "q50"):
            values = sorted(int(r[k]) for r in group if r[k] != "")
            summary[k + "_reached"] = len(values)
            rank = len(SEEDS) // 2
            summary[k] = values[rank - 1] if len(values) >= rank else None
        output.append(summary)
    return output


def outcomes(data: Panel) -> list[Row]:
    # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
    actual = {int(r["year"]): r for r in read(SOURCE) if r["age"] == "TOTAL"}
    for r in actual.values():
        r["siblings"] = sum(int(r[k]) for k in ORDERS[1:])
        r["born"] = r["total"]
    output = []
    for arm in [*ARMS, "restart_reference"]:
        start = int(data[arm, 701, 2024]["start"])
        scale = OPENINGS[start] / SIZE
        left = 2016 if start == 2012 else 2021
        ref = (
            "restart_reference"
            if start == 2020
            else ("fit_reference" if arm.startswith("fit") else "reference")
        )
        for k in (*ORDERS, "siblings", "born"):
            change = []
            paired = []
            for s in SEEDS:
                delta = scale * (int(data[arm, s, 2024][k]) - int(data[arm, s, left][k]))
                change.append(delta)
                paired.append(
                    delta - scale * (int(data[ref, s, 2024][k]) - int(data[ref, s, left][k]))
                )
            avg, se = interval(change)
            effect, spread = interval(paired)
            estimates = {
                y: scale * mean(int(data[arm, s, y][k]) for s in SEEDS) for y in range(2020, 2025)
            }
            mae = mean(abs(estimates[y] - int(actual[y][k])) for y in estimates)
            output.append(
                dict(
                    arm=arm,
                    metric=k,
                    from_year=left,
                    change=avg,
                    two_se=se,
                    actual_change=int(actual[2024][k]) - int(actual[left][k]),
                    paired_change=effect,
                    paired_two_se=spread,
                    mae=mae,
                    level2024=estimates[2024],
                )
            )
    return output


def main() -> None:
    # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    folder = parser.parse_args().folder
    data = panel(read(folder / "spacing62.csv"))
    for name, rows in [
        ("intervals62", progression(read(folder / "gaps62.csv"), data)),
        ("changes62", outcomes(data)),
    ]:
        with (folder / (name + ".csv")).open("x", newline="", encoding="utf-8") as stream:
            out = csv.DictWriter(stream, fieldnames=list(rows[0]))
            out.writeheader()
            out.writerows(rows)


if __name__ == "__main__":
    main()
