"""Locate discrepancies in the frozen Swedish PEHD paths."""

from collections import defaultdict
from math import isclose, isfinite
from pathlib import Path
from zipfile import ZipFile

from .backtest import Row
from .chance_score import YEARS
from .cohort_path import Frame, Vector, exposed, frames
from .controls_panel import trial
from .entry_panel import prepare
from .historical_bridge import DOCS, load
from .sibling_risk import AGES, Families
from .turning_data import Cells, Grid

# @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
RUNS = range(200, 1200)
type Cube = dict[tuple[int, int, int], float]


def opening_counts(end: Vector, births: Vector) -> Vector:
    # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
    # A fifth or higher birth leaves the mother in 4+.
    if len(end) != 5 or len(births) != 5:
        raise ValueError("Five parity groups required")
    start = [x + n - m for x, n, m in zip(end, [*births[:4], 0.0], [0.0, *births[:4]], strict=True)]
    if any(not 0 <= b <= s for s, b in zip(start, births, strict=True)):
        raise ValueError("Impossible opening counts")
    return start


def split(
    pool: float, reference: float, count: float, actual: float
) -> tuple[float | None, float | None]:
    # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
    if not all(isfinite(x) and x >= 0 for x in (pool, reference, count, actual)):
        raise ValueError("Invalid comparison")
    if not reference:
        return None, None
    mix = (pool - reference) * actual / reference
    return mix, count - actual - mix


def reference_tables(path: Path) -> tuple[Grid, Grid]:
    # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
    counts: Grid = defaultdict(dict)
    shares: Grid = defaultdict(dict)
    with ZipFile(path) as archive:
        for name, grid in (("SWEbirthsVVbo.txt", counts), ("SWEexposRRpac.txt", shares)):
            for line in archive.read(name).decode("utf-8-sig").splitlines()[3:]:
                v = line.split()
                if not v or not 2015 <= int(v[0]) <= 2024:
                    continue
                y, a = int(v[0]), int(v[1].strip("+-"))
                if grid is counts and int(v[2].strip("+-")) != y - a:
                    raise ValueError("Wrong birth cohort")
                values = list(map(float, v[-5:]))
                total = sum(values) if grid is shares else 1.0
                for k, x in enumerate(values):
                    if (a, k) in grid[y] or a not in AGES or not isfinite(x) or x < 0 or total <= 0:
                        raise ValueError("Invalid reference")
                    grid[y][a, k] = x / total
            if any(len(grid[y]) != len(AGES) * 5 for y in range(2015, 2025)):
                raise ValueError("Incomplete reference")
    return counts, shares


def births_by_age(
    pools: Cube, counts: Cube, data: dict[int, Frame], actual: Grid, shares: Grid
) -> list[Row]:
    # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
    rows = []
    for y in YEARS:
        for lower, upper in [(12, 19), *((a, a + 4) for a in range(20, 45, 5)), (45, 55)]:
            for k in range(5):
                ages = range(lower, upper + 1)
                n = sum(counts[y, a, k] for a in ages) / len(RUNS)
                obs = sum(actual[y][a, k] for a in ages)
                row: Row = dict(
                    year=y,
                    age=f"{lower}-{upper}",
                    order=k + 1,
                    predicted=n,
                    observed=obs,
                    error=n - obs,
                )
                # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
                for label, offset in (("prior", -1), ("current", 0)):
                    terms = []
                    if 20 <= lower < 45:
                        for a in ages:
                            pool = pools[y, a, k] / len(RUNS)
                            proxy = (
                                data[y - 1].residents[2 * a - 1] * shares[y + offset][a + offset, k]
                            )
                            mix, rate = split(
                                pool, proxy, counts[y, a, k] / len(RUNS), actual[y][a, k]
                            )
                            if mix is not None and rate is not None:
                                terms.append((pool, proxy, mix, rate))
                    valid = len(terms) == len(ages)
                    for i, key in enumerate(
                        ("pool", "reference", "pool_effect", "frequency_effect")
                    ):
                        row[f"{label}_{key}"] = sum(t[i] for t in terms) if valid else None
                rows.append(row)
    return rows


def localize(path: Path, bands: list[Row]) -> tuple[list[Row], list[Row]]:
    # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
    data = frames(load(DOCS / "swedish69.csv"))
    inputs, _ = prepare(("PEHD", path))
    pools: Cube = defaultdict(float)
    counts: Cube = defaultdict(float)
    sums: dict[tuple[int, str, int], float] = defaultdict(float)

    def families(y: int, b: Cells, end: Families) -> None:
        # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
        for a in AGES:
            born = [b[a, i + 1] for i in range(5)]
            opening = opening_counts([sum(g) for g in end[a]], born)
            for k, x in enumerate(opening):
                pools[y, a, k] += x
                counts[y, a, k] += born[k]

    def record(y: int, f: Frame) -> None:
        # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
        if f.incoming != data[y].incoming or f.outgoing != data[y].outgoing:
            raise ValueError("Migration changed")
        for code, values in (("population", f.residents), ("deaths", f.deaths), ("born", f.born)):
            for i, x in enumerate(values):
                sums[y, code, i] += x

    for index in RUNS:
        trial(inputs, index, families, record)
    births = births_by_age(pools, counts, data, *reference_tables(path))
    population = []
    # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
    expected = {
        (int(r["year"]), r["metric"]): r
        for r in bands
        if r["model"] == "PEHD" and r["year"] != "all"
    }
    for y in YEARS:

        def verify(key: str, model: float, obs: float, y: int = y) -> None:
            # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
            ref = expected[y, key]
            if not isclose(model, float(ref["mean"]), abs_tol=1e-6) or not isclose(
                obs, float(ref["observed"]), abs_tol=0.1
            ):
                raise ValueError(f"{y} {key} does not match SPEC-073")

        for k, key in enumerate(("first", "second", "third", "later"), 1):
            values = [r for r in births if r["year"] == y and min(4, r["order"]) == k]
            verify(key, sum(r["predicted"] for r in values), sum(r["observed"] for r in values))
        obs_pool = exposed(data[y - 1].residents, data[y].born[:2], data[y])
        for key, actual in (
            ("population", data[y].residents),
            ("deaths", data[y].deaths),
            ("born", data[y].born[:2]),
        ):
            modeled = [sums[y, key, i] / len(RUNS) for i in range(len(actual))]
            verify(key, sum(modeled), sum(actual))
            for i, (m, o) in enumerate(zip(modeled, actual, strict=True)):
                # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
                age = i // 2
                pool = ref_pool = mix = rate = None
                if key == "deaths":
                    pool = m + sums[y, "population", i] / len(RUNS)
                    ref_pool = obs_pool[i]
                    mix, rate = split(pool, ref_pool, m, o)
                population.append(
                    dict(
                        year=y,
                        metric=key,
                        sex=i % 2 + 1,
                        age=age if age < 95 else "95+",
                        predicted=m,
                        observed=o,
                        error=m - o,
                        pool=pool,
                        reference=ref_pool,
                        pool_effect=mix,
                        frequency_effect=rate,
                    )
                )
    return births, population
