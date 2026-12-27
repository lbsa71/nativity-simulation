from dataclasses import dataclass
from enum import StrEnum

START_YEAR = 1920
END_YEAR = 2050
FIRST_FERTILE_AGE = 15
LAST_FERTILE_AGE = 49
MAX_AGE = 100
INITIAL_POPULATION = 100_000.0
FEMALE_BIRTH_SHARE = 0.488


class Scenario(StrEnum):
    A = "A"
    B = "B"
    C = "C"
    D = "D"


@dataclass(frozen=True, slots=True)
class Conditions:
    partner_formation: float
    separation: float
    peak_timing_age: float
    childfree_value: float
    default_hazard: float
    mortality_scale: float
    immigration_rate: float
    emigration_rate: float


def _progress(year: int, start: int, end: int) -> float:
    return min(1.0, max(0.0, (year - start) / (end - start)))


def conditions(year: int, scenario: Scenario) -> Conditions:
    trend = _progress(year, START_YEAR, 2025)
    change_childfree_value = scenario in {Scenario.B, Scenario.D}
    change_default_hazard = scenario in {Scenario.C, Scenario.D}
    return Conditions(
        partner_formation=0.36 - 0.15 * trend,
        separation=0.04 + 0.04 * trend,
        peak_timing_age=25.0 + 5.0 * trend,
        childfree_value=0.65 * trend if change_childfree_value else 0.0,
        default_hazard=0.15 - 0.11 * trend if change_default_hazard else 0.15,
        mortality_scale=2.2 - 1.5 * trend,
        immigration_rate=0.002 + 0.006 * trend,
        emigration_rate=0.0015 + 0.0025 * trend,
    )


def motivation_share(entry_year: int, scenario: Scenario) -> float:
    """Share with higher latent motivation in the cohort turning 15 this year."""
    shift = _progress(entry_year, 1965, 2025) if scenario == Scenario.D else 0.0
    return 0.75 - 0.18 * shift
