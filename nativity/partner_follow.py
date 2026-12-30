"""Link attempts to the two participants, including exits and new partners."""

from collections import Counter, defaultdict
from math import inf

from .progression import EXITS

# @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
type Event = tuple[float, int, int, str]
type Timeline = list[tuple[float, int, str]]
type Groups = dict[tuple[int, str], Counter[str]]


def index(events: list[Event]) -> dict[int, Timeline]:
    # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
    histories: dict[int, Timeline] = defaultdict(list)
    for at, p, q, k in sorted(events, key=lambda e: e[0]):
        histories[p].append((at, q, k))
        if q and k != "prior":
            histories[q].append((at, p, k))
    return histories


def first(events: Timeline, kind: str, partner: int | None = None) -> float:
    # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
    return next((t for t, q, k in events if k == kind and (partner is None or q == partner)), inf)


def next_match(
    events: Timeline, ex: int, split: float, origin: float
) -> tuple[bool, bool, bool, bool]:
    # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
    rematched = any(split < t <= origin + 6 and q != ex and k == "matches" for t, q, k in events)
    start = next(
        ((t, q) for t, q, k in events if split < t <= origin + 6 and k == "attempts" and q != ex),
        None,
    )
    if start is None:
        return rematched, False, False, False
    at, new = start
    later = [e for e in events if at <= e[0] <= at + 2 and e[1] == new]
    conceived = next((t for t, _, k in later if k.endswith("_conceptions")), inf)
    birth = any(k == "born" and t >= conceived for t, _, k in later)
    return rematched, True, conceived < inf, birth


def former(events: list[Event], *, opening_parents: set[int] | None = None) -> Counter[str]:
    # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
    histories = index(events)
    counts: Counter[str] = Counter()
    seen = set()
    parents = set(opening_parents or ())
    for origin, p, q, kind in sorted(events, key=lambda e: e[0]):
        # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
        if kind == "born":
            parents.update((p, q))
        if opening_parents is not None and (p in parents or q in parents):
            continue
        if not (kind == "attempts" and 2012 <= origin < 2017) or (p, q) in seen:
            continue
        seen.add((p, q))
        counts["n"] += 1
        a, b = ([e for e in histories[pid] if origin <= e[0] <= origin + 8] for pid in (p, q))
        split = first(a, "separations", q)
        exit_at = min((t for t, _, k in a + b if k in EXITS), default=inf)
        conceived = next((t for t, j, k in a if j == q and k.endswith("_conceptions")), inf)
        if min(conceived, split, exit_at) <= origin + 1:
            if conceived <= min(split, exit_at):
                counts["pregnant_first"] += 1
            elif split < exit_at:
                counts["split_first"] += 1
            else:
                counts["exit_first"] += 1
            continue
        counts["failed"] += 1
        if split == inf or exit_at < split:
            counts["stay" if exit_at == inf else "exit"] += 1
            if exit_at == inf and first(a, "born", q) < inf:
                counts["stay_birth"] += 1
            continue
        counts["separated"] += 1
        counts["split_by6"] += int(split <= origin + 6)
        counts["exit_after_split"] += int(exit_at < inf)
        counts["reunion"] += int(any(t > split and j == q and k == "matches" for t, j, k in a))
        counts["original_birth"] += int(first(a, "born", q) < inf)
        left = next_match(a, q, split, origin)
        right = next_match(b, p, split, origin)
        for label, x, y in zip(
            ("match", "attempt", "pregnancy", "birth"), left, right, strict=True
        ):
            counts["both_" + label] += int(x and y)
            counts["either_" + label] += int(x or y)
        if left[3] and right[3] and first(a, "born", q) == inf:
            counts["both_birth_no_shared"] += 1
    return counts


def progression(events: list[Event]) -> Groups:
    # @spec SPEC-067#REQ-003 @adr ADR-041#DEC-003
    groups: Groups = defaultdict(Counter)
    mothers = {p for _, p, _, k in events if k == "born"}
    histories = index(events)
    for p in mothers:
        stream = histories[p]
        prior = 0
        for i, (at, father, k) in enumerate(stream):
            if k == "prior":
                prior = father
            if k != "born":
                continue
            prior += 1
            if prior > 2 or not 2012 <= at < 2017:
                continue
            if i + 1 < len(stream) and stream[i + 1][0] == at and stream[i + 1][2] == "born":
                continue
            start = inf
            label = "no_start"
            partner = 0
            for t, q, event in stream[i + 1 :]:
                if t > at + 5:
                    break
                if event == "attempts":
                    start, partner = t, q
                    label = "unknown" if not father else "same" if q == father else "different"
                    break
                if event in EXITS:
                    label = "exit"
                    break
                if event.endswith("_starts") or event.endswith("_conceptions"):
                    label = "other_first"
                    break
            c = groups[prior, label]
            c["n"] += 1
            if start == inf:
                continue
            after = [e for e in stream[i + 1 :] if start <= e[0] <= start + 2]
            conception = next(
                (t for t, q, event in after if q == partner and event.endswith("_conceptions")), inf
            )
            for m in (6, 12, 24):
                c[f"preg{m}"] += int(conception <= start + m / 12)
            c["birth24"] += int(
                any(t >= conception and q == partner and event == "born" for t, q, event in after)
            )
            c["split24"] += int(first(after, "separations", partner) < inf)
            c["exit24"] += int(any(event in EXITS for _, _, event in after))
    return groups
