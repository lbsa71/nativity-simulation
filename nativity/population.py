from collections import defaultdict
from dataclasses import dataclass, field
from math import exp, fsum

from .inputs import (
    FEMALE_BIRTH_SHARE,
    FIRST_FERTILE_AGE,
    INITIAL_POPULATION,
    LAST_FERTILE_AGE,
    MAX_AGE,
    START_YEAR,
    Conditions,
    Scenario,
    motivation_share,
)

AGES = range(MAX_AGE + 1)
_ARRIVAL_WEIGHTS = tuple(
    exp(-(((age - 27) / 13) ** 2)) + 0.28 * exp(-(((age - 6) / 8) ** 2)) for age in AGES
)
_ARRIVAL_WEIGHT_TOTAL = fsum(_ARRIVAL_WEIGHTS)


@dataclass(frozen=True, slots=True)
class FemaleState:
    age: int
    parity: int = 0
    motivated: bool = False
    partnered: bool = False


@dataclass(slots=True)
class Population:
    women: dict[FemaleState, float] = field(default_factory=dict)
    men: dict[int, float] = field(default_factory=dict)

    @property
    def total(self) -> float:
        return fsum(self.women.values()) + fsum(self.men.values())

    def women_by_age(self) -> dict[int, float]:
        totals = dict.fromkeys(AGES, 0.0)
        for state, count in self.women.items():
            totals[state.age] += count
        return totals


@dataclass(frozen=True, slots=True)
class Flows:
    deaths: float
    immigrants: float
    emigrants: float


@dataclass(frozen=True, slots=True)
class Cohort:
    birth_year: int
    women: float
    mean_births: float | None
    childless_share: float | None


def _enter_women(
    women: dict[FemaleState, float],
    age: int,
    count: float,
    year: int,
    scenario: Scenario,
) -> None:
    if not FIRST_FERTILE_AGE <= age <= LAST_FERTILE_AGE:
        state = FemaleState(age)
        women[state] = women.get(state, 0.0) + count
        return

    higher_motivation = motivation_share(year - (age - FIRST_FERTILE_AGE), scenario)
    adult_share = min(1.0, max(0.0, (age - 17) / 18))
    partnered_share = 0.70 * adult_share
    parity_shares = (
        1.0 - 0.78 * adult_share,
        0.20 * adult_share,
        0.37 * adult_share,
        0.21 * adult_share,
    )
    for parity, parity_share in enumerate(parity_shares):
        for motivated, motive_share in (
            (False, 1.0 - higher_motivation),
            (True, higher_motivation),
        ):
            for partnered, partner_share in (
                (False, 1.0 - partnered_share),
                (True, partnered_share),
            ):
                weight = parity_share * motive_share * partner_share
                if weight > 0.0:
                    state = FemaleState(age, parity, motivated, partnered)
                    women[state] = women.get(state, 0.0) + count * weight


def initialize(scenario: Scenario) -> Population:
    population = Population()
    age_weights = tuple(exp(-((age / 55) ** 2)) for age in AGES)
    weight_total = fsum(age_weights)
    for age, weight in enumerate(age_weights):
        count = INITIAL_POPULATION * weight / weight_total
        _enter_women(population.women, age, 0.50 * count, START_YEAR - 1, scenario)
        population.men[age] = 0.50 * count
    return population


def _exit_rates(age: int, male: bool, period: Conditions) -> tuple[float, float]:
    infant_risk = 0.007 if age == 0 else 0.0
    mortality = (0.0003 + infant_risk + 0.000035 * exp(age / 11)) * period.mortality_scale
    death = min(1.0, mortality * (1.18 if male else 1.0))
    emigration = period.emigration_rate * (0.35 + 1.50 * exp(-(((age - 27) / 13) ** 2)))
    return death, (1.0 - death) * emigration


def advance(
    population: Population,
    births: float,
    year: int,
    scenario: Scenario,
    period: Conditions,
) -> tuple[Population, Flows, Cohort]:
    """Apply demographic exits, age survivors, then add newborns and arrivals."""
    women: dict[FemaleState, float] = defaultdict(float)
    men: dict[int, float] = defaultdict(float)
    female_rates = tuple(_exit_rates(age, False, period) for age in AGES)
    deaths = emigrants = completed = completed_births = childless = 0.0

    for state, count in population.women.items():
        death_rate, emigration_rate = female_rates[state.age]
        deaths += count * death_rate
        emigrants += count * emigration_rate
        survivors = count * (1.0 - death_rate - emigration_rate)
        age = min(state.age + 1, MAX_AGE)
        if age == FIRST_FERTILE_AGE:
            _enter_women(women, age, survivors, year, scenario)
        elif age == LAST_FERTILE_AGE + 1:
            completed += survivors
            completed_births += survivors * state.parity
            if state.parity == 0:
                childless += survivors
            women[FemaleState(age)] += survivors
        else:
            women[FemaleState(age, state.parity, state.motivated, state.partnered)] += survivors

    for age, count in population.men.items():
        death_rate, emigration_rate = _exit_rates(age, True, period)
        deaths += count * death_rate
        emigrants += count * emigration_rate
        men[min(age + 1, MAX_AGE)] += count * (1.0 - death_rate - emigration_rate)

    women[FemaleState(0)] += FEMALE_BIRTH_SHARE * births
    men[0] += (1.0 - FEMALE_BIRTH_SHARE) * births
    immigrants = population.total * period.immigration_rate
    if immigrants > 0.0:
        for age, weight in enumerate(_ARRIVAL_WEIGHTS):
            arrival_count = immigrants * weight / _ARRIVAL_WEIGHT_TOTAL
            _enter_women(women, age, 0.50 * arrival_count, year, scenario)
            men[age] += 0.50 * arrival_count

    cohort = Cohort(
        birth_year=year - (LAST_FERTILE_AGE + 1),
        women=completed,
        mean_births=completed_births / completed if completed else None,
        childless_share=childless / completed if completed else None,
    )
    return Population(women, men), Flows(deaths, immigrants, emigrants), cohort
