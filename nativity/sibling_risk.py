"""Attained-age cohorts with previous children and calendar time at risk."""

from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from zipfile import ZipFile

from .chance_path import Draw
from .cohort_path import Frame, Vector
from .turning_data import Cells, Grid

# @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
type Pools = list[Vector]
type Families = dict[int, Pools]
AGES = range(12, 56)


@dataclass
class Schedule:
    # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
    families: Families
    rates: Cells
    missed: float
    rule: str
    # @spec SPEC-076#REQ-001 @adr ADR-050#DEC-001
    spacing: dict[tuple[int, int], Vector] | None = None


def history(path: Path) -> tuple[Grid, Grid]:
    # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
    births: Grid = {}
    exposure: Grid = {}
    with ZipFile(path) as z:
        for name, grid in (("SWEbirthsVVbo.txt", births), ("SWEexposRRpac.txt", exposure)):
            for line in z.read(name).decode("utf-8-sig").splitlines()[3:]:
                v = line.split()
                if not v or not 2004 <= int(v[0]) <= 2015:
                    continue
                y, a = int(v[0]), int(v[1].strip("+-"))
                if grid is births and int(v[2].strip("+-")) != y - a:
                    raise ValueError("Wrong cohort")
                cells = grid.setdefault(y, {})
                for k, x in enumerate(v[-5:]):
                    if (a, k) in cells or float(x) < 0:
                        raise ValueError("Bad history")
                    cells[a, k] = float(x)
            if any(len(grid[y]) != 220 for y in range(2004, 2016)):
                raise ValueError("Incomplete history")
    return births, exposure


def weights(parity: int, timed: bool) -> Vector:
    # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
    if parity == 0:
        return [1.0]
    preferred = range(2, 5) if parity == 1 else range(3, 7)
    return [3.0 if timed and d in preferred else 1.0 for d in range(1, 8)]


def allocation(group: Vector, w: Vector, target: float) -> Vector:
    # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
    if target >= sum(group):
        return group.copy()
    result = [0.0] * len(group)
    active = {i for i, x in enumerate(group) if x}
    while active:
        rate = target / sum(group[i] * w[i] for i in active)
        full = {i for i in active if rate * w[i] >= 1}
        if not full:
            for i in active:
                result[i] = group[i] * rate * w[i]
            break
        for i in full:
            result[i] = group[i]
            target -= group[i]
        active -= full
    return result


def progress(pools: Pools, used: Pools) -> Pools:
    # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
    if any(
        n < 0 or n > x for g, u in zip(pools, used, strict=True) for x, n in zip(g, u, strict=True)
    ):
        raise ValueError("Impossible transition")
    new = [[pools[0][0] - used[0][0]]]
    for k in range(1, 5):
        rest = [x - n for x, n in zip(pools[k], used[k], strict=True)]
        new.append([sum(used[k - 1]), *rest[:5], rest[5] + rest[6]])
    new[4][0] += sum(used[4])
    return new


def resize(pools: Pools, total: int) -> Pools:
    # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
    old = sum(map(sum, pools))
    scale = total / old
    real = [x * scale for g in pools for x in g]
    whole: Vector = [int(x) for x in real]
    for i in sorted(range(len(real)), key=lambda i: whole[i] - real[i])[: total - int(sum(whole))]:
        whole[i] += 1
    if sum(whole) != total:
        raise ValueError("Unbalanced family cohorts")
    return [[whole[0]], *(whole[i : i + 7] for i in range(1, 29, 7))]


def opening(age: int, total: float, exposure: Cells, prior: Pools | None) -> Pools:
    # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
    shares = [exposure[age, k] for k in range(5)] if age >= 12 else [1.0, 0.0, 0.0, 0.0, 0.0]
    factor = total / sum(shares)
    result = [[shares[0] * factor]]
    for k in range(1, 5):
        group = prior[k] if prior and sum(prior[k]) else [0.0] * 6 + [1.0]
        scale = factor * shares[k] / sum(group)
        result.append([x * scale for x in group])
    return result


