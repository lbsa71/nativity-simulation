"""Retrospective national accounting. Never passed to the projection."""

from math import isclose

from .backtest import Row
from .chance_score import YEARS, Sample
from .cohort_path import Frame, Vector, exposed


def reconcile(rows: list[list[int]], annual: dict[int, float]) -> None:
    # @spec SPEC-072#REQ-003 @adr ADR-046#DEC-003
    if len(rows) != len(annual) or {r[0] for r in rows} != set(annual):
        raise ValueError("Incomplete register table")
    for year, total, *terms in rows:
        if len(terms) != 5 or sum(terms) != total or total != annual[year]:
            raise ValueError(f"Unreconciled adjustment {year}")


def residual(opening: Vector, frame: Frame) -> Vector:
    # @spec SPEC-072#REQ-003 @adr ADR-046#DEC-003
    pool = exposed(opening, frame.born[:2], frame)
    return [x - n + d for x, n, d in zip(frame.residents, pool, frame.deaths, strict=True)]


def split(stock_error: float, births: float, deaths: float, cumulative: float) -> float:
    # @spec SPEC-072#REQ-003 @adr ADR-046#DEC-003
    if not isclose(stock_error + cumulative, births - deaths, abs_tol=1e-6, rel_tol=0):
        raise ValueError("Stock and flow accounting failed")
    return stock_error + cumulative


def ledger(data: dict[int, Frame], mean: Sample) -> tuple[list[Row], list[Row]]:
    # @spec SPEC-072#REQ-003 @adr ADR-046#DEC-003
    detail: list[Row] = []
    summary: list[Row] = []
    cumulative = births = deaths = 0.0
    for i, y in enumerate(YEARS):
        frame = data[y]
        difference = residual(data[y - 1].residents, frame)
        detail.extend(
            dict(year=y, age=j // 2, sex=1 + j % 2, residual=x) for j, x in enumerate(difference)
        )
        cumulative += sum(difference)
        births += mean.series["born"][i] - sum(frame.born)
        deaths += mean.series["deaths"][i] - sum(frame.deaths)
        observed = sum(frame.residents)
        raw = mean.series["population"][i] - observed
        net = split(raw, births, deaths, cumulative)
        summary.append(
            dict(
                year=y,
                residual=sum(difference),
                positive=sum(max(x, 0) for x in difference),
                negative=sum(min(x, 0) for x in difference),
                cumulative=cumulative,
                births_error=births,
                deaths_error=deaths,
                stock_error=raw,
                stock_pct=100 * raw / observed,
                flow_error=net,
                flow_pct=100 * net / observed,
            )
        )
    return detail, summary
