from collections.abc import Iterator
from dataclasses import dataclass
from math import fsum

from .fertility import AgeFertility, reproduce
from .inputs import END_YEAR, START_YEAR, Scenario, conditions
from .population import AGES, Cohort, advance, initialize


@dataclass(frozen=True, slots=True)
class Annual:
    year: int
    population_start: float
    population_end: float
    births: float
    planned_births: float
    default_births: float
    deaths: float
    immigrants: float
    emigrants: float
    tfr: float
    mean_age_at_first_birth: float | None
    ages_0_14: float
    ages_15_64: float
    ages_65_plus: float
    dependency_ratio: float | None


@dataclass(frozen=True, slots=True)
class YearResult:
    annual: Annual
    fertility: dict[int, AgeFertility]
    cohort: Cohort
    women_by_age: dict[int, float]
    men_by_age: dict[int, float]


def simulate(scenario: Scenario, end_year: int = END_YEAR) -> Iterator[YearResult]:
    if not START_YEAR <= end_year <= END_YEAR:
        raise ValueError(f"end_year must be between {START_YEAR} and {END_YEAR}")

    population = initialize(scenario)
    for year in range(START_YEAR, end_year + 1):
        period = conditions(year, scenario)
        population_start = population.total
        population.women, fertility = reproduce(population.women, period)
        planned_births = fsum(stats.planned_births for stats in fertility.values())
        default_births = fsum(stats.default_births for stats in fertility.values())
        births = planned_births + default_births
        first_births = fsum(stats.first_births for stats in fertility.values())
        age_at_first_birth = fsum(age * stats.first_births for age, stats in fertility.items())

        population, flows, cohort = advance(population, births, year, scenario, period)
        women_by_age = population.women_by_age()
        men_by_age = {age: population.men.get(age, 0.0) for age in AGES}
        by_age = [women_by_age[age] + men_by_age[age] for age in AGES]
        young = fsum(by_age[:15])
        working = fsum(by_age[15:65])
        older = fsum(by_age[65:])
        annual = Annual(
            year=year,
            population_start=population_start,
            population_end=population.total,
            births=births,
            planned_births=planned_births,
            default_births=default_births,
            deaths=flows.deaths,
            immigrants=flows.immigrants,
            emigrants=flows.emigrants,
            tfr=fsum(stats.asfr for stats in fertility.values()),
            mean_age_at_first_birth=age_at_first_birth / first_births if first_births else None,
            ages_0_14=young,
            ages_15_64=working,
            ages_65_plus=older,
            dependency_ratio=(young + older) / working if working else None,
        )
        yield YearResult(annual, fertility, cohort, women_by_age, men_by_age)
