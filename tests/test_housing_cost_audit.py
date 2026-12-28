import unittest
from decimal import Decimal
from io import StringIO

from nativity.housing_costs import (
    AREAS,
    CITY_REGIONS,
    OPERATING_COMPONENTS,
    HousingProfile,
    HousingReference,
    build_profile,
    freehold_area,
    income_weight,
    read_housing_reference,
    rental_rooms,
    room_after_housing_weight,
)


class HousingCostAuditTests(unittest.TestCase):
    def test_room_after_housing_has_its_own_age_dependent_weights(self) -> None:
        # @spec SPEC-037#REQ-001 @adr ADR-014#DEC-001
        self.assertEqual(room_after_housing_weight(()), Decimal("1.92"))
        self.assertEqual(room_after_housing_weight((47,)), Decimal("2.48"))
        self.assertEqual(room_after_housing_weight((48, 131, 132)), Decimal("4.00"))
        self.assertEqual(income_weight(3), Decimal("2.87"))

    def test_training_costs_ignore_holdout_and_bin_size(self) -> None:
        # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
        for children, rooms, area in (
            (0, "2", "-100"),
            (1, "3", "101-120"),
            (2, "3", "121-140"),
            (5, "4", "141-160"),
        ):
            self.assertEqual((rental_rooms(children), freehold_area(children)), (rooms, area))
        p = HousingProfile(
            rent_2020={("0180", "2"): 80_000, ("0180", "4"): 120_000},
            owner_2020={("0180", "-100"): 55_000},
            cpi_2020=Decimal(".80"),
        )
        self.assertEqual(p.rent("0180", 0, Decimal("1")), 100_000)
        self.assertEqual(p.rent("0180", 5, Decimal("1")), 150_000)
        self.assertEqual(p.running_cost("0180", "-100", Decimal("1")), 68_750)

    def test_reference_preserves_suppressed_cells_and_rejects_duplicate_keys(self) -> None:
        # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
        header = "series,year,region,tenure,size,measure,sek\n"
        row = "components,2020,00,3,-100,060,\n"
        parsed = read_housing_reference(StringIO(header + row))
        self.assertIsNone(parsed["components", 2020, "00", "3", "-100", "060"])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            read_housing_reference(StringIO(header + row * 2))

    def test_profile_is_independent_of_holdout_and_pools_only_suppressed_component(self) -> None:
        # @spec SPEC-037#REQ-002 @adr ADR-014#DEC-002
        data: HousingReference = {}
        for city, region in CITY_REGIONS.items():
            for room in ("2", "3", "4"):
                data["rent", 2020, city, "1", room, "cost"] = Decimal(room) * 30_000
            data["regional", 2020, region, "3", "total", "cost"] = Decimal(120_000)
        data["regional", 2020, "00", "3", "total", "cost"] = Decimal(100_000)
        for area in (*AREAS, "totalt"):
            for component in OPERATING_COMPONENTS:
                data["components", 2020, "00", "3", area, component] = Decimal(10_000)
        data["components", 2020, "00", "3", "-100", "060"] = None
        data["components", 2020, "00", "3", "totalt", "060"] = Decimal(20_000)

        profile = build_profile(data, Decimal(1))
        data["rent", 2024, "0180", "1", "3", "cost"] = Decimal(900_000)
        data["regional", 2024, "0010", "3", "total", "cost"] = Decimal(900_000)
        data["components", 2024, "00", "3", "-100", "060"] = Decimal(900_000)
        self.assertEqual(build_profile(data, Decimal(1)), profile)
        self.assertEqual(profile.rent("0180", 1, Decimal(1)), 90_000)
        self.assertEqual(profile.running_cost("0180", "-100", Decimal(1)), 72_000)
        self.assertEqual(profile.running_cost("0180", "101-120", Decimal(1)), 60_000)