def calibrate(data: dict[int, Frame], births: Grid, exposure: Grid, rule: str) -> Schedule:
    # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
    if rule not in ("age", "parity", "spacing", "conditional"):
        raise ValueError(rule)
    timed = rule in ("spacing", "conditional")
    numerator: Cells = defaultdict(float)
    denominator: Cells = defaultdict(float)
    past: Families = {}
    missed = 0.0
    for y in range(2005, 2016):
        end: Families = {}
        for a in AGES:
            total = data[y - 1].residents[2 * a - 1]
            pools = opening(a - 1, total, exposure[y - 1], past.get(a - 1))
            used = []
            for k, g in enumerate(pools):
                w = weights(k, timed)
                count = births[y][a, k]
                draws = allocation(g, w, count)
                used.append(draws)
                missed += max(0.0, count - sum(g))
                if y >= 2011:
                    key = min(45, max(19, a)), k
                    numerator[key] += count
                    conditional = rule != "age" and (k > 0 or rule == "conditional")
                    denominator[key] += (
                        sum(x * r for x, r in zip(g, w, strict=True)) if conditional else total
                    )
            end[a] = progress(pools, used)
        past = end
    families = {
        a: opening(a, data[2015].residents[2 * a + 1], exposure[2015], past.get(a))
        for a in range(11, 55)
    }
    # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
    for a, groups in families.items():
        total = int(data[2015].residents[2 * a + 1])
        families[a] = resize(groups, total)
    rates = {key: n / denominator[key] if n else 0.0 for key, n in numerator.items()}
    return Schedule(families, rates, missed, rule)


def integer_counts(values: Vector, total: int) -> list[int]:
    # @spec SPEC-072#REQ-005 @adr ADR-046#DEC-005
    if min(values) < 0 or not sum(values) or total < 0:
        raise ValueError("Impossible allocation")
    factor = total / sum(values)
    exact = [x * factor for x in values]
    result = [int(x) for x in exact]
    for i in sorted(range(len(values)), key=lambda i: result[i] - exact[i])[: total - sum(result)]:
        result[i] += 1
    return result


# @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
type Third = Callable[[int, int, int, int, float, Draw], int]


def family_year(
    schedule: Schedule,
    previous: Families,
    stock: Vector,
    first: Draw,
    sibling: Draw,
    shock: float,
    fixed: list[int] | None = None,
    *,
    entry: dict[int, float] | None = None,
    # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
    third: tuple[int, Third] | None = None,
) -> tuple[Cells, Families]:
    # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
    rule = schedule.rule
    timed = rule in ("spacing", "conditional")
    factors = [weights(k, timed) for k in range(5)]
    cells: Cells = {}
    end: Families = {11: [[stock[23]]] + [[0.0] * 7 for _ in range(4)]}
    for a in AGES:
        n = int(stock[2 * a - 1])
        pools = resize(previous[a - 1], n) if rule != "age" else []
        used: Pools = []
        for k in range(5):
            prob = schedule.rates[min(45, max(19, a)), k] * shock
            # @spec SPEC-073#REQ-002 @adr ADR-047#DEC-002
            if entry is not None and k == 0:
                if rule != "conditional" or fixed is not None:
                    raise ValueError("First births require a free childless risk set")
                prob = entry[a] * shock
            # @spec SPEC-076#REQ-001 @adr ADR-050#DEC-001
            wts = schedule.spacing.get((a, k), factors[k]) if schedule.spacing else factors[k]
            if prob < 0 or prob * max(wts) > 1 or min(wts) < 0:
                raise ValueError("Invalid fertility rate")
            # @spec SPEC-072#REQ-005 @adr ADR-046#DEC-005
            if fixed is not None and k == 0:
                drawn: Vector = [fixed[a - 12]]
            # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
            elif rule == "age" or (k == 0 and rule != "conditional"):
                count = (first if not k else sibling)(n, prob)
                if k == 0 and pools:
                    count = min(count, int(pools[0][0]))
                drawn = [count]
            # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
            elif k == 2 and third is not None:
                year, transition = third
                drawn = [
                    transition(year, a, d, int(x), prob * w, sibling)
                    for d, (x, w) in enumerate(zip(pools[k], wts, strict=True), 1)
                ]
            else:
                draw = first if not k else sibling
                drawn = [
                    draw(int(x), prob * w) if x else 0 for x, w in zip(pools[k], wts, strict=True)
                ]
            cells[a, k + 1] = sum(drawn)
            used.append(drawn)
        if pools:
            end[a] = progress(pools, used)
    return cells, end
