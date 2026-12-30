"""Recursive stochastic extension of the Swedish lagged-rate benchmark."""

from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass

from .cohort_path import Frame, Vector, exposed, fertile
from .turning_data import Cells
from .turning_signals import clip

# @spec SPEC-071#REQ-001 @adr ADR-045#DEC-001
type Draw = Callable[[int, float], int]
type Pair = tuple[float, float]


@dataclass
class State:
    # @spec SPEC-071#REQ-001 @adr ADR-045#DEC-001
    before: Vector
    frame: Frame
    cells: Cells
    rates: Vector
    trend: float


def women(stock: Vector, age: int) -> float:
    # @spec SPEC-071#REQ-001 @adr ADR-045#DEC-001
    return (stock[2 * age - 1] + stock[2 * age + 1]) / 2


def step(
    state: State,
    migration: tuple[Vector, Vector],
    shifts: Cells,
    shock: Pair,
    draw: Draw,
    *,
    births: Cells | None = None,
) -> State:
    # @spec SPEC-071#REQ-001 @adr ADR-045#DEC-001
    old = state.frame
    v = old.residents
    cells: Cells = {}
    # @spec SPEC-072#REQ-004 @adr ADR-046#DEC-004
    if births is not None:
        if not births or any(x < 0 or int(x) != x for x in births.values()):
            raise ValueError("Invalid simulated births")
        cells.update(births)
    # @spec SPEC-071#REQ-001 @adr ADR-045#DEC-001
    for key, count in () if births is not None else state.cells.items():
        a = key[0]
        n = round(women(v, a))
        expected = count * women(v, a) / women(state.before, a)
        p = expected * (1 + shifts.get(key, 0)) * shock[0] / n
        if not 0 <= p <= 1:
            raise ValueError("Invalid birth probability")
        cells[key] = draw(n, p)
    total = int(sum(cells.values()))
    boys = draw(total, old.born[0] / sum(old.born))
    frame = Frame([], [boys, total - boys], [], *migration)
    # @spec SPEC-071#REQ-001 @adr ADR-045#DEC-001
    pool = exposed(v, frame.born, frame)
    rates = []
    for x, q in zip(pool, state.rates, strict=True):
        if not 0 <= q * shock[1] <= 1 or x <= 0 or int(x) != x:
            raise ValueError("Invalid death pool")
        d = draw(int(x), q * shock[1])
        frame.residents.append(x - d)
        frame.deaths.append(d)
        rates.append(d / x)
    if sum(frame.residents) != (
        sum(v) + total - sum(frame.deaths) + sum(frame.incoming) - sum(frame.outgoing)
    ):
        raise ValueError("Unbalanced simulation")
    trend = clip(0.5 * (total / fertile(v) / (sum(old.born) / fertile(state.before)) - 1))
    return State(v, frame, cells, rates, trend)


def training(rows: Iterable[Mapping[str, object]], rule: str) -> list[Pair]:
    # @spec SPEC-071#REQ-002 @adr ADR-045#DEC-002
    pairs: dict[tuple[int, str], float] = {}
    for row in rows:
        year, metric = int(str(row["year"])), str(row["metric"])
        if row["model"] == rule + "_one" and 1971 <= year <= 2015 and metric in ("born", "deaths"):
            key = year, metric
            if key in pairs:
                raise ValueError("Duplicate training observation")
            pairs[key] = float(str(row["actual"])) / float(str(row["prediction"]))
    if len(pairs) != 90 or min(pairs.values()) <= 0:
        raise ValueError("Incomplete training history")
    return [(pairs[y, "born"], pairs[y, "deaths"]) for y in range(1971, 2016)]


def blocks(pairs: list[Pair], pick: Callable[[int], int]) -> list[Pair]:
    # @spec SPEC-071#REQ-002 @adr ADR-045#DEC-002
    result = []
    for _ in range(3):
        start = pick(len(pairs) - 2)
        result.extend(pairs[start : start + 3])
    return result
