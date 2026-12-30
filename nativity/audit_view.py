"""Build the portable Swedish audit from published aggregate files."""

import argparse
import csv
import json
from pathlib import Path

from .backtest import Row
from .historical_bridge import DOCS


def render(tables: dict[str, list[Row]], template: str) -> str:
    # @spec SPEC-074#REQ-006 @adr ADR-048#DEC-006
    payload = {
        k: [list(rows[0]), [[r[col] for col in rows[0]] for r in rows]]
        for k, rows in tables.items()
    }
    text = json.dumps(payload, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return template.replace("__DATA__", text.replace("<", "\\u003c"))


def main() -> None:
    # @spec SPEC-074#REQ-006 @adr ADR-048#DEC-006
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    years: dict[tuple[str, str], Row] = {}
    for name in ("bands73", "market_bands73"):
        with (DOCS / f"{name}.csv").open(encoding="utf-8") as file:
            for r in csv.DictReader(file):
                if r["metric"] in (
                    "born",
                    "first",
                    "second",
                    "third",
                    "later",
                    "deaths",
                    "population",
                ):
                    m, y = r["model"], r["year"]
                    row = years.setdefault((m, y), dict(model=m, year=y))
                    row[r["metric"]] = str(float(r["mean"]) - float(r["observed"]))
    tables = {"annual": list(years.values())}
    for key in ("inventory", "overview", "births", "population", "economy", "individual"):
        with (args.folder / f"{key}74.csv").open(encoding="utf-8") as file:
            tables[key] = list(csv.DictReader(file))
    with args.output.open("x", encoding="utf-8", newline="") as stream:
        template = Path(__file__).with_suffix(".html").read_text(encoding="utf-8")
        stream.write(render(tables, template))


if __name__ == "__main__":
    main()
