"""Retrospective checks of household burdens and conditional fertility."""

import argparse
from pathlib import Path
from statistics import fmean
from zipfile import ZipFile

from .backtest import Row
from .entry_context import download
from .pressure_budget import Scenario, components
from .pressure_data import GROUPS, calendar, save
from .pressure_panel import read

# @spec SPEC-075#REQ-005 @adr ADR-049#DEC-005
type Rates = dict[tuple[int, int, int], float]


def burden(housing: float, gaps: dict[str, float]) -> float:
    # @spec SPEC-075#REQ-005 @adr ADR-049#DEC-005
    return 100 * (housing - gaps["R"] - gaps["H"]) / (1 + gaps["M"])


def frequency(cells: Rates, year: int, k: int, start: int, end: int) -> float:
    # @spec SPEC-075#REQ-005 @adr ADR-049#DEC-005
    try:
        return 1000 * fmean(cells[year, a, k] for a in range(start, end))
    except KeyError as exc:
        raise ValueError("Incomplete rate panel") from exc


def housing_check() -> list[Row]:
    # @spec SPEC-075#REQ-005 @adr ADR-049#DEC-005
    observed = download(
        4377,
        Upplatelseform="1,2,3",
        Hushallstyp=",".join(GROUPS),
        ContentsCode="000000XI,000000XJ",
        Tid="2021,2024",
    )
    months = calendar(read("monthly75.csv"))
    rows = []
    for home in read("households75.csv"):
        t, g = home["tenure"], home["group"]
        share = float(home["housing_pct"]) / 100
        for y in (2021, 2024):
            pred = fmean(
                burden(share, components(Scenario(), months, y, m, int(t), share))
                for m in range(1, 13)
            )
            actual, margin = [observed[t, g, k, str(y)] for k in ("000000XI", "000000XJ")]
            rows.append(
                dict(
                    group=g,
                    tenure=t,
                    year=y,
                    pred_pct=pred,
                    actual_pct=actual,
                    error_pp=pred - actual,
                    margin_pp=margin,
                    inside=int(abs(pred - actual) <= margin),
                )
            )
    return rows


def rate_check(path: Path) -> list[Row]:
    # @spec SPEC-075#REQ-005 @adr ADR-049#DEC-005
    cells: Rates = {}
    with ZipFile(path) as archive:
        for line in archive.read("SWEmic.txt").decode("utf-8-sig").splitlines()[3:]:
            v = line.split()
            if (
                not v
                or not v[1].isdigit()
                or not 2016 <= int(v[0]) <= 2024
                or not 25 <= int(v[1]) < 40
            ):
                continue
            for k, x in enumerate(v[2:5], 1):
                key = int(v[0]), int(v[1]), k
                if key in cells or not 0 <= float(x) <= 1:
                    raise ValueError("Invalid Swedish rate")
                cells[key] = float(x)
    return [
        dict(year=y, order=k, ages=f"{a}-{b - 1}", per_thousand=frequency(cells, y, k, a, b))
        for y in range(2016, 2025)
        for k in (1, 2, 3)
        for a, b in ((25, 30), (30, 35), (35, 40), (25, 40))
    ]


def main() -> None:
    # @spec SPEC-075#REQ-005 @adr ADR-049#DEC-005
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    checks, rates = housing_check(), rate_check(args.archive)
    args.folder.mkdir(exist_ok=True, parents=True)
    save(args.folder / "burden75.csv", checks)
    save(args.folder / "frequency75.csv", rates)


if __name__ == "__main__":
    main()
