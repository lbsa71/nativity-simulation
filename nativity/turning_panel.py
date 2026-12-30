"""Rolling Swedish turning-point controls on the continuous population path."""

import argparse
import csv
from math import isclose
from pathlib import Path

from .backtest import KEYS, Row, Series, source
from .cohort_path import Frame, Vector, fertile, frames, learn, path
from .historic_scores import scores
from .historical_bridge import DOCS
from .historical_bridge import load as tables
from .turning_data import WINDOWS, Cells, Grid, changes, load
from .turning_dates import audit
from .turning_signals import RULES, Factors, Macro, clip, factors, inputs, signal


def forecast(
    v: Vector, prior: Vector, total: float, cells: Cells, rule: str, y: int, f: Factors
) -> tuple[float, Vector]:
    # @spec SPEC-070#REQ-002 @adr ADR-044#DEC-002
    amount = sum(cells.values())
    if not amount:
        raise ValueError("Missing prior profile")
    result = [0.0] * 4
    for (a, k), count in cells.items():
        relative = (v[2 * a - 1] + v[2 * a + 1]) / (prior[2 * a - 1] + prior[2 * a + 1])
        result[k - 1] += count / amount * total * relative * (1 + signal(rule, y, a, k, f))
    return sum(result), result


def signals(y: int, macro: Macro, data: dict[int, Frame]) -> Factors:
    # @spec SPEC-070#REQ-002 @adr ADR-044#DEC-002
    prev = sum(data[y - 1].born) / fertile(data[y - 2].residents)
    older = sum(data[y - 2].born) / fertile(data[y - 3].residents)
    return dict(**factors(y, macro), trend=clip(0.5 * (prev / older - 1)))


def panel(
    data: dict[int, Frame], observed: Series, births: Grid, macro: Macro
) -> tuple[list[Row], list[Row], list[Row]]:
    # @spec SPEC-070#REQ-003 @adr ADR-044#DEC-003
    fit = {y: learn(data, y, 1) for y in range(1971, 2026)}
    previous = {}
    with (DOCS / "paths69.csv").open(encoding="utf-8") as file:
        for record in csv.DictReader(file):
            previous[record["model"], int(record["year"])] = record
    raw = []
    held = []
    controls = []
    for rule in RULES:

        def predict(y: int, v: Vector, policy: str = rule) -> Vector:
            # @spec SPEC-070#REQ-002 @adr ADR-044#DEC-002
            weights = fit[y][0]
            if policy == "short":
                return [x * fertile(v) for x in weights]
            context = signals(y - 2 if policy == "delay" else y, macro, data)
            prior = data[y - 2].residents
            total = sum(data[y - 1].born)
            projected, _ = forecast(v, prior, total, births[y - 1], policy, y, context)
            return [projected * x / sum(weights) for x in weights]

        # @spec SPEC-070#REQ-003 @adr ADR-044#DEC-003
        for horizon in ("short", "short_one"):
            one = horizon == "short_one"
            runs = [(y, y) for y in range(1971, 2025)] if one else [(1971, 2024)]
            for start, end in runs:
                for r in path(data, fit, start, end, horizon, predict=predict):
                    y = r["year"]
                    if rule == "short":
                        old = previous[horizon, y]
                        if any(float(old[k]) != v for k, v in r.items() if k != "model"):
                            raise ValueError("Original benchmark changed")
                    actual: Row = dict(zip(KEYS, observed[y], strict=True))
                    actual["tv"] = 0.0
                    raw.append(
                        dict(
                            year=y,
                            model=rule + ("_one" if one else ""),
                            actual=actual,
                            one_step=one,
                            predicted={k: r[k] for k in ("population", "born", "deaths", "tv")},
                        )
                    )
        trial = sum(predict(2025, data[2024].residents))
        actual25 = observed[2025][1]
        held.append(
            dict(
                model=rule,
                year=2025,
                prediction=trial,
                actual=actual25,
                error=100 * abs(trial / actual25 - 1),
            )
        )
    for y in range(1971, 2026):
        controls.append(
            dict(
                year=y,
                prior_scb=observed[y - 1][1],
                prior_hfd=sum(births[y - 1].values()),
                **signals(y, macro, data),
            )
        )
    return raw, held, controls


def compare(rows: list[Row]) -> list[Row]:
    # @spec SPEC-070#REQ-003 @adr ADR-044#DEC-003
    groups = {(r["model"], r["year"]): r for r in rows if r["metric"] == "born"}
    result = []
    for rule in RULES:
        for start, end in (*WINDOWS, (1970, 2024), (2015, 2024)):
            sample = [groups[rule, y] for y in range(start + 1, end + 1)]
            diffs = [r["prediction"] - r["actual"] for r in sample]
            gained = lost = direction = 0
            for r in sample:
                year = r["year"]
                base = groups["short", year]
                gained += int(r["within"] > base["within"])
                lost += int(r["within"] < base["within"])
                if year > 1971:
                    last = groups[rule, year - 1]
                    direction += int(
                        (r["prediction"] - last["prediction"]) * (r["actual"] - last["actual"]) > 0
                    )
            result.append(
                dict(
                    model=rule,
                    start=start,
                    end=end,
                    years=len(sample),
                    hits=sum(r["within"] for r in sample),
                    gained=gained,
                    lost=lost,
                    mae=sum(map(abs, diffs)) / len(diffs),
                    bias=sum(diffs) / len(diffs),
                    direction=direction,
                    comparisons=len(sample) - int(start == 1970),
                )
            )
    return result


def main() -> None:
    # @spec SPEC-070#REQ-003 @adr ADR-044#DEC-003
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    observed = source()
    births, exposure = load(args.archive)
    parts = changes(births, exposure, observed)
    data = frames(tables(DOCS / "swedish69.csv"))
    raw, held, features = panel(data, observed, births, inputs(DOCS / "macro70.csv"))
    errors, summary = scores(raw)
    windows = compare(errors)
    # @spec SPEC-070#REQ-006 @adr ADR-044#DEC-006
    dates, timing = audit(errors)
    if len(errors) != len(RULES) * 2 * 54 * 4 or not all(
        isclose(r["actual"], observed[2025][1]) for r in held
    ):
        raise ValueError("Incomplete panel")
    args.folder.mkdir(parents=True, exist_ok=True)
    for name, rows in (
        ("components", parts),
        ("signals", features),
        ("errors", errors),
        ("scores", summary),
        ("windows", windows),
        ("check", held),
        # @spec SPEC-070#REQ-006 @adr ADR-044#DEC-006
        ("dates", dates),
        ("timing", timing),
    ):
        with (args.folder / f"{name}70.csv").open("x", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
