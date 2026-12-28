"""SCB housing-cost inputs and the two different consumption scales."""

import csv
from collections.abc import Iterable
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

# @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
CITY_REGIONS = {"0180": "0010", "1480": "0020", "1280": "0042"}
PROFILE_YEAR = 2020
HOLDOUT_YEAR = 2024
AREAS = ("-100", "101-120", "121-140", "141-160")
OPERATING_COMPONENTS = ("020", "040", "050", "060", "070")
type HousingKey = tuple[str, int, str, str, str, str]
type HousingReference = dict[HousingKey, Decimal | None]


def income_weight(child_count: int) -> Decimal:
    # @spec SPEC-037#REQ-001 @adr ADR-014#DEC-001
    return Decimal("1.51") + (
        Decimal("0.52") + Decimal("0.42") * (child_count - 1) if child_count else Decimal(0)
    )


def room_after_housing_weight(child_months: tuple[int, ...]) -> Decimal:
    # @spec SPEC-037#REQ-001 @adr ADR-014#DEC-001
    total = Decimal("1.92")
    for age in child_months:
        if not 0 <= age < 216:
            raise ValueError("budget comparison supports resident children below age 18")
        if age < 48:
            total += Decimal("0.56")
        elif age < 132:
            total += Decimal("0.66")
        else:
            total += Decimal("0.76")
    return total


def rental_rooms(children: int) -> str:
    # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
    return "2" if children == 0 else ("3" if children < 3 else "4")


def freehold_area(children: int) -> str:
    # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
    return AREAS[min(children, len(AREAS) - 1)]


def read_housing_reference(stream: Iterable[str]) -> HousingReference:
    # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
    reader = csv.DictReader(stream)
    if reader.fieldnames != ["series", "year", "region", "tenure", "size", "measure", "sek"]:
        raise ValueError("unexpected SCB housing reference columns")
    values: HousingReference = {}
    for row in reader:
        key = (
            row["series"],
            int(row["year"]),
            row["region"],
            row["tenure"],
            row["size"],
            row["measure"],
        )
        if key in values:
            raise ValueError(f"duplicate SCB housing reference: {key}")
        values[key] = Decimal(row["sek"]) if row["sek"] else None
    return values


def require_value(data: HousingReference, key: HousingKey) -> Decimal:
    # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
    value = data.get(key)
    if value is None or not value.is_finite() or value < 0:
        raise ValueError(f"missing or invalid SCB housing input: {key}")
    return value


def regional_factor(data: HousingReference, region: str, tenure: str) -> Decimal:
    # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
    regional = require_value(data, ("regional", PROFILE_YEAR, region, tenure, "total", "cost"))
    national = require_value(data, ("regional", PROFILE_YEAR, "00", tenure, "total", "cost"))
    return regional / national


def frozen_component(
    data: HousingReference,
    tenure: str,
    area: str,
    component: str,
) -> tuple[Decimal, bool]:
    # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
    key = "components", PROFILE_YEAR, "00", tenure, area, component
    pooled = data.get(key) is None
    lookup = ("components", PROFILE_YEAR, "00", tenure, "totalt", component) if pooled else key
    return require_value(data, lookup), pooled


@dataclass(frozen=True)
class HousingProfile:
    rent_2020: dict[tuple[str, str], Decimal | int]
    owner_2020: dict[tuple[str, str], Decimal | int]
    cpi_2020: Decimal

    def rent(self, city: str, children: int, cpi: Decimal) -> int:
        # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
        rent = self.rent_2020[city, rental_rooms(children)]
        return int((rent * cpi / self.cpi_2020).to_integral_value(rounding=ROUND_HALF_UP))

    def running_cost(self, city: str, area: str, cpi: Decimal) -> int:
        # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
        running = self.owner_2020[city, area]
        return int((running * cpi / self.cpi_2020).to_integral_value(rounding=ROUND_HALF_UP))


def build_profile(data: HousingReference, cpi_2020: Decimal) -> HousingProfile:
    # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
    rent: dict[tuple[str, str], int | Decimal] = {
        (city, rooms): require_value(data, ("rent", PROFILE_YEAR, city, "1", rooms, "cost"))
        for city in CITY_REGIONS
        for rooms in ("2", "3", "4")
    }
    owner: dict[tuple[str, str], int | Decimal] = {
        (city, area): regional_factor(data, region, "3")
        * sum(frozen_component(data, "3", area, component)[0] for component in OPERATING_COMPONENTS)
        for city, region in CITY_REGIONS.items()
        for area in AREAS
    }
    return HousingProfile(rent, owner, cpi_2020)
