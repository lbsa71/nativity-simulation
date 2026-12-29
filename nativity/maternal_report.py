"""Check Swedish openings, then compare the paired locked sibling paths."""

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean
from zipfile import ZipFile

from .age_panel import ROOT, SEEDS, SIZE, YEARS, Row
from .first_lock import targets
from .first_panel import ARMS
from .first_report import Data, Paths, change, check, estimate, observations, prepare, spread
from .maternal_hfd import AGES, load
from .maternal_panel import design
from .migration import OPENINGS
from .parity_report import ledger, read


def check_openings(rows: list[Row]) -> None:
    # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
    ages: Counter[tuple[str, ...]] = Counter()
    margins: Counter[tuple[str, ...]] = Counter()
    for r in rows:
        key = (r["start"], r["seed"], r["age"])
        ages[key + (r["rule"],)] += int(r["n"]) * (1 if r["phase"] == "before" else -1)
        if r["start"] == "2012":
            margins[key + (r["phase"], r["parity"])] += int(r["n"]) * (
                1 if r["rule"] == "uniform" else -1
            )
    if not rows or any(ages.values()) or any(margins.values()):
        raise ValueError("Age stock or matched parity changed")


def opening_scores(rows: list[Row], folder: Path) -> list[Row]:
    # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
    check_openings(rows)
    out = []
    for start, rule in [(2012, "weighted"), (2012, "uniform"), (2020, "weighted")]:
        stock, _ = load(folder, start, rule == "weighted")
        selected = [r for r in rows if int(r["start"]) == start and r["rule"] == rule]
        for phase in ("before", "after"):
            data = [r for r in selected if r["phase"] == phase]
            n: Counter[tuple[int, int]] = Counter()
            counts: Counter[tuple[int, int, int]] = Counter()
            for r in data:
                key = int(r["seed"]), int(r["age"])
                n[key] += int(r["n"])
                counts[(*key, int(r["parity"]))] += int(r["n"])
            if set(n) != {(s, a) for s in SEEDS for a in AGES}:
                raise ValueError("Missing age or seed")
            for lo, hi in ((18, 24), (25, 29), (30, 34), (35, 39), (40, 49), (18, 49)):
                cells = [r for r in data if lo <= int(r["age"]) <= hi]
                total = sum(int(r["n"]) for r in cells)
                for k in range(5):
                    group = [r for r in cells if int(r["parity"]) == k]
                    size = sum(int(r["n"]) for r in group)
                    errors = [
                        counts[s, a, k] - n[s, a] * stock[a][k] / sum(stock[a])
                        for s, a in n
                        if lo <= a <= hi
                    ]
                    if phase == "after" and max(map(abs, errors)) > 1.000001:
                        raise ValueError("Parity quota missed")
                    recent = sum(int(r["n"]) for r in group if 0 <= int(r["duration"]) < 3)
                    out.append(
                        dict(
                            start=start,
                            rule=rule,
                            phase=phase,
                            ages=f"{lo}-{hi}",
                            parity=k,
                            share_pct=100 * size / total,
                            error_pp=100 * sum(errors) / total,
                            recent_pct=100 * recent / size if k and size else None,
                        )
                    )
    return out


def pooled(pairs: list[tuple[float, float]]) -> float:
    # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
    denominator = sum(e for _, e in pairs)
    if denominator <= 0:
        raise ValueError("Missing exposure")
    return 1000 * sum(b for b, _ in pairs) / denominator


def exposure_error(sample: list[float], scale: float, observed: float) -> float:
    # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
    if observed <= 0:
        raise ValueError("Missing exposure")
    return 100 * (mean(sample) * scale / observed - 1)


def rates(archive: Path, old: Data, new: Data) -> list[Row]:
    # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
    def series(name: str) -> dict[tuple[int, int], list[str]]:
        # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
        with ZipFile(archive) as z:
            lines = z.read(name).decode("utf-8-sig").splitlines()[3:]
        return {
            (int(v[0]), int(v[1])): v for line in lines if (v := line.split()) and v[1].isdigit()
        }

    mic = series("SWEmic.txt")
    exp = series("SWEexposRRpac.txt")
    result = []
    for y in YEARS:
        for i in [1, 2]:
            pairs = []
            for a in AGES:
                e = float(exp[y, a][i + 2])
                if e:
                    pairs.append((e * float(mic[y, a][i + 2]), e))
            row: Row = dict(year=y, metric=f"b{i + 1}", hfd=pooled(pairs))
            for label, data in (("original", old), ("rebuilt", new)):
                rows = [data["live", s, y] for s in SEEDS]
                row[label + "_exposure_error_pct"] = exposure_error(
                    [float(r[f"women{i}"]) for r in rows],
                    OPENINGS[2012] / SIZE,
                    sum(e for _, e in pairs),
                )
                row[label] = pooled(
                    [(float(r[row["metric"]]), float(r[f"women{i}"])) for r in rows]
                )
            result.append(row)
    return result


