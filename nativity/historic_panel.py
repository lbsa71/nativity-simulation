"""Historical benchmarks at the longest supported resolution in each series."""

import argparse
import csv
from collections.abc import Sequence
from pathlib import Path

from .backtest import KEYS, Row, Series, source
from .cohort_path import Vector, distance, frames, trajectories
from .dated_changes import cases
from .historic_scores import scores
from .historical_bridge import DOCS, audit, load
from .pyramid import references


def national(data: Series, y: int, n: int, given: bool) -> dict[str, float]:
    # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
    training = range(y - n, y)
    opening = data[y - 1][0]
    exposure = sum(data[a - 1][0] for a in training)
    result = {}
    for i, name in enumerate(KEYS[1:], 1):
        if given and i > 2:
            continue
        values = [data[a][i] for a in training]
        if None not in values:
            result[name] = opening * sum(v for v in values if v is not None) / exposure
    entries = data[y][3] if given else result.get("immigrants")
    exits = data[y][4] if given else result.get("emigrants")
    if entries is not None and exits is not None:
        result["population"] = opening + result["born"] - result["deaths"] + entries - exits
    return result


def project_bands(before: Vector, now: Vector) -> Vector:
    # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
    def risk(v: Vector, i: int) -> float:
        # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
        if i < 2:
            return sum(v[7:18:2])
        if i >= 34:
            return v[i] + v[i - 2]
        return v[i - 2]

    return [count * risk(now, i) / risk(before, i) for i, count in enumerate(now)]


def bands(values: Sequence[float]) -> Vector:
    # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
    return [*values[:34], sum(values[34::2]), sum(values[35::2])]


def benchmarks(data: Series) -> list[Row]:
    # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
    rows: list[Row] = []
    for y in range(1760, 2026):
        actual = dict(zip(KEYS, data[y], strict=True))
        previous = dict(zip(KEYS, data[y - 1], strict=True))
        rows.append(
            dict(
                year=y,
                model="repeat",
                actual=actual,
                one_step=True,
                predicted={k: v for k, v in previous.items() if v is not None},
            )
        )
        for n in (3, 10):
            for given in (True, False):
                if given and y < 1875:
                    continue
                tag = "given" if given else "free"
                rows.append(
                    dict(
                        year=y,
                        model=f"{tag}{n}",
                        actual=actual,
                        one_step=True,
                        predicted=national(data, y, n, given),
                    )
                )
    return rows


def coarse() -> tuple[list[Row], list[Row]]:
    # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
    pyramid = references()
    values = {
        y: bands(raw["values"]) for y, raw in pyramid.items() if isinstance(raw["values"], list)
    }
    rows = []
    diagnostics = []
    for y in range(1870, 2026):
        prior = values[y - 5]
        predicted = project_bands(values[y - 10], prior)
        for tag, v in (("bands", predicted), ("unchanged", prior)):
            rows.append(
                dict(
                    year=y,
                    model=tag,
                    one_step=False,
                    predicted=dict(tv=distance(v, values[y]), population=sum(v)),
                    actual=dict(tv=0, population=pyramid[y]["total"]),
                )
            )
        diagnostics.append(
            dict(
                year=y,
                start=y - 5,
                observed=pyramid[y]["total"],
                before_residual=pyramid[y - 10]["residual"],
                start_residual=pyramid[y - 5]["residual"],
                end_residual=pyramid[y]["residual"],
                expected=sum(predicted),
                tv=distance(predicted, values[y]),
            )
        )
    return rows, diagnostics


def main() -> None:
    # @spec SPEC-069#REQ-001 @adr ADR-043#DEC-001
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    folder = parser.parse_args().folder
    folder.mkdir(parents=True, exist_ok=True)
    age = load(DOCS / "swedish69.csv")
    bridge = audit(age)
    # @spec SPEC-069#REQ-002 @adr ADR-043#DEC-002
    data = source()
    rows = benchmarks(data)
    other, diagnostics = coarse()
    rows.extend(other)
    paths, params = trajectories(frames(age))
    for r in paths:
        y = r["year"]
        actual = dict(zip(KEYS, data[y], strict=True))
        actual["tv"] = 0
        rows.append(
            dict(
                year=y,
                model=r["model"],
                actual=actual,
                # @spec SPEC-069#REQ-006 @adr ADR-043#DEC-006
                one_step=r["model"] in ("one", "short_one"),
                predicted={k: r[k] for k in ("population", "born", "deaths", "tv")},
            )
        )
    # @spec SPEC-069#REQ-003 @adr ADR-043#DEC-003
    errors, summary = scores(rows)
    # @spec SPEC-069#REQ-005 @adr ADR-043#DEC-005
    events = cases(data)
    for name, items in (
        ("bridge", bridge),
        ("bands", diagnostics),
        ("paths", paths),
        ("profiles", params),
        ("errors", errors),
        ("scores", summary),
        ("events", events),
    ):
        with (folder / f"{name}69.csv").open("x", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(items[0]))
            writer.writeheader()
            writer.writerows(items)


if __name__ == "__main__":
    main()
