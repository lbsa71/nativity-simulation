"""First-birth probabilities estimated without evaluation-period births."""

from math import floor
from pathlib import Path
from zipfile import ZipFile

from .backtest import Row
from .cohort_path import Frame
from .entry_context import Context, Levels, lagged
from .entry_effects import CHANNELS, EXTRA, factorial
from .entry_finance import FINANCE
from .sibling_risk import AGES, opening
from .turning_data import Cells, Grid


def group(age: int) -> int:
    # @spec SPEC-073#REQ-004 @adr ADR-047#DEC-004
    return min(45, max(15, 5 * ((age - 1) // 5)))


def speed(path: Path) -> float:
    # @spec SPEC-073#REQ-002 @adr ADR-047#DEC-002
    with ZipFile(path) as z:
        lines = z.read("SWEmabRRbo.txt").decode("utf-8-sig").splitlines()[3:]
    ages = {
        int(v[0]): float(v[2]) for line in lines if (v := line.split()) and v[0] in ("2005", "2015")
    }
    return (ages[2015] - ages[2005]) / 10


def trends(data: dict[int, Frame], births: Grid, exposure: Grid) -> dict[int, float]:
    # @spec SPEC-073#REQ-003 @adr ADR-047#DEC-003
    def period(start: int) -> dict[int, float]:
        # @spec SPEC-073#REQ-003 @adr ADR-047#DEC-003
        counts: dict[int, float] = {}
        eligible: dict[int, float] = {}
        for y in range(start, start + 5):
            for a in AGES:
                band = group(a)
                stock = data[y - 1].residents[2 * a - 1]
                n = opening(a - 1, stock, exposure[y - 1], None)[0][0]
                eligible[band] = eligible.get(band, 0) + n
                counts[band] = counts.get(band, 0) + births[y][a, 0]
        return {k: x / eligible[k] for k, x in counts.items()}

    early, late = period(2006), period(2011)
    return {k: late[k] / early[k] for k in early}


def delayed(q: Cells, age: int, year: int, v: float, slow: bool = True) -> float:
    # @spec SPEC-073#REQ-002 @adr ADR-047#DEC-002
    if not 0 <= v < 1:
        raise ValueError("Invalid delay speed")
    a = min(45, max(19, age - v * (year - 2013)))
    lower = floor(a)
    mix = a - lower
    rate = (1 - mix) * q[lower, 0] + mix * q[min(lower + 1, 45), 0]
    return rate * (1 - v if slow else 1.0)


def risk(
    model: str, q: Cells, age: int, year: int, context: Levels, v: float, growth: float
) -> float:
    # @spec SPEC-073#REQ-002 @adr ADR-047#DEC-002
    p, e, h, all_pairs = context
    # @spec SPEC-073#REQ-006 @adr ADR-047#DEC-006
    channels = CHANNELS if model in (*EXTRA, *FINANCE) and model != "trend" else model
    partner = (all_pairs if model == "overall" else p) if "P" in channels else 1.0
    work = e if "E" in channels else 1.0
    housing = (h if model == "housing" else h**0.5) if "H" in channels else 1.0
    velocity = v * (2 if model == "faster" else 1) if "D" in channels else 0.0
    level = delayed(q, age, year, velocity, model != "translate")
    # @spec SPEC-073#REQ-003 @adr ADR-047#DEC-003
    factor = partner + work + housing - 2 if model == "additive" else partner * work * housing
    if model == "trend":
        factor = growth ** ((year - 2013) / 5)
    result = float(level * factor)
    if not 0 <= result <= 1:
        raise ValueError("Invalid entry risk")
    return result


def schedule(
    model: str, q: Cells, source: Context, v: float, growth: dict[int, float]
) -> tuple[dict[int, dict[int, float]], list[Row]]:
    # @spec SPEC-073#REQ-002 @adr ADR-047#DEC-002
    # @spec SPEC-073#REQ-006 @adr ADR-047#DEC-006
    if model not in (*factorial(), *EXTRA, *FINANCE):
        raise ValueError("Unknown scenario")
    rows = []
    table: dict[int, dict[int, float]] = {}
    for year in range(2016, 2025):
        table[year] = {}
        for age in AGES:
            levels = lagged(source, year, age)
            ratio = growth[group(age)]
            prob = risk(model, q, age, year, levels, v, ratio)
            table[year][age] = prob
            rows.append(
                dict(
                    model=model,
                    year=year,
                    attained=age,
                    context_year=year - 1,
                    partner=levels[0],
                    work=levels[1],
                    power=levels[2],
                    overall=levels[3],
                    speed=v,
                    trend_ratio=ratio,
                    base=q[min(45, max(19, age)), 0],
                    rate=prob,
                )
            )
    return table, rows