def panel(rows: list[Row]) -> dict[tuple[str, str], Data]:
    # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
    groups: dict[tuple[str, str], Data] = defaultdict(dict)
    for r in rows:
        ledger(r)
        group = groups[r["arm"], r["rule"]]
        key = r["mode"], int(r["seed"]), int(r["year"])
        if key in group:
            raise ValueError("Repeated trial year")
        group[key] = r
    expected = 0
    for s, arm, mode, rule in design():
        opening = SIZE
        for y in range(ARMS[arm][0], 2025):
            expected += 1
            r = groups[arm, rule][mode, s, y]
            if opening != int(r["opening"]):
                raise ValueError("Missing annual link")
            opening += (
                int(r["born"]) - int(r["deaths"]) + int(r["immigrants"]) - int(r["emigrants"])
            )
            if opening != int(r["closing"]):
                raise ValueError("Broken balance")
    if len(rows) != expected:
        raise ValueError("Unexpected trials")
    return groups


def evaluate(arm: str, data: Data, cells: list[Row], modes: tuple[str, ...]) -> list[Paths]:
    # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
    source = targets()
    sample = prepare(cells, data, range(ARMS[arm][0], 2025))
    support: list[Row] = []
    runs = [
        estimate(arm, data, sample, source, omit, support, modes=modes) for omit in (None, *SEEDS)
    ]
    print(
        arm,
        "firsts using adjacent ages",
        sum(r["first"] for r in support if r["age"] != r["donor_age"]),
        "/",
        sum(r["first"] for r in support),
    )
    for y, r in runs[0]["exact"].items():
        if r["b1"] != sum(source[y].values()):
            raise ValueError("First birth margin failed")
        if "live" in modes and abs(runs[0]["live"][y]["b1"] - r["b1"]) > OPENINGS[
            ARMS[arm][0]
        ] / SIZE / len(SEEDS):
            raise ValueError("Live first birth rounding failed")
    return runs


def compare(
    arm: str, rule: str, old: list[Paths], new: list[Paths], data: Data, control: Data
) -> tuple[list[Row], list[Row]]:
    # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
    actual = observations()
    start = ARMS[arm][0]
    windows = (
        [("endpoints", [2016], [2024]), ("triennia", [2016, 2017, 2018], [2022, 2023, 2024])]
        if start == 2012
        else [("restart", [2021], [2024])]
    )
    paths = []
    scores = []
    for mode, series in new[0].items():
        for k in ("b2", "b3", "siblings"):
            meta: Row = dict(arm=arm, rule=rule, mode=mode, metric=k)
            for y, r in series.items():
                entry = []
                for group in (control, data):
                    key = "live" if mode == "live" else "free"
                    orders = ("b2", "b3", "b4plus") if k == "siblings" else (k,)
                    entry.append(
                        OPENINGS[start]
                        / SIZE
                        * mean(
                            sum(int(group[key, s, y]["entry_" + order]) for order in orders)
                            for s in SEEDS
                        )
                    )
                paths.append(
                    dict(
                        **meta,
                        year=y,
                        observed=actual[y][k],
                        original=old[0][mode][y][k],
                        rebuilt=r[k],
                        original_entry=entry[0],
                        rebuilt_entry=entry[1],
                    )
                )
            for name, before, after in windows:
                effects = []
                errors = []
                for runs in (old, new):
                    effects.append(
                        [
                            change({yr: v[k] for yr, v in run[mode].items()}, before, after)
                            for run in runs
                        ]
                    )
                    errors.append(
                        mean(abs(runs[0][mode][yr][k] - actual[yr][k]) for yr in range(2020, 2025))
                    )
                obs = change({yr: v[k] for yr, v in actual.items()}, before, after)
                diff = [b - a for a, b in zip(*effects, strict=True)]
                scores.append(
                    dict(
                        **meta,
                        period=name,
                        observed=obs,
                        original=effects[0][0],
                        rebuilt=effects[1][0],
                        two_se=spread(effects[1][1:]),
                        delta=diff[0],
                        paired_two_se=spread(diff[1:]),
                        original_mae=errors[0],
                        rebuilt_mae=errors[1],
                    )
                )
    return paths, scores


def main() -> None:
    # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("bank", type=Path)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    folder = args.folder
    stocks = opening_scores(read(folder / "open64.csv"), args.bank)
    groups = panel(read(folder / "panel64.csv"))
    cells = read(folder / "cohorts64.csv")
    old = check(read(ROOT / "docs/first63.csv"))
    previous = read(ROOT / "docs/cohorts63.csv")
    locked = read(ROOT / "docs/locked63.csv")
    paths = []
    scores = []
    for (arm, rule), data in groups.items():
        modes = ("exact", "live") if arm == "reference" and rule == "weighted" else ("exact",)
        baseline = evaluate(arm, old[arm], [r for r in previous if r["arm"] == arm], modes)
        for r in locked:
            if r["arm"] == arm and r["mode"] in modes:
                if any(
                    abs(v - float(r[k])) > 1e-6
                    for k, v in baseline[0][r["mode"]][int(r["year"])].items()
                ):
                    raise ValueError("Frozen control changed")
        runs = evaluate(
            arm, data, [r for r in cells if r["arm"] == arm and r["rule"] == rule], modes
        )
        annual, results = compare(arm, rule, baseline, runs, data, old[arm])
        paths.extend(annual)
        scores.extend(results)
    comparison = rates(args.archive, old["reference"], groups["reference", "weighted"])
    for name, rows in [
        ("start64", stocks),
        ("contrasts64", scores),
        ("paths64", paths),
        ("rates64", comparison),
    ]:
        with (folder / (name + ".csv")).open("x", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
