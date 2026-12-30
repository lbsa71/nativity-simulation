"""SCB AKU table B1.4 and monthly live birth controls."""

from .backtest import Row
from .entry_context import download

# @spec SPEC-076#REQ-002 @adr ADR-050#DEC-002
# AM110SM2201 p.44, both sexes, January 2021 to May 2022.
PARENTS = (
    30.6,
    31.9,
    35.6,
    36.4,
    34.2,
    35.1,
    33.3,
    31.3,
    29.0,
    27.8,
    22.9,
    26.9,
    37.1,
    30.7,
    21.7,
    20.8,
    18.4,
)
OTHERS = (
    26.6,
    26.7,
    28.8,
    26.8,
    27.5,
    25.7,
    21.1,
    23.2,
    22.8,
    18.7,
    17.4,
    19.8,
    26.7,
    23.4,
    17.6,
    15.9,
    14.3,
)


def gaps(series: tuple[float, ...], start: int = 10) -> list[float]:
    # @spec SPEC-076#REQ-002 @adr ADR-050#DEC-002
    if len(series) != 17 or not all(0 <= x <= 100 for x in series):
        raise ValueError("Incomplete home work series")
    avg = sum(series[:6]) / 6
    return [max(0.0, avg - x) / 100 if i >= start else 0.0 for i, x in enumerate(series, 1)]


def workplace(
    series: tuple[float, ...], year: int, lag: int = 9, start: int = 10, strength: float = 0.5
) -> float:
    # @spec SPEC-076#REQ-002 @adr ADR-050#DEC-002
    return (
        1
        - strength
        * sum(d for i, d in enumerate(gaps(series, start)) if 2021 + (i + lag) // 12 == year)
        / 12
    )


def windows() -> list[Row]:
    # @spec SPEC-076#REQ-002 @adr ADR-050#DEC-002
    return [
        dict(
            month=f"{2021 + i // 12}-{1 + i % 12:02}",
            under7=p,
            without_under19=o,
            birth_month=f"{2021 + (i + 9) // 12}-{1 + (i + 9) % 12:02}",
            gap_pp=100 * d,
            annual_reduction=d / 24,
        )
        for i, (p, o, d) in enumerate(zip(PARENTS, OTHERS, gaps(PARENTS), strict=True))
    ]


def monthly(data: dict[tuple[str, ...], float]) -> list[Row]:
    # @spec SPEC-076#REQ-002 @adr ADR-050#DEC-002
    rows = []
    for y in range(2019, 2025):
        for m in range(1, 13):
            keys = [(s, f"{m:02}", "000000NG", str(y)) for s in "12"]
            if any(k not in data for k in keys):
                raise ValueError("Missing month")
            rows.append(dict(year=y, month=m, born=sum(data[k] for k in keys)))
    return rows


def retrieve() -> list[Row]:
    # @spec SPEC-076#REQ-002 @adr ADR-050#DEC-002
    return monthly(
        download(
            4392,
            Kon="1,2",
            Manad=",".join(f"{m:02}" for m in range(1, 13)),
            ContentsCode="000000NG",
            Tid="2019,2020,2021,2022,2023,2024",
        )
    )
