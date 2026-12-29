"""One tick of synthetic family formation, pregnancy and life-course events."""

from math import ceil, exp, inf, log1p
from random import Random

from .flow_graph import Signals, bounded
from .flow_people import ZONES, Person, Population, Pregnancy, tick_probability


def delay(annual: float, draw: float) -> float:
    """Waiting time in years under a constant hazard over the available interval."""
    # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
    if annual <= 0:
        return inf
    return 0.0 if annual >= 1 else log1p(-draw) / log1p(-annual)


class World(Population):
    def tick(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        self.index += 1
        self.events.clear()
        for counters in self.regional.values():
            counters.clear()
        self.log.clear()
        self.rng = Random(f"{self.cfg.seed}/{self.index}/population")
        incoming = self.mobility()
        self.local_feedback()
        self.rng = Random(f"{self.cfg.seed}/{self.index}/relations")
        if self.cfg.split_first:
            self.separate()
        self.match()
        self.rng = Random(f"{self.cfg.seed}/{self.index}/work")
        self.economy()
        self.preferences()
        self.rng = Random(f"{self.cfg.seed}/{self.index}/fertility")
        for p in self.people.values():
            if p.female and 18 <= self.time - p.born < 50 and p.partner and not p.pregnancy:
                self.decide(p, self.people[p.partner])
        if not self.cfg.split_first:
            self.separate()
        self.time = self.cfg.start + self.index / self.cfg.ticks
        self.rng = Random(f"{self.cfg.seed}/{self.index}/outcome")
        for p in list(self.people.values()):
            if p.pregnancy and p.pregnancy.due <= self.index:
                self.resolve(p, p.pregnancy)
        for _ in range(incoming):
            self.event(self.create(self.time - self.rng.randrange(18, 46)), "immigrants")

    def separate(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        for p in self.people.values():
            if not p.female or not p.partner:
                continue
            risk = self.cfg.rates["split"]
            if 0 < risk < 1:
                risk *= 0.7 + 0.6 * self.place[p.zone]["U"]
            if self.rng.random() < tick_probability(bounded(risk), self.cfg.ticks):
                self.event(p, "separations", partner=p.partner)
                self.disconnect(p)

    def match(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        for zone in ZONES:
            free = [
                p
                for p in self.people.values()
                if p.zone == zone and not p.partner and 18 <= self.time - p.born < 60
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
                ):
                    continue
                self.events["meet_eligible"] += 1
                fit = 1 - abs(a.drive - b.drive)
                rate = self.cfg.rates["meet"] * (0.6 + 0.5 * local["M"] + 0.25 * fit)
                offset = delay(rate, self.rng.random())
                if offset < self.dt:
                    a.partner, b.partner = b.id, a.id
                    a.relation_since = b.relation_since = self.time + offset
                    self.event(a, "matches", partner=b.id, at=self.time + offset)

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
        return bounded(readiness)

    def decide(self, p: Person, q: Person) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        offset = max(0.0, p.relation_since - self.time, p.last_birth + 0.5 - self.time)
        if offset >= self.dt:
            return
        self.events["eligible"] += 1
        a, b = self.readiness(p), self.readiness(q)
        joint = min(a, b) if self.cfg.agreement == "both" else (a + b) / 2
        p.intention = q.intention = p.trying or joint >= 0.36
        if p.intention:
            self.events["joint_intentions"] += 1
            if not p.trying:
                offset += delay(self.cfg.rates["attempt"] * joint, self.rng.random())
                if offset >= self.dt:
                    p.protected = q.protected = True
                    return
                p.trying = q.trying = True
                self.event(p, "attempts", partner=q.id, parity=p.parity, at=self.time + offset)
                # @spec SPEC-039#REQ-002 @adr ADR-015#DEC-004
                self.events["later_attempts" if p.parity else "first_attempts"] += 1
        p.protected = q.protected = not p.trying
        route = "planned" if p.trying else "default"
        rate = self.cfg.rates["conceive" if p.trying else "default"]
        if 0 < rate < 1:
            rate *= exp(-(((self.time - p.born - 27) / 13) ** 2))
        offset += delay(rate, self.rng.random())
        if offset >= self.dt:
            return
        self.conceive(p, q, route, offset)

    def conceive(self, p: Person, q: Person, route: str, offset: float) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        rates = self.cfg.rates
        draw = self.rng.random()
        result = "live"
        if draw < rates["loss"]:
            result = "loss"
        elif draw < rates["loss"] + rates["termination"]:
            result = "termination"
        months = 9 if result == "live" else 3
        due = self.index + ceil((offset + months / 12) * self.cfg.ticks) - 1
        planned = self.rng.random() < rates["planned_cs"] * (0.5 + p.birth["K"])
        home = not planned and self.rng.random() < rates["home"] * (0.5 + p.birth["H"])
        wants = self.rng.random() < p.birth["B"]
        p.pregnancy = Pregnancy(self.index, due, q.id, route, result, home, planned, wants)
        p.trying = q.trying = p.intention = q.intention = False
        self.event(p, route + "_conceptions", father=q.id, due=due, at=self.time + offset)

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
        for parent in (p, self.people.get(preg.father)):
            if parent:
                if not parent.parity:
                    parent.first_age = self.time - parent.born
                parent.parity += count
                parent.last_birth = self.time
        for _ in range(count):
            child = self.create(self.time, p, preg.father)
            self.event(child, "born", mother=p.id, father=preg.father, route=preg.route)
