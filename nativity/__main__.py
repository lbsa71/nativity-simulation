import argparse
import csv
from collections.abc import Sequence
from contextlib import ExitStack
from dataclasses import asdict, fields
from pathlib import Path
from tempfile import TemporaryDirectory

from .fertility import AgeFertility
from .inputs import END_YEAR, START_YEAR, Scenario
from .population import AGES, Cohort
from .simulation import Annual, simulate


def write_results(output_dir: Path, scenarios: Sequence[Scenario], end_year: int) -> None:
    columns = {
        "annual.csv": ["scenario", *(field.name for field in fields(Annual))],
        "fertility_by_age.csv": [
            "scenario",
            "year",
            "age",
            *(field.name for field in fields(AgeFertility)),
            "births",
            "asfr",
        ],
        "completed_cohorts.csv": ["scenario", "year", *(field.name for field in fields(Cohort))],
        "population_by_age.csv": ["scenario", "year", "age", "women", "men"],
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output_dir) as work_dir:
        work_path = Path(work_dir)
        with ExitStack() as stack:
            tables = {}
            for name, headings in columns.items():
                stream = stack.enter_context(
                    (work_path / name).open("w", newline="", encoding="utf-8")
                )
                tables[name] = csv.DictWriter(stream, fieldnames=headings)
                tables[name].writeheader()

            for scenario in scenarios:
                for result in simulate(scenario, end_year):
                    year = result.annual.year
                    tables["annual.csv"].writerow({"scenario": scenario, **asdict(result.annual)})
                    tables["completed_cohorts.csv"].writerow(
                        {
                            "scenario": scenario,
                            "year": year,
                            **asdict(result.cohort),
                        }
                    )
                    tables["fertility_by_age.csv"].writerows(
                        {
                            "scenario": scenario,
                            "year": year,
                            "age": age,
                            **asdict(stats),
                            "births": stats.births,
                            "asfr": stats.asfr,
                        }
                        for age, stats in result.fertility.items()
                    )
                    tables["population_by_age.csv"].writerows(
                        {
                            "scenario": scenario,
                            "year": year,
                            "age": age,
                            "women": result.women_by_age[age],
                            "men": result.men_by_age[age],
                        }
                        for age in AGES
                    )

        for name in columns:
            (work_path / name).replace(output_dir / name)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the synthetic fertility simulation.")
    parser.add_argument(
        "--scenario",
        choices=list(Scenario),
        action="append",
        help="repeat to select multiple scenarios (default: all four)",
    )
    parser.add_argument(
        "--end-year",
        default=END_YEAR,
        type=int,
        help=f"inclusive end year, {START_YEAR}-{END_YEAR} (default: {END_YEAR})",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("outputs"),
        help="directory for the CSV results (default: outputs)",
    )
    args = parser.parse_args()
    if not START_YEAR <= args.end_year <= END_YEAR:
        parser.error(f"--end-year must be between {START_YEAR} and {END_YEAR}")
    scenarios = [Scenario(value) for value in dict.fromkeys(args.scenario or list(Scenario))]
    write_results(args.output_dir, scenarios, args.end_year)
    print(f"Ran scenarios {', '.join(scenarios)} for {START_YEAR}-{args.end_year}.")
    print(f"Wrote CSV results to {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()
