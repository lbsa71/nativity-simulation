"""Compare two frozen references against Swedish small-house transaction price indices."""

import csv
import json
from collections.abc import Iterable
from dataclasses import asdict, dataclass
from pathlib import Path
from statistics import mean

# @spec SPEC-035#REQ-001 @adr ADR-012#DEC-001
_REFERENCE = Path(__file__).resolve().parents[1] / "docs" / "scb-small-house-price-2015-2025.csv"
_REGIONS = {"0010": "Stor-Stockholm", "0020": "Stor-Göteborg", "0030": "Stor-Malmö"}
_TRAINING = range(2015, 2020)
_HOLDOUT = range(2020, 2026)


@dataclass(frozen=True)
class Comparison:
    year: int
    observed: int
    level_forecast: int
    growth_forecast: float
    level_error: int
    growth_error: float
    level_error_pct: float
    growth_error_pct: float


def read_prices(stream: Iterable[str]) -> dict[str, dict[int, int]]:
    # @spec SPEC-035#REQ-001 @adr ADR-012#DEC-001
    end = _HOLDOUT[-1]
    start = _TRAINING[0]
    reader = csv.DictReader(stream)
    if reader.fieldnames != ["region", "year", "index"]:
        raise ValueError("unexpected transaction index columns")
    result: dict[str, dict[int, int]] = {region: {} for region in _REGIONS}
    for row in reader:
        region, year, index = row["region"], int(row["year"]), int(row["index"])
        if region not in result or not start <= year <= end:
            raise ValueError(f"unexpected transaction index key: {region}, {year}")
        if year in result[region]:
            raise ValueError(f"duplicate transaction index key: {region}, {year}")
        if index <= 0:
            raise ValueError(f"transaction index must be positive: {region}, {year}")
        result[region][year] = index
    for region, series in result.items():
        missing = sorted(set(range(start, end + 1)) - series.keys())
        if missing:
            raise ValueError(f"missing transaction index for region {region}: {missing}")
    return result


def compare_region(training: dict[int, int], holdout: dict[int, int]) -> list[Comparison]:
    # @spec SPEC-035#REQ-001 @adr ADR-012#DEC-001
    start, origin = _TRAINING[0], _TRAINING[-1]
    if training.keys() != set(_TRAINING) or holdout.keys() != set(_HOLDOUT):
        raise ValueError("unexpected training or holdout period")
    if min(*training.values(), *holdout.values()) <= 0:
        raise ValueError("transaction indices must be positive")
    level = training[origin]
    annual_multiplier = (level / training[start]) ** (1 / (origin - start))
    result = []
    for year in _HOLDOUT:
        observed = holdout[year]
        growth = level * annual_multiplier ** (year - origin)
        level_error, growth_error = level - observed, growth - observed
        result.append(
            Comparison(
                year,
                observed,
                level,
                growth,
                level_error,
                growth_error,
                100 * level_error / observed,
                100 * growth_error / observed,
            )
        )
    return result


def price_report(path: Path = _REFERENCE) -> dict[str, object]:
    # @spec SPEC-035#REQ-001 @adr ADR-012#DEC-001
    with path.open(encoding="utf-8", newline="") as stream:
        prices = read_prices(stream)
    training = {
        region: {year: series[year] for year in _TRAINING} for region, series in prices.items()
    }
    results = {
        region: compare_region(training[region], {year: series[year] for year in _HOLDOUT})
        for region, series in prices.items()
    }
    cells = [cell for rows in results.values() for cell in rows]
    return {
        "source": "SCB TAB1149, permanent small houses (1981 = 100)",
        "forecast_origin": _TRAINING[-1],
        "holdout_years": list(_HOLDOUT),
        "regions": {
            region: {
                "name": _REGIONS[region],
                "training": training[region],
                "comparisons": [asdict(cell) for cell in rows],
            }
            for region, rows in results.items()
        },
        "level_mae_index": mean(abs(cell.level_error) for cell in cells),
        "growth_mae_index": mean(abs(cell.growth_error) for cell in cells),
        "level_mape": mean(abs(cell.level_error_pct) for cell in cells),
        "growth_mape": mean(abs(cell.growth_error_pct) for cell in cells),
    }


if __name__ == "__main__":
    # @spec SPEC-035#REQ-001 @adr ADR-012#DEC-001
    print(json.dumps(price_report(), indent=2))
