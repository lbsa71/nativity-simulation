"""Run the discrepancy audit from versioned panels and a local Swedish archive."""

import argparse
import csv
from io import StringIO
from pathlib import Path

from .audit_economy import economy
from .audit_individual import individual
from .audit_inventory import inventory
from .audit_overview import METRICS, overview
from .audit_population import localize
from .backtest import Row
from .entry_effects import EXTRA, factorial
from .entry_finance import FINANCE
from .entry_sales import MARKET
from .historical_bridge import DOCS


def encode(rows: list[Row]) -> str:
    # @spec SPEC-074#REQ-004 @adr ADR-048#DEC-004
    if not rows or any(r.keys() != rows[0].keys() for r in rows):
        raise ValueError("Incomplete export")
    stream = StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def main() -> None:
    # @spec SPEC-074#REQ-002 @adr ADR-048#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    bands: list[Row] = []
    for name in ("bands73.csv", "market_bands73.csv"):
        with (DOCS / name).open(encoding="utf-8") as f:
            bands.extend(csv.DictReader(f))
    summary = overview(bands)
    scenarios = (*factorial(), *EXTRA, *FINANCE, *MARKET)
    if {(r["model"], r["metric"]) for r in summary} != {(s, k) for s in scenarios for k in METRICS}:
        raise ValueError("Missing comparisons")
    # @spec SPEC-074#REQ-001 @adr ADR-048#DEC-001
    tables = {"overview": summary, "inventory": inventory()}
    # @spec SPEC-074#REQ-004 @adr ADR-048#DEC-004
    tables["economy"] = economy()
    # @spec SPEC-074#REQ-005 @adr ADR-048#DEC-005
    tables["individual"] = individual(args.archive)
    # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
    tables["births"], tables["population"] = localize(args.archive, bands)
    args.output.mkdir(parents=True, exist_ok=False)
    for key, rows in tables.items():
        (args.output / f"{key}74.csv").write_text(encode(rows), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
