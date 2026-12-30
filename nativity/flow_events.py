"""One tick of synthetic family formation, pregnancy and life-course events."""

from heapq import heappop, heappush
from math import ceil, exp, inf, log1p
from random import Random

from .age_model import biological_age, father_age, risk, timing
from .decision_history import Opportunity
from .disturbance import adjust, exposure
from .fecundability import adjusted, score
from .flow_graph import Signals, bounded
from .flow_people import ZONES, Person, Population, Pregnancy, tick_probability
from .parity import hazard
from .spacing import eligible_offset
from .waiting_response import Waiting


def delay(annual: float, draw: float) -> float:
    """Waiting time in years under a constant hazard over the available interval."""
    # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
    if annual <= 0:
        return inf
    return 0.0 if annual >= 1 else log1p(-draw) / log1p(-annual)


class World(Population):
    # @spec SPEC-066#REQ-001 @adr ADR-040#DEC-001
    decision_trace: list[Opportunity] | None = None
    # @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
    attempt_thresholds: dict[int, float] | None = None

    def threshold(self, p: Person) -> float:
        # @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
        return self.attempt_thresholds.get(p.parity, 0.36) if self.attempt_thresholds else 0.36

    def tick(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        self.index += 1
        self.events.clear()
        for counters in self.regional.values():
            counters.clear()
        self.log.clear()
        self.rng = Random(f"{self.cfg.seed}/{self.index}/population")
        incoming = self.mobility()
        # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
        if self.cfg.waiting_response:
            self.review_waits()
        self.local_feedback()
        self.rng = Random(f"{self.cfg.seed}/{self.index}/relations")
        # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
        self.just_split.clear()
        if self.cfg.split_first:
            self.separate()
        self.match()
        self.rng = Random(f"{self.cfg.seed}/{self.index}/work")
        self.economy()
        self.preferences()
        # @spec SPEC-047#REQ-001 @adr ADR-021#DEC-001
        if self.cfg.stopping:
            for person in self.people.values():
                if (
                    18 <= self.time - person.born < (50 if person.female else 60)
                    and not person.pregnancy
                ):
                    self.review(person)
        self.rng = Random(f"{self.cfg.seed}/{self.index}/fertility")
        for p in self.people.values():
            if p.female and 18 <= self.time - p.born < 50 and p.partner and not p.pregnancy:
                self.decide(p, self.people[p.partner])
        # @spec SPEC-040#REQ-002 @adr ADR-016#DEC-001
        if self.cfg.family:
            previous = self.rng
            self.solo_treatments()
            self.rng = previous
        # @spec SPEC-045#REQ-001 @adr ADR-019#DEC-001
        if self.cfg.clock == "continuous":
            self.outcomes()
            if not self.cfg.split_first:
                self.separate()
        else:
            if not self.cfg.split_first:
                self.separate()
            self.time = self.cfg.start + self.index / self.cfg.ticks
            self.rng = Random(f"{self.cfg.seed}/{self.index}/outcome")
            for p in list(self.people.values()):
                if p.pregnancy and p.pregnancy.due <= self.index:
                    self.resolve(p, p.pregnancy)
        for _ in range(incoming):
            self.event(self.create(self.time - self.rng.randrange(18, 46)), "immigrants")
        # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
        if self.cfg.migration != "free":
            from .migration import apply

            apply(self)
        # @spec SPEC-054#REQ-001 @adr ADR-028#DEC-001
        if self.burn:
            self.burn.advance(self.index, self.cfg.warmup_limit * self.cfg.ticks, len(self.people))

    def outcomes(self) -> None:
        """Process pregnancy completions and reopen any remaining exposure in this interval."""
        # @spec SPEC-045#REQ-001 @adr ADR-019#DEC-001
        start = self.time
        end = self.cfg.start + self.index / self.cfg.ticks
        queue: list[tuple[float, int]] = []

        def enqueue(person: Person) -> None:
            # @spec SPEC-045#REQ-001 @adr ADR-019#DEC-001
            preg = person.pregnancy
            if preg and preg.end_at is not None and preg.end_at <= end + 1e-10:
                heappush(queue, (min(end, preg.end_at), person.id))

        for person in self.people.values():
            enqueue(person)
        outcomes = Random(f"{self.cfg.seed}/{self.index}/outcome")
        fertility = self.rng
        while queue:
            at, pid = heappop(queue)
            p = self.people[pid]
            assert p.pregnancy is not None
            self.time = at
            self.rng = outcomes
            self.resolve(p, p.pregnancy)
            if at >= end - 1e-10 or at - p.born >= 50:
                continue
            self.time = start
            self.rng = fertility
            if p.partner:
                self.decide(p, self.people[p.partner], at - start)
            elif self.cfg.family:
                self.solo_treatments(p, at - start)
            enqueue(p)
        self.time = end
        self.rng = outcomes

    def review(self, p: Person) -> None:
        """One choice per parity, not a fresh chance to stop every tick."""
        # @spec SPEC-047#REQ-001 @adr ADR-021#DEC-001
        rule = self.cfg.stopping
        if not rule:
            return
        if p.reviewed == p.parity:
            if p.resume_at is not None and self.time >= p.resume_at:
                p.plan, p.resume_at = "open", None
                self.event(p, "plan_resume", parity=p.parity)
            return
        p.reviewed = p.parity
        rng = Random(f"{self.cfg.seed}/plans/{p.id}/{p.parity}")
        base = rule["stop" + str(min(p.parity, 4))]
        strain = bounded(0.5 - p.available / 45000) - 0.5
        experience = p.experience - 0.5 if p.parity else 0
        delta = rule["sensitivity"] * (p.wish["G"] - p.wish["F"] + strain + experience)
        stop = bounded(base + delta) if 0 < base < 1 else base
        p.resume_at = None
        if rng.random() < stop:
            p.plan = "stop"
            if rule["reopen"]:
                p.resume_at = self.time + delay(rule["reopen"], rng.random())
        elif rng.random() < rule["pause"]:
            p.plan = "pause"
            p.resume_at = self.time + 1.0
        else:
            p.plan = "open"
        if p.plan != "open":
            p.trying = p.intention = False
        self.event(p, "plan_" + p.plan, parity=p.parity)

    def risk_seen(self, p: Person) -> float:
        # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
        return bounded(
            0.35 * min(p.splits, 1)
            + 0.35 * min(p.parental_splits, 1)
            + 0.3 * self.observed_splits[p.zone]
        )

    def solo_treatments(self, only: Person | None = None, resume: float = 0.0) -> None:
        # @spec SPEC-040#REQ-002 @adr ADR-016#DEC-001
        settings = self.cfg.family
        if not settings or not settings["solo"]:
            return
        if only is None:
            self.rng = Random(f"{self.cfg.seed}/{self.index}/treatment")
        for p in self.people.values() if only is None else [only]:
            if not p.female or p.partner or p.pregnancy or not 25 <= self.time - p.born < 43:
                continue
            # @spec SPEC-047#REQ-001 @adr ADR-021#DEC-001
            if p.plan != "open":
                continue
            # One possible cycle per tick. No automatic attribution to a later partner.
            left = max(resume, 2016.25 - self.time, p.last_birth + 0.5 - self.time)
            if left >= self.dt:
                continue
            readiness = bounded(p.drive + p.wish["F"] - p.wish["G"])
            # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
            if self.cfg.age_model:
                change, closed = timing(
                    self.cfg.age_model, self.time, self.time - p.born, True, p.perceived_shift
                )
                if closed:
                    continue
                readiness = bounded(readiness + change)
            rate = settings["solo"]
            if rate < 1:
                rate *= readiness
            at = left + delay(rate, self.rng.random())
            if at >= self.dt or (self.cfg.clock == "continuous" and self.time + at - p.born >= 43):
                continue
            route = "ivf" if self.rng.random() < settings["ivf_share"] else "iui"
            self.event(p, route + "_starts", parity=p.parity, at=self.time + at)
            if self.rng.random() < settings[route + "_success"]:
                self.conceive(p, None, route, at)

    def review_waits(self) -> None:
        # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
        settings = self.cfg.waiting_response
        assert settings
        for p in self.people.values():
            if not p.waiting or not p.waiting.due():
                continue
            q = self.people[p.partner]
            draw = Random(f"wait/{self.cfg.seed}/{self.index}/{p.id}/{q.id}").random()
            self.event(p, "wait_review", partner=q.id, parity=p.parity)
            if p.waiting.review(self.time, settings.get("pause", 0), draw):
                for person in (p, q):
                    person.trying = person.intention = False
                    person.protected = True
                self.event(p, "wait_pause", partner=q.id, parity=p.parity)

    def separate(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        settings = self.cfg.family
        unions = Random(f"{self.cfg.seed}/{self.index}/marriage")
        affected: set[tuple[int, int]] = set()
        for p in self.people.values():
            if not p.female or not p.partner:
                continue
            # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
            q = self.people[p.partner]
            risk = settings["divorce"] if settings and p.married else self.cfg.rates["split"]
            if 0 < risk < 1:
                risk *= 0.7 + 0.6 * self.place[p.zone]["U"]
            # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
            exposed = p.waiting and self.time < p.waiting.response_until
            if exposed and p.waiting and self.cfg.waiting_response:
                risk = p.waiting.risk(
                    bounded(risk), self.time, self.cfg.waiting_response.get("split", 1)
                )
                self.event(p, "wait_exposed", partner=q.id, parity=p.parity)
            if self.rng.random() < tick_probability(bounded(risk), self.cfg.ticks):
                # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
                if exposed:
                    self.event(p, "wait_split", partner=q.id, parity=p.parity)
                # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
                self.event(p, "separations", partner=p.partner, married=p.married)
                if settings:
                    self.events["divorces" if p.married else "cohab_splits"] += 1
                    affected.add((p.id, q.id))
                    p.splits += 1
                    q.splits += 1
                    self.just_split.update((p.id, q.id))
                self.disconnect(p)
            elif settings and not p.married and p.relation_since < self.time:
                if unions.random() < tick_probability(settings["marry"], self.cfg.ticks):
                    p.married = q.married = True
                    self.event(p, "marriages", partner=q.id)
        if affected:
            for child in self.people.values():
                if self.time - child.born < 18 and (child.mother, child.father) in affected:
                    child.parental_splits += 1
                    self.event(
                        child, "children_separated", mother=child.mother, father=child.father
                    )

    def match(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        for zone in ZONES:
            free = [
                p
                for p in self.people.values()
                if p.zone == zone
                and not p.partner
                and 18 <= self.time - p.born < 60
                and p.id not in self.just_split
            ]
            women = [p for p in free if p.female]
            men = [p for p in free if not p.female]
            self.rng.shuffle(men)
            self.rng.shuffle(women)
            local = self.place[zone]
            for a, b in zip(women, men, strict=False):
                if (
                    abs(a.born - b.born) > 12
                    or (a.mother and a.mother == b.mother)
                    or (a.father and a.father == b.father)
                    # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
                    or (self.cfg.ancestry and self.related(a, b))
                ):
                    continue
                self.events["meet_eligible"] += 1
                fit = 1 - abs(a.drive - b.drive)
                rate = self.cfg.rates["meet"] * (0.6 + 0.5 * local["M"] + 0.25 * fit)
                # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
                if self.cfg.family:
                    rate *= 1 - self.cfg.family["risk_match"] * max(
                        self.risk_seen(a), self.risk_seen(b)
                    )
                offset = delay(rate, self.rng.random())
                if offset < self.dt:
                    a.partner, b.partner = b.id, a.id
                    a.relation_since = b.relation_since = self.time + offset
                    blended = bool((a.parity or b.parity) and b.id not in a.coparents)
                    if self.cfg.family and blended:
                        self.events["blended_matches"] += 1
                    self.event(a, "matches", partner=b.id, at=self.time + offset, blended=blended)

    def motivation(self, p: Person, local: Signals, pressure: float) -> tuple[float, float]:
        """Two separate channels from D1–D10, with neutral missing experience."""
        # @spec SPEC-038#REQ-001 @adr ADR-015#DEC-001
        partner = self.people.get(p.partner)
        fit = 1 - abs(p.drive - partner.drive) if partner else 0.5
        exposure = local["N"]
        has_child = p.parity > 0
        p.motives = {
            "D1": (p.drive, p.birth["R"] if p.female else 0.5),
            "D2": (p.drive, p.alternatives),
            "D3": (p.drive, 0.8 if p.student else 0.4),
            "D4": (fit, 1 - fit),
            "D5": (1 - exposure, p.alternatives * exposure),
            "D6": (local["B"], pressure),
            "D7": (1 - local["N"], p.wish["A"]),
            "D8": (1 - p.wish["N"], p.wish["E"]),
            "D9": (1 - p.experience, p.experience) if has_child else (0.5, 0.5),
            "D10": (1 / p.parity, bounded(0.35 * p.parity)) if has_child else (0.5, 0.5),
        }
        pull = push = 0.5
        for key, (positive, negative) in p.motives.items():
            pull += self.cfg.motives[key] * (positive - 0.5) / 10
            push += self.cfg.motives[key] * (negative - 0.5) / 10
        return bounded(pull), bounded(push)

    def preferences(self) -> None:
        # @spec SPEC-038#REQ-001 @adr ADR-015#DEC-001
        for p in self.people.values():
            age = self.time - p.born
            if age < 18 or (age >= 60 and not p.pregnancy):
                p.trying = p.intention = False
                continue
            local = self.place[p.zone]
            city = p.zone == "city"
            reach = 0.7 if city else 0.28
            p.alternatives = reach + (1 - reach) * self.digital
            # Repeated experience changes the next decision, never the assigned trait.
            pressure = bounded(0.5 - p.available / 45000)
            pull, push = self.motivation(p, local, pressure)
            personal = {
                "A": 0.35 + 0.3 * p.drive,
                "B": 0.25 + 0.5 * local["I"],
                "C": 0.5 + 0.2 * (0.5 - p.experience),
                "D": 0.4 * pressure + 0.35 * local["T"] + 0.25 * local["D"],
                "E": 0.25 + 0.5 * local["G"],
                "F": 0.26 + 0.65 * pull - 0.08 * p.parity,
                "G": 0.08 + 0.64 * push + 0.09 * p.parity,
                "I": 0.17 + 0.28 * local["W"] + 0.24 * pressure,
                "J": 0.65 - 0.1 * p.parity,
                "K": 0.45 + 0.25 * local["B"],
                "L": local["I"],
                "M": local["N"],
                "N": 0.2 + 0.55 * local["V"],
            }
            p.wish = self.net.step("wish", p.wish, personal, self.dt)
            if p.female:
                care = {
                    "R": 0.22 + 0.35 * p.experience,
                    "U": 0.28,
                    "D": 0.3 if city else 0.7,
                    "K": 0.4,
                    "T": 0.3,
                    "V": p.experience,
                    "N": 0.32,
                }
                if p.pregnancy:
                    care["K"] = 0.85 if p.pregnancy.planned_cs else 0.35
                    care["H"] = 0.85 if p.pregnancy.home else 0.3
                p.birth = self.net.step("birth", p.birth, care, self.dt)

    def readiness(self, p: Person) -> float:
        # @spec SPEC-038#REQ-001 @adr ADR-015#DEC-001
        local = self.place[p.zone]
        wish = p.wish
        readiness = (
            0.62
            + 0.6 * wish["F"]
            - 0.42 * wish["G"]
            - 0.35 * wish["I"]
            - 0.20 * local["Q"]
            - 0.15 * p.student
            + 0.1 * bounded(self.time - p.relation_since)
        )
        if p.parity:
            readiness -= 0.16 * local["S"] + 0.1 * local["X"]
        if p.female:
            readiness -= 0.2 * p.birth["U"] + 0.12 * p.birth["N"]
        # @spec SPEC-039#REQ-002 @adr ADR-015#DEC-004
        gain = self.cfg.norm_next if p.parity else self.cfg.norm_first
        threshold = self.norm[p.zone]["S" if p.parity else "F"]
        readiness -= gain * (threshold - 0.5)
        # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
        if self.cfg.family:
            readiness -= self.cfg.family["risk_readiness"] * self.risk_seen(p)
            partner = self.people.get(p.partner)
            if partner and (p.parity or partner.parity) and partner.id not in p.coparents:
                readiness += self.cfg.family["shared_child"]
        return bounded(readiness)

    def decide(self, p: Person, q: Person, resume: float = 0.0) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        # @spec SPEC-045#REQ-001 @adr ADR-019#DEC-001
        offset = max(resume, p.relation_since - self.time, p.last_birth + 0.5 - self.time)
        limit = min(self.dt, p.born + 50 - self.time) if self.cfg.clock == "continuous" else self.dt
        if offset >= limit:
            return
        self.events["eligible"] += 1
        a, b = self.readiness(p), self.readiness(q)
        # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
        model = self.cfg.age_model
        closed = False
        age = self.time - p.born
        male_age = self.time - q.born
        if model:
            male_age = father_age(model, age, male_age)
            female_change, female_closed = timing(model, self.time, age, True, p.perceived_shift)
            male_change, male_closed = timing(model, self.time, male_age, False, q.perceived_shift)
            a, b = bounded(a + female_change), bounded(b + male_change)
            closed = female_closed or male_closed
        joint = min(a, b) if self.cfg.agreement == "both" else (a + b) / 2
        # @spec SPEC-047#REQ-001 @adr ADR-021#DEC-001
        # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
        consent = p.plan == q.plan == "open" and not closed
        # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
        if p.waiting and p.waiting.paused(self.time + offset):
            consent = False
        if not consent:
            p.trying = q.trying = False
        # @spec SPEC-066#REQ-001 @adr ADR-040#DEC-001
        opportunity = None
        if self.decision_trace is not None and not p.trying and p.parity in (1, 2):
            opportunity = Opportunity(
                p.id,
                self.time + offset,
                self.time + limit,
                q.id,
                p.plan == q.plan == "open",
                closed,
                a,
                b,
                inf,
            )
            self.decision_trace.append(opportunity)
        # @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
        p.intention = q.intention = consent and (p.trying or joint >= self.threshold(p))
        if p.intention:
            self.events["joint_intentions"] += 1
            if not p.trying:
                # @spec SPEC-049#REQ-001 @adr ADR-023#DEC-001
                rate = self.cfg.rates["attempt"] * joint
                if self.cfg.shocks:
                    factors = exposure(self.cfg.shocks, self.time, self.time - p.born, p.female)
                    rate = adjust(rate, factors.get("attempt", 1))
                # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
                rate = hazard(rate, self.cfg.parity_hazards, p.parity)
                # @spec SPEC-062#REQ-001 @adr ADR-036#DEC-001
                if self.cfg.sibling_wait_months:
                    offset = eligible_offset(
                        self.cfg.sibling_wait_months, p.parity, p.last_birth, self.time, offset
                    )
                # @spec SPEC-066#REQ-001 @adr ADR-040#DEC-001
                wait = delay(rate, self.rng.random())
                if opportunity is not None:
                    opportunity.start = self.time + offset
                    opportunity.delay = wait
                offset += wait
                if offset >= limit:
                    p.protected = q.protected = True
                    return
                p.trying = q.trying = True
                # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
                if p.waiting and p.waiting.restarting:
                    p.waiting.restarting = False
                    self.event(
                        p, "wait_restart", partner=q.id, parity=p.parity, at=self.time + offset
                    )
                self.event(p, "attempts", partner=q.id, parity=p.parity, at=self.time + offset)
                # @spec SPEC-039#REQ-002 @adr ADR-015#DEC-004
                self.events["later_attempts" if p.parity else "first_attempts"] += 1
        p.protected = q.protected = not p.trying
        route = "planned" if p.trying else "default"
        rate = self.cfg.rates["conceive" if p.trying else "default"]
        # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
        if model:
            if model["biology"]:
                limit = min(limit, p.menopause - age)
                if offset >= limit:
                    return
            rate *= biological_age(model, age, male_age)
        elif 0 < rate < 1:
            rate *= exp(-(((self.time - p.born - 27) / 13) ** 2))
        # @spec SPEC-067#REQ-001 @adr ADR-041#DEC-001
        if self.cfg.fecundability:
            rate = adjusted(rate, score(self.cfg.seed, p.id, q.id, self.cfg.fecundability))
        start = offset
        offset += delay(rate, self.rng.random())
        if offset >= limit:
            # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
            if self.cfg.waiting_response and p.trying:
                if p.waiting is None:
                    p.waiting = Waiting()
                p.waiting.add(start, limit)
            return
        self.conceive(p, q, route, offset)

    def conceive(self, p: Person, q: Person | None, route: str, offset: float) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        rates = self.cfg.rates
        draw = self.rng.random()
        result = "live"
        # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
        loss = rates["loss"]
        if self.cfg.age_model and self.cfg.age_model["biology"]:
            loss = min(1 - rates["termination"], risk(self.time + offset - p.born) * loss / 0.14)
        if draw < loss:
            result = "loss"
        elif draw < loss + rates["termination"]:
            result = "termination"
        months = 9 if result == "live" else 3
        due = self.index + ceil((offset + months / 12) * self.cfg.ticks) - 1
        planned = self.rng.random() < rates["planned_cs"] * (0.5 + p.birth["K"])
        home = not planned and self.rng.random() < rates["home"] * (0.5 + p.birth["H"])
        wants = self.rng.random() < p.birth["B"]
        # @spec SPEC-040#REQ-002 @adr ADR-016#DEC-001
        father = q.id if q else 0
        # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
        p.waiting = None
        p.pregnancy = Pregnancy(self.index, due, father, route, result, home, planned, wants)
        # @spec SPEC-045#REQ-001 @adr ADR-019#DEC-001
        if self.cfg.clock == "continuous":
            p.pregnancy.conceived_at = self.time + offset
            p.pregnancy.end_at = self.time + offset + months / 12
        p.trying = p.intention = False
        if q:
            q.trying = q.intention = False
        self.event(p, route + "_conceptions", father=father, due=due, at=self.time + offset)

    def resolve(self, p: Person, preg: Pregnancy) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        p.pregnancy = None
        if preg.result != "live":
            p.experience = bounded(p.experience + 0.12)
            self.event(p, preg.result, route=preg.route)
            return
        rates = self.cfg.rates
        transfer = preg.home and self.rng.random() < rates["transfer"] * (0.5 + p.birth["T"])
        home = preg.home and not transfer
        emergency = not (home or preg.planned_cs) and self.rng.random() < rates["emergency_cs"]
        eda = (
            not (home or preg.planned_cs)
            and preg.wants_eda
            and self.rng.random() < rates["epidural"]
        )
        mode = "planned_cs" if preg.planned_cs else "emergency_cs" if emergency else "vaginal"
        p.experience = bounded(
            0.40 * p.birth["V"]
            + 0.2 * emergency
            + 0.15 * transfer
            + 0.1 * (preg.wants_eda and not eda)
            + 0.15 * self.rng.random()
        )
        count = 2 if self.rng.random() < rates["twins"] else 1
        self.event(
            p,
            "deliveries",
            route=preg.route,
            mode=mode,
            planned_home=preg.home,
            actual_home=home,
            transfer=transfer,
            requested_eda=preg.wants_eda,
            eda=eda,
            experience=p.experience,
            children=count,
            prior=p.parity,
        )
        self.events[mode] += 1
        self.events["twins"] += count == 2
        self.events["home"] += home
        self.events["transfer"] += transfer
        self.events["eda"] += eda
        self.events["first"] += p.parity == 0
        self.events["siblings"] += count - int(p.parity == 0)
        self.events[preg.route + "_born"] += count
        # @spec SPEC-040#REQ-002 @adr ADR-016#DEC-001
        if not p.partner or (self.cfg.clock == "continuous" and p.relation_since > self.time):
            self.events["unpartnered_born"] += count
        # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
        father = self.people.get(preg.father)
        if preg.father and preg.father not in p.coparents:
            if self.cfg.family and (p.parity or (father and father.parity)):
                self.events["first_shared_deliveries"] += 1
            p.coparents.append(preg.father)
            if father:
                father.coparents.append(p.id)
        for parent in (p, father):
            if parent:
                if not parent.parity:
                    parent.first_age = self.time - parent.born
                parent.parity += count
                parent.last_birth = self.time
                # @spec SPEC-047#REQ-001 @adr ADR-021#DEC-001
                self.review(parent)
        for _ in range(count):
            child = self.create(self.time, p, preg.father)
            self.event(child, "born", mother=p.id, father=preg.father, route=preg.route)
