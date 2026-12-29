"""Cohort-weighted fictional names, separate from the demographic random streams."""

import json
from dataclasses import dataclass, replace
from math import isfinite
from pathlib import Path
from random import Random
from typing import Any
from urllib.request import Request, urlopen

# @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
type Tables = dict[str, dict[str, dict[str, int]]]
SOURCES = ("BE0001G/BE0001T100", "BE0001D/BE0001T05AR", "BE0001G/BE0001T03Ar")
SOURCE_FILE = Path(__file__).with_name("scb-names.json")


def combine(out: Tables, table: str, labels: dict[str, str], rows: list[dict[str, Any]]) -> None:
    # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
    for row in rows:
        code, year = row["key"]
        raw = row["values"][-1]
        if not raw.isdigit() or int(raw) <= 0:
            continue
        if table == "BE0001T100" and int(year) >= 1998:
            continue
        if code.startswith(("10", "20")):
            continue
        kind = "S" if table == "BE0001T03Ar" else {"1": "M", "2": "F"}[code[0]]
        name = labels[code].strip()
        names = out.setdefault(kind, {}).setdefault(year, {})
        if name in names and names[name] != int(raw):
            raise ValueError(f"Different counts for {name} in {year}")
        names[name] = int(raw)


def refresh() -> None:
    # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
    tables: Tables = {}
    for source in SOURCES:
        url = "https://api.scb.se/OV0104/v1/doris/sv/ssd/BE/BE0001/" + source
        with urlopen(url, timeout=60) as response:
            variables = json.load(response)["variables"]
        first = variables[0]
        labels = dict(zip(first["values"], first["valueTexts"], strict=True))
        query = [
            dict(code=v["code"], selection=dict(filter="all", values=["*"])) for v in variables
        ]
        body = json.dumps(dict(query=query, response={"format": "json"})).encode()
        with urlopen(
            Request(url, data=body, headers={"Content-Type": "application/json"}), timeout=60
        ) as response:
            combine(tables, source.split("/")[-1], labels, json.load(response)["data"])
    for k, start, end in (("F", 1922, 2022), ("M", 1922, 2022), ("S", 1980, 2021)):
        if set(tables[k]) != set(map(str, range(start, end + 1))):
            raise ValueError("Incomplete series")
    SOURCE_FILE.write_text(
        json.dumps(tables, ensure_ascii=False, sort_keys=True, indent=1) + "\n", encoding="utf-8"
    )


@dataclass(frozen=True, slots=True)
class Identity:
    # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
    given: str
    surname: str
    tradition: str
    reference: int | None

    @property
    def full(self) -> str:
        # @spec SPEC-043#REQ-002 @adr ADR-018#DEC-002
        return self.given + " " + self.surname


def check_weights(weights: Any) -> None:
    # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
    if not isinstance(weights, dict) or not weights:
        raise ValueError("Expected name weights")
    for name, value in weights.items():
        if (
            not name
            or not name.replace("-", "").replace("'", "").replace(" ", "").isalpha()
            or type(value) not in (int, float)
            or not isfinite(value)
            or value <= 0
        ):
            raise ValueError("Invalid name or weight")


class NameBook:
    def __init__(self, tables: Tables, seed: int, options: dict[str, Any]):
        # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
        self.tables = tables
        self.seed = seed
        self.names: dict[int, Identity] = {}
        if not isinstance(options, dict) or options.keys() - {
            "traditions",
            "initial",
            "immigrant",
            "change",
        }:
            raise ValueError("Unknown naming options")
        self.options: dict[str, Any] = {
            "initial": {"SCB": 1},
            "immigrant": {"SCB": 1},
            "traditions": {},
            "change": 0.5,
        }
        self.options.update(options)
        custom = self.options["traditions"]
        if not isinstance(custom, dict) or "SCB" in custom:
            raise ValueError("Invalid naming traditions")
        for group, lists in custom.items():
            check_weights({group: 1})
            if not isinstance(lists, dict) or lists.keys() != {"F", "M", "S"}:
                raise ValueError("Each tradition requires F, M and S")
            for weights in lists.values():
                check_weights(weights)
        for key in ("initial", "immigrant"):
            check_weights(self.options[key])
            if self.options[key].keys() - {"SCB", *custom}:
                raise ValueError("Unknown naming tradition")
        # @spec SPEC-043#REQ-002 @adr ADR-018#DEC-002
        change = self.options["change"]
        if type(change) not in (int, float) or not 0 <= change <= 1:
            raise ValueError("Marriage name change probability must be in [0,1]")
        self.years = {k: sorted(map(int, v)) for k, v in tables.items()}

    @classmethod
    def load(cls, seed: int, options: Path | None = None) -> "NameBook":
        # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
        settings = json.loads(options.read_text(encoding="utf-8-sig")) if options else {}
        return cls(json.loads(SOURCE_FILE.read_text(encoding="utf-8")), seed, settings)

    def choose(self, key: str, weights: dict[str, int]) -> str:
        # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
        rng = Random(f"names/{self.seed}/{key}")
        return rng.choices(list(weights), weights=list(weights.values()))[0]

    def draw(self, pid: int, group: str, kind: str, year: int) -> tuple[str, int | None]:
        # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
        if group == "SCB":
            years = self.years[kind]
            ref = max(years[0], min(year, years[-1]))
            return self.choose(f"{pid}/{kind}", self.tables[kind][str(ref)]), ref
        return self.choose(f"{pid}/{kind}", self.options["traditions"][group][kind]), None

    def enter(
        self,
        pid: int,
        female: bool,
        year: int,
        entry_year: int,
        mother: int = 0,
        father: int = 0,
        immigrant: bool = False,
    ) -> Identity:
        # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
        parents = [self.names[i] for i in [mother, father] if i]
        if parents:
            group = Random(f"origin/{self.seed}/{pid}").choice(parents).tradition
            # @spec SPEC-043#REQ-002 @adr ADR-018#DEC-002
            surname = Random(f"inherit/{self.seed}/{mother}/{father}").choice(parents).surname
        else:
            group = self.choose(
                f"{pid}/origin", self.options["immigrant" if immigrant else "initial"]
            )
            surname, _ = self.draw(pid, group, "S", entry_year)
        given, ref = self.draw(pid, group, "F" if female else "M", year)
        self.names[pid] = Identity(given, surname, group, ref)
        return self.names[pid]

    def marry(self, a: int, b: int, tick: int) -> tuple[int, str] | None:
        # @spec SPEC-043#REQ-002 @adr ADR-018#DEC-002
        rng = Random(f"marriage/{self.seed}/{tick}/{a}/{b}")
        if self.names[a].surname == self.names[b].surname or rng.random() >= self.options["change"]:
            return None
        if rng.random() < 0.5:
            a, b = b, a
        self.names[a] = replace(self.names[a], surname=self.names[b].surname)
        return a, self.names[a].full


if __name__ == "__main__":
    refresh()
