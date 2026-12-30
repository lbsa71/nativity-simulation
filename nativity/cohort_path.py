"""Expected residents by single attained age and sex under given gross migration."""

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from math import isclose

from .backtest import Row
from .dated_changes import pulse
from .historical_bridge import stock
from .historical_replay import AgeTable

# @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
type Vector = list[float]
type Model = dict[int, tuple[Vector, Vector]]
UPDATES = (1971, 1985, 2000, 2015)


@dataclass
class Frame:
    # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
    residents: Vector
    born: Vector
    deaths: Vector
    incoming: Vector
    outgoing: Vector


def frames(tables: dict[int, AgeTable]) -> dict[int, Frame]:
    # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
    result = {}
    for y, table in tables.items():
        fields = [[0.0] * 192 for _ in range(4)]
        for (sex, age), cell in table.cells.items():
            if cell.flows:
                for v, n in zip(fields, cell.flows, strict=True):
                    v[2 * min(age, 95) + int(sex) - 1] += n
        result[y] = Frame(list(map(float, stock(table))), *fields)
    return result


def advance(v: Vector) -> Vector:
    # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
    result = [0.0, 0.0, *v[:-2]]
    result[-2] += v[-2]
    result[-1] += v[-1]
    return result


def fertile(v: Vector) -> float:
    # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
    return sum(v[31:90:2])


def exposed(v: Vector, births: Vector, current: Frame) -> Vector:
    # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
    result = advance(v)
    result[:2] = births
    for i, (a, b) in enumerate(zip(current.incoming, current.outgoing, strict=True)):
        result[i] += a - b
    if min(result) < 0:
        raise ValueError("Insufficient stock")
    return result


def learn(data: dict[int, Frame], first: int, window: int = 5) -> tuple[Vector, Vector]:
    # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
    # @spec SPEC-069#REQ-006 @adr ADR-043#DEC-006
    years = range(first - window, first)
    women = sum(fertile(data[y - 1].residents) for y in years)
    births = [sum(data[y].born[k] for y in years) / women for k in (0, 1)]
    pools = [exposed(data[y - 1].residents, data[y].born[:2], data[y]) for y in years]
    rates = [sum(data[y].deaths[k] for y in years) / sum(v[k] for v in pools) for k in range(192)]
    if not 0 <= min(rates) <= max(rates) <= 1:
        raise ValueError("Invalid death fraction")
    return births, rates


def vintage(mode: str, year: int) -> tuple[int, int]:
    # @spec SPEC-069#REQ-004 @adr ADR-043#DEC-004
    # @spec SPEC-069#REQ-006 @adr ADR-043#DEC-006
    if mode in ("annual", "short", "short_one"):
        return year, year
    recent = max(y for y in UPDATES if y <= year)
    both = mode in ("sparse", "crisis")
    return (
        recent if both or mode == "births" else 1971,
        recent if both or mode == "mortality" else 1971,
    )


def distance(a: Sequence[float], b: Sequence[float]) -> float:
    # @spec SPEC-069#REQ-003 @adr ADR-043#DEC-003
    sa, sb = sum(a), sum(b)
    return 50 * sum(abs(x / sa - y / sb) for x, y in zip(a, b, strict=True))


def path(
    data: dict[int, Frame],
    models: Model,
    start: int,
    last: int,
    mode: str,
    *,
    predict: Callable[[int, Vector], Vector] | None = None,
) -> list[Row]:
    # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
    result = []
    v = data[start - 1].residents
    for y in range(start, last + 1):
        # @spec SPEC-069#REQ-004 @adr ADR-043#DEC-004
        b, d = (start, start) if mode in ("one", "five") else vintage(mode, y)
        # @spec SPEC-070#REQ-003 @adr ADR-044#DEC-003
        births = predict(y, v) if predict else [x * fertile(v) for x in models[b][0]]
        opening = sum(v)
        current = data[y]
        pool = exposed(v, births, current)
        # @spec SPEC-069#REQ-005 @adr ADR-043#DEC-005
        shock = pulse(y) if mode == "crisis" else 1.0
        deaths = [x * r * shock for x, r in zip(pool, models[d][1], strict=True)]
        v = [x - death for x, death in zip(pool, deaths, strict=True)]
        # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
        closing = (
            opening + sum(births) - sum(deaths) + sum(current.incoming) - sum(current.outgoing)
        )
        if min(v) < 0 or not isclose(closing, sum(v), abs_tol=1e-6, rel_tol=0):
            raise ValueError("Age path imbalance")
        result.append(
            dict(
                model=mode,
                start=start,
                year=y,
                birth_vintage=b,
                death_vintage=d,
                shock=shock,
                opening=opening,
                population=sum(v),
                born=sum(births),
                deaths=sum(deaths),
                immigrants=sum(current.incoming),
                emigrants=sum(current.outgoing),
                tv=distance(v, current.residents),
                under15=sum(v[:30]),
                working=sum(v[30:130]),
                senior=sum(v[130:]),
                actual_under15=sum(current.residents[:30]),
                actual_working=sum(current.residents[30:130]),
                actual_senior=sum(current.residents[130:]),
            )
        )
    return result


def trajectories(data: dict[int, Frame]) -> tuple[list[Row], list[Row]]:
    # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
    models = {y: learn(data, y) for y in range(1971, 2025)}
    rows = []
    for mode in ("fixed", "births", "mortality", "sparse", "annual", "crisis"):
        rows.extend(path(data, models, 1971, 2024, mode))
    for step, mode in ((1, "one"), (5, "five")):
        for first in range(1971, 2026 - step):
            rows.append(path(data, models, first, first + step - 1, mode)[-1])
    # @spec SPEC-069#REQ-004 @adr ADR-043#DEC-004
    params = [
        dict(
            first=y,
            age=i // 2,
            sex=i % 2 + 1,
            birth_per_woman=b[i] if i < 2 else None,
            death_fraction=r,
        )
        for y, (b, rates) in models.items()
        if y in UPDATES
        for i, r in enumerate(rates)
    ]
    # @spec SPEC-069#REQ-006 @adr ADR-043#DEC-006
    latest = {y: learn(data, y, 1) for y in range(1971, 2025)}
    rows.extend(path(data, latest, 1971, 2024, "short"))
    for y in range(1971, 2025):
        rows.extend(path(data, latest, y, y, "short_one"))
    return rows, params
