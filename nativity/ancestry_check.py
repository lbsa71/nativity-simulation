"""Paired comparison using the frozen 2012 protocol, with ancestry enabled."""

import csv
from concurrent.futures import ProcessPoolExecutor
from math import sqrt
from pathlib import Path
from statistics import mean, stdev

from .backtest import Row, source
from .history import TEST, rates, run


def family(seed: int) -> list[Row]:
    # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
    return run((seed, 0.78, "given", 12, rates(source())), ancestry=True)


def main() -> None:
    # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
    path = Path(__file__).resolve().parents[1]
    with (path / "docs/test50.csv").open(encoding="utf-8") as stream:
        old = {
            (int(r["seed"]), int(r["year"])): r
            for r in csv.DictReader(stream)
            if r["mode"] == "given"
        }
    with ProcessPoolExecutor(8) as pool:
        rows = [r for group in pool.map(family, TEST) for r in group]
    for r in rows:
        prior = old[r["seed"], r["year"]]
        for k in ("immigrants", "emigrants", "born", "deaths", "population", "first", "siblings"):
            r["delta_" + k] = r[k] - int(prior[k])
        if r["delta_immigrants"] or r["delta_emigrants"]:
            raise ValueError("gross controls changed")
    for start in (2012, 2016, 2020):
        group = [r for r in rows if start <= r["year"] < start + 4]
        changes = [mean(r["delta_born"] for r in group if r["seed"] == s) for s in TEST]
        print(
            start,
            mean(r["born"] for r in group),
            mean(changes),
            2 * stdev(changes) / sqrt(len(TEST)),
        )
    (path / "outputs").mkdir(exist_ok=True)
    with (path / "outputs/ancestry53.csv").open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
