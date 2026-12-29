"""Build a local-only conditional sample of past delivery years from HFD Sweden."""

import argparse
import csv
from collections import defaultdict
from collections.abc import Iterable
from pathlib import Path
from random import Random
from zipfile import ZipFile

# @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
type Table = dict[tuple[int, int], list[int]]
type Rates = dict[tuple[int, int], list[float]]
type History = tuple[int, ...]
type Bank = dict[tuple[int, int], list[History]]
STARTS = (2012, 2020)
AGES = range(18, 50)


def register(lines: Iterable[str]) -> Table:
    # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
    counts: Table = {}
    totals = {}
    for row in csv.DictReader(lines):
        start = int(row["Year"]) + 1
        if start not in STARTS or not row["Age"].isdigit() or int(row["Age"]) not in AGES:
            continue
        if (row["PopName"], row["Day"], row["Month"]) != ("SWE", "31", "12"):
            raise ValueError("Expected Swedish December stock")
        key = (start, int(row["Age"]))
        n = int(row["Population"])
        if row["Parity"].isdigit():
            counts.setdefault(key, [0] * 5)[min(int(row["Parity"]), 4)] += n
        else:
            totals[key] = n
    if {k: sum(v) for k, v in counts.items()} != totals:
        raise ValueError("HFD register margins do not close")
    return counts


def rates(path: Path) -> Rates:
    # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
    with ZipFile(path) as z:

        def rows(name: str) -> Iterable[list[str]]:
            # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
            for line in z.read(name).decode("utf-8-sig").splitlines()[3:]:
                v = line.split()
                if (
                    v
                    and v[1].isdigit()
                    and 15 <= int(v[1]) <= 49
                    and 1970 <= int(v[0]) < max(STARTS)
                ):
                    if int(v[2]) != int(v[0]) - int(v[1]):
                        raise ValueError("Wrong cohort")
                    yield v

        stock = {(int(v[0]), int(v[1])): float(v[3]) for v in rows("SWEexposVV.txt")}
        table = {}
        for v in rows("SWEbirthsVVbo.txt"):
            key = (int(v[0]), int(v[1]))
            b = list(map(float, v[4:]))
            if len(b) != 5 or abs(sum(b) - float(v[3])) > 0.1:
                raise ValueError("Birth order mismatch")
            table[key] = [x / stock[key] for x in (*b[:3], sum(b[3:]))]
    return table


def quotas(stock: list[int], n: int, offset: float) -> list[int]:
    # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
    if not 0 <= offset < 1 or sum(stock) <= 0 or min(stock) < 0:
        raise ValueError("Bad systematic sample")
    cumulative = 0
    sample: list[int] = []
    for k, count in enumerate(stock):
        cumulative += count
        while (len(sample) + offset) * sum(stock) < n * cumulative:
            sample.append(k)
    return sample


def generate(
    start: int, age: int, table: Rates, weighted: bool, n: int = 4000
) -> tuple[list[History], int]:
    # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
    cohort = start - 1 - age
    rng = Random(f"hfd/{cohort}")
    histories: list[History] = [()] * n
    missed = 0
    for y in range(cohort + 15, start):
        pools: list[list[tuple[float, int]]] = [[], [], [], []]
        for i, h in enumerate(histories):
            k = min(3, len(h))
            if h and y - h[-1] < 2:
                continue
            preferred = bool(h) and y - h[-1] in (range(2, 5) if k == 1 else range(3, 7))
            weight = 3 if weighted and preferred else 1
            pools[k].append((rng.random() ** (1 / weight), i))
        for pool, rate in zip(pools, table[y, y - cohort], strict=True):
            count = round(rate * n)
            missed += max(0, count - len(pool))
            if count:
                for _, i in sorted(pool, reverse=True)[:count]:
                    histories[i] = (*histories[i], y)
    return histories, missed


def main() -> None:
    # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("parity", type=Path)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=True)
    with args.parity.open(encoding="utf-8-sig") as src:
        if args.parity.name == "margins.csv":
            stock = {(int(y) + 1, int(a)): list(map(int, p)) for y, a, *p in csv.reader(src)}
        else:
            stock = register(src)
    if set(stock) != {(s, a) for s in STARTS for a in AGES}:
        raise ValueError("Incomplete Swedish margins")
    table = rates(args.archive)
    with (args.folder / "stock.csv").open("x", newline="") as out:
        csv.writer(out).writerows((s, a, *counts) for (s, a), counts in sorted(stock.items()))
    for s, weighted in ((2012, True), (2012, False), (2020, True)):
        missed = 0
        with (args.folder / f"bank-{s}-{int(weighted)}.csv").open("x", newline="") as f:
            writer = csv.writer(f)
            for age in AGES:
                histories, residual = generate(s, age, table, weighted)
                missed += residual
                writer.writerows((age, *h) for h in histories if h)
        print(s, weighted, missed, "undeliverable events", flush=True)


def load(folder: Path, start: int, weighted: bool) -> tuple[dict[int, list[int]], Bank]:
    # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
    with (folder / "stock.csv").open() as f:
        stock = {int(r[1]): list(map(int, r[2:])) for r in csv.reader(f) if int(r[0]) == start}
    bank: Bank = defaultdict(list)
    with (folder / f"bank-{start}-{int(weighted)}.csv").open() as f:
        for r in csv.reader(f):
            history = tuple(map(int, r[1:]))
            if max(history) >= start:
                raise ValueError("Post-opening births in history")
            bank[int(r[0]), min(4, len(history))].append(history)
    return stock, bank


if __name__ == "__main__":
    main()
