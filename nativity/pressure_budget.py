"""Monthly changes as shares of trend disposable income."""

from dataclasses import dataclass
from math import sqrt
from statistics import fmean

from .backtest import Row
from .pressure_data import Months, weights

# @spec SPEC-075#REQ-002 @adr ADR-049#DEC-002
type Factors = tuple[float, float, float]


@dataclass(frozen=True)
class Scenario:
    # @spec SPEC-075#REQ-002 @adr ADR-049#DEC-002
    channels: str = "RIHM"
    buffer: float = 0.20
    debt: float = 2.0
    lag: int = 9
    rate: str = "stock"
    power_base: int = 2020
    strength: float = 1.0


def window(year: int, lag: int) -> list[tuple[int, int]]:
    # @spec SPEC-075#REQ-002 @adr ADR-049#DEC-002
    if not 0 <= lag <= 12:
        raise ValueError("Invalid lag")
    return [(year + (m - lag) // 12, (m - lag) % 12 + 1) for m in range(12)]


def changes(
    tenure: int,
    housing: float,
    buffer: float,
    other: float,
    rent: float,
    power: float,
    rate_gap: float,
    income: float,
    debt: float = 2.0,
) -> dict[str, float]:
    # @spec SPEC-075#REQ-002 @adr ADR-049#DEC-002
    electricity = 0.04 if tenure == 3 else 0.02
    if tenure not in (1, 2, 3) or not electricity <= housing < 1 - buffer or debt < 0:
        raise ValueError("Invalid household")
    return dict(
        R=-debt * rate_gap if tenure != 1 else 0.0,
        I=(1 - buffer - housing) * (1 - other),
        H=electricity * (1 - power)
        + ((housing - electricity) * (1 - rent) if tenure == 1 else 0.0),
        M=income - 1,
    )


def response(delta: float, buffer: float, strength: float = 1.0) -> float:
    # @spec SPEC-075#REQ-002 @adr ADR-049#DEC-002
    if not 0 < buffer < 1 or not 0 <= strength <= 1:
        raise ValueError("Invalid assumed margin or strength")
    return 1 - strength * (1 - sqrt(min(1.0, max(0.0, 1 + delta / buffer))))


def components(
    cfg: Scenario, months: Months, y: int, m: int, tenure: int, housing: float
) -> dict[str, float]:
    # @spec SPEC-075#REQ-002 @adr ADR-049#DEC-002
    now, base = months[y, m], months[2020, m]
    trend = 1.02 ** (y - 2020)
    key = "house" if tenure == 3 else "flat"
    power = now[key] / months[cfg.power_base, m][key] / 1.02 ** (y - cfg.power_base)

    # @spec SPEC-075#REQ-001 @adr ADR-049#DEC-001
    def nominal(year: int) -> float:
        return fmean(months[year, j]["cpi"] * months[year, j]["real_income"] for j in range(1, 13))

    income = nominal(y - 1) / nominal(2020) / 1.02 ** (y - 1 - 2020)
    return changes(
        tenure,
        housing,
        cfg.buffer,
        now["nonhousing"] / base["nonhousing"] / trend,
        now["rent"] / base["rent"] / trend,
        power,
        (now[cfg.rate] - base[cfg.rate]) / 100 / trend,
        income,
        cfg.debt,
    )


def budget(cfg: Scenario, months: Months, homes: list[Row], year: int) -> tuple[Factors, list[Row]]:
    # @spec SPEC-075#REQ-002 @adr ADR-049#DEC-002
    if year < 2022:
        return (1.0, 1.0, 1.0), []
    cells = {(int(r["prior"]), int(r["tenure"])): r for r in homes}
    if len(cells) != 9 or len(homes) != 9:
        raise ValueError("Incomplete housing cells")
    result = []
    rows = []
    for prior in (1, 2, 3):
        shares = weights([float(cells[prior, t]["persons"]) for t in (1, 2, 3)])
        combined = 1.0
        for t, share in enumerate(shares, 1):
            home = cells[prior, t]
            records = []
            for y, m in window(year, cfg.lag):
                values = components(cfg, months, y, m, t, float(home["housing_pct"]) / 100)
                delta = sum(values[k] for k in cfg.channels)
                factor = response(delta, cfg.buffer, cfg.strength)
                records.append(factor)
                rows.append(
                    dict(
                        year=year,
                        prior=prior,
                        tenure=t,
                        weight=share,
                        decision=f"{y}-{m:02}",
                        **values,
                        delta=delta,
                        initial=cfg.buffer,
                        remaining=cfg.buffer + delta,
                        monthly_sek_change=delta
                        * float(home["income_ksek"])
                        * 1000
                        * 1.02 ** (y - 2020)
                        / 12,
                        factor=factor,
                    )
                )
            combined -= share * (1 - fmean(records))
        result.append(max(0.0, combined))
    return (result[0], result[1], result[2]), rows
