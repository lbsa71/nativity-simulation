"""HFD birth order changes, without using current exposures in forecasts."""

from collections import defaultdict
from itertools import product
from math import isclose
from pathlib import Path
from zipfile import ZipFile

from .backtest import Row, Series

# @spec SPEC-070#REQ-001 @adr ADR-044#DEC-001
type Cells = dict[tuple[int, int], float]
type Grid = dict[int, Cells]
WINDOWS = ((1974, 1976), (1985, 1990), (1990, 1997), (2020, 2021), (2021, 2023), (2023, 2024))


def split(e0: float, b0: float, e1: float, b1: float) -> tuple[float, float]:
    # @spec SPEC-070#REQ-001 @adr ADR-044#DEC-001
    if min(e0, e1) <= 0:
        raise ValueError("No exposure")
    r0, r1 = b0 / e0, b1 / e1
    return (e1 - e0) * (r0 + r1) / 2, (r1 - r0) * (e0 + e1) / 2


def load(path: Path) -> tuple[Grid, Grid]:
    # @spec SPEC-070#REQ-001 @adr ADR-044#DEC-001
    births: Grid = {}
    exposure: Grid = {}
    with ZipFile(path) as z:
        for name, grid in (("SWEbirthsRRbo.txt", births), ("SWEexposRRpa.txt", exposure)):
            for line in z.read(name).decode("utf-8-sig").splitlines()[3:]:
                v = line.split()
                if not v:
                    continue
                y, a = int(v[0]), int(v[1].strip("+-"))
                if grid is exposure and not 15 <= a <= 44:
                    continue
                counts = list(map(float, v[-5:]))
                if len(counts) != 5 or min(counts) < 0:
                    raise ValueError("Bad HFD counts")
                if grid is births and not isclose(float(v[2]), sum(counts), abs_tol=0.1):
                    raise ValueError("Order mismatch")
                cells = grid.setdefault(y, {})
                for k, x in enumerate([*counts[:3], sum(counts[3:])], 1):
                    if (a, k) in cells:
                        raise ValueError("Duplicate HFD cell")
                    cells[a, k] = x
    for g, ages in ((births, range(12, 56)), (exposure, range(15, 45))):
        if set(g) != set(range(1970, 2025)) or any(
            set(c) != set(product(ages, range(1, 5))) for c in g.values()
        ):
            raise ValueError("Incomplete Swedish history")
    return births, exposure


def changes(births: Grid, exposure: Grid, data: Series) -> list[Row]:
    # @spec SPEC-070#REQ-001 @adr ADR-044#DEC-001
    def grouped(cells: Cells) -> Cells:
        # @spec SPEC-070#REQ-001 @adr ADR-044#DEC-001
        result: Cells = defaultdict(float)
        for (a, k), count in cells.items():
            label = 0 if a < 15 else min(a // 5 * 5, 45)
            result[label, k] += count
        return result

    result: list[Row] = []
    for start, end in WINDOWS:
        old, new = grouped(births[start]), grouped(births[end])
        a, b = grouped(exposure[start]), grouped(exposure[end])
        for age, k in sorted(old):
            key = age, k
            count = new[key] - old[key]
            if key in a:
                people, rates = split(a[key], old[key], b[key], new[key])
            else:
                people, rates = 0.0, 0.0
            result.append(
                dict(
                    start=start,
                    end=end,
                    age=age,
                    order=k,
                    change=count,
                    exposure=people,
                    rate=rates,
                    unassigned=count if key not in a else 0,
                )
            )
        gap = data[end][1] - data[start][1] - (sum(new.values()) - sum(old.values()))
        result.append(
            dict(
                start=start,
                end=end,
                age="SCB-HFD",
                order=0,
                change=gap,
                exposure=0,
                rate=0,
                unassigned=gap,
            )
        )
        if not isclose(
            sum(r["exposure"] + r["rate"] + r["unassigned"] for r in result if r["start"] == start),
            data[end][1] - data[start][1],
            abs_tol=1e-6,
        ):
            raise ValueError("Change not reconciled")
    return result
