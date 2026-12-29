# Kör om proven av samspel och generationsväxling

[Tolkning och resultat](normsamspel.md) · [Första försöket](normforsok.md)

Använd Python 3.12 och projektversion [a58fedf](https://github.com/lbsa71/nativity-simulation/tree/a58fedf). Standardbiblioteket räcker. Varje kodblock är ett separat försök. Kör från projektroten. De längre försöken använder flera processer. Antalet processer kan sänkas utan att frön eller försöksordning ändras. Ingen kod nedan ändrar simulatorkällorna. Konsolen visar summerade resultat.

I PowerShell kan man köra ett valt block utan att spara ett nytt experiment i repot. Sätt $nummer till 1, 2, 3 eller 4. Läs igenom blocket före körning.

```powershell
$nummer = 1
$text = Get-Content docs/normdiagnostik.md -Raw -Encoding utf8
$kod = ($text -split '(?m)^\x60{3}python\r?\n')[$nummer] -split '(?m)^\x60{3}'
$env:PYTHONPATH = (Get-Location).Path
$fil = Join-Path ([System.IO.Path]::GetTempPath()) ("norm-" + [guid]::NewGuid() + ".py")
Set-Content -LiteralPath $fil -Value $kod[0] -Encoding utf8
python $fil
```

## 1. Signaler utan befolkningsförändring

Ordning A, B, C, D, L, J, K, F, S. Först fyra nivåer, sedan fyra kombinationer av pilar vid A = 0,6. Övriga ingångar är neutrala.

```python
from nativity.flow_graph import Network


def steady(a=0.5, fixed=None, weights=None):
    net = Network(fixed=fixed, weights=weights)
    x = net.start("norm")
    for _ in range(400):
        x = net.step("norm", x, {"A": a, "I": 0.5}, 0.25)
    return [round(x[k], 7) for k in "ABCDLJKFS"]


for l, j in [(0.5, 0.5), (0.2, 0.5), (0.5, 0.8), (0.2, 0.8)]:
    print("fixed", l, j, steady(fixed={"norm.L": l, "norm.J": j}))
for l, j in [(0, 0), (1, 0), (0, 1), (1, 1)]:
    print("links", l, j, steady(0.6, weights={"norm.C>L": -0.5 * l, "norm.D>J": 0.3 * j}))
```

## 2. Samma par före beslutet

Kör fyra parallella normkartor med samma lokala indata på referensbanan. Bara den neutrala banan påverkar människor och händelser. Inspektionen drar inga nya slumptal. Beräkningen av försöksstart använder den faktiska väntetidsfördelningen i modellen. Utfallet räknas vid varje tillfälle med tid kvar för en ny start, även för par som ännu inte når gränsen. Första raden per grupp visar indikator för tidigare barn, antal tillfällen, antal där endera ändringen räcker och antal där båda behövs. Därefter följer medelvärden för referens, ändrat L, ändrat J, båda och samspel.

```python
from collections import Counter
from itertools import product
from nativity.flow_events import World
from nativity.flow_graph import Network
from nativity.flow_people import Config

cases = list(product(range(2), repeat=2))


class Probe(World):
    def __init__(self, seed):
        super().__init__(
            Config(
                population=300,
                years=10,
                ticks=4,
                seed=seed,
                norm_first=0.4,
                norm_next=0.4,
                fixed={"norm.L": 0.5, "norm.J": 0.5},
            )
        )
        self.nets = [
            Network(fixed={"norm.L": 0.5 - 0.3 * l, "norm.J": 0.5 + 0.3 * j}) for l, j in cases
        ]
        self.states = [{z: net.start("norm") for z in self.place} for net in self.nets]
        self.stats = Counter()

    def local_feedback(self):
        for z, old in self.place.items():
            group = [
                p for p in self.people.values() if p.zone == z and 18 <= self.time - p.born < 50
            ]
            if not group:
                continue
            drive = {"A": 1 - sum(p.parity > 0 for p in group) / len(group), "I": old["I"]}
            for net, state in zip(self.nets, self.states):
                state[z] = net.step("norm", state[z], drive, self.dt)
            for k in ("F", "S"):
                a, y, x, b = [s[z][k] for s in self.states]
                assert abs(b - x - y + a) < 1e-10
        super().local_feedback()
        assert self.norm == self.states[0]

    def decide(self, p, q):
        left = self.dt - max(0, p.relation_since - self.time, p.last_birth + 0.5 - self.time)
        if left > 0 and not p.trying:
            original = self.norm
            group = int(p.parity > 0)
            s = self.stats
            s[group] += 1
            flags = []
            for state, case in zip(self.states, cases):
                self.norm = state
                v = min(self.readiness(p), self.readiness(q))
                flags.append(v >= 0.36)
                s[group, case, "ready"] += v
                s[group, case, "above"] += int(flags[-1])
                s[group, case, "starts"] += (
                    1 - (1 - self.cfg.rates["attempt"] * v) ** left
                ) * flags[-1]
            self.norm = original
            a, y, x, b = flags
            s[group, "overlap"] += a and not x and not y
            s[group, "synergy"] += x and y and not b
        super().decide(p, q)


total = Counter()
for seed in range(71, 91):
    probe = Probe(seed)
    for _ in range(40):
        probe.tick()
    total.update(probe.stats)
for g in (0, 1):
    print(g, total[g], total[g, "overlap"], total[g, "synergy"])
    for k in ("ready", "above", "starts"):
        a, y, x, b = [total[g, c, k] / total[g] for c in cases]
        print(k, a, x, y, b, b - x - y + a)
```

## 3. Fria livsförlopp och uppföljning av mödrar

Totalt 608 scenariokörningar. Av dem går 352 i 60 år och 256 i tio år. För 32 av de 96 fröna i tioårsjämförelsen används de första tio åren ur de längre körningarna. De räknas bara en gång per skattning. Samma frö ger samma startpopulation. Efter olika händelser kan samma slumpsekvens tilldelas olika personer.

Utskriften visar medelvärden för fyra fall i ordningen referens, första ändringen, andra ändringen, båda. Dessa följs av samspel och kontrast mellan båda och referensen, vardera med två ungefärliga intervallgränser. I links är första ändringen att slå på C→L, den andra att slå på D→J. I fixed och pulse är de i stället L = 0,2 och J = 0,8. Pulse släpper alla lås inför steg 41, också i referensen. Signalernas tillstånd och tidigare födslar bevaras då. Ingen ytterligare ändring görs.

Uppdelningen split_total multiplicerar skillnaden i kvinnoår med de två fallens genomsnittliga födelsetal och skillnaden i födelsetal med deras genomsnittliga kvinnoår. Talen räknas om från per tusen. Funktionen late drar bort de första 40 åren innan talet för år 41–60 beräknas.

Kvinnor 18–49 räknas vid stegets början med en fjärdedels år var. Exponeringsmåttet är approximativt vid in- och utträde. För varje frö divideras antalet födda med dessa kvinnoår före jämförelsen. Detta är ett grovt födelsetal för åldersgruppen, känsligt för ålderssammansättning. Det är ingen summerad fruktsamhet.

```python
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from statistics import mean, stdev
from nativity.flow_events import World
from nativity.flow_people import Config


def trial(job):
    mode, seed, l, j, years, ticks = job
    fixed, weights = {}, {}
    if mode == "links":
        weights = {"norm.C>L": -0.5 * l, "norm.D>J": 0.3 * j}
    else:
        fixed = {"norm.L": 0.5 - 0.3 * l, "norm.J": 0.5 + 0.3 * j}
    w = World(
        Config(
            population=300,
            years=years,
            ticks=ticks,
            seed=seed,
            norm_first=0.4,
            norm_next=0.4,
            fixed=fixed,
            weights=weights,
        )
    )
    w.record = True
    generation = dict.fromkeys(w.people, 0)
    count, results = Counter(), {}
    for step in range(years * ticks):
        if mode == "pulse" and step == 10 * ticks:
            w.net.clamps["norm"].clear()
        count["wy"] += (
            sum(p.female and 18 <= w.time - p.born < 50 for p in w.people.values()) / ticks
        )
        w.tick()
        count.update(w.events)
        for e in w.log:
            if e["event"] == "immigrants":
                generation[e["person"]] = -1
            if e["event"] == "born":
                g = generation[e["mother"]]
                generation[e["person"]] = g + 1 if g >= 0 else -1
                count["g" + str(g)] += 1
        if w.index in (10 * ticks, 25 * ticks, 40 * ticks, 60 * ticks):
            assert count["born"] == count["first"] + count["siblings"]
            assert count["born"] == sum(
                v for k, v in count.items() if k.startswith("g") and k[1:].lstrip("-").isdigit()
            )
            assert (
                len(w.people)
                == 300 + count["born"] + count["immigrants"] - count["deaths"] - count["emigrants"]
            )
            c = count.copy()
            c["per1000"] = 1000 * c["born"] / c["wy"]
            c["g2plus"] = c["born"] - c["g0"] - c["g1"] - c["g-1"]
            results[w.index // ticks] = c
    return job, results


def split_total(data,n,year,start=71):
    d={(s,l,j):res[year] for (_,s,l,j,_,_),res in data if year in res}
    terms=[]
    for seed in range(start,start+n):
        a,b=d[seed,0,0], d[seed,1,1]
        x=(b['wy']-a['wy'])*(a['per1000']+b['per1000'])/2000
        y=(b['per1000']-a['per1000'])*(a['wy']+b['wy'])/2000
        assert abs(b['born']-a['born']-x-y)<1e-8
        terms.append((x,y))
    print(year, [round(mean(v),2) for v in zip(*terms)])


def late(data, n):
    for (_, seed, left, right, _, _), series in data:
        if seed >= 71+n:
            continue
        period = series[60].copy()
        period.subtract(series[40])
        period["per1000"] = 1000*period["born"]/period["wy"]
        series["41-60"] = period
    report(data,n,"41-60","born per1000 wy")


def batch(mode, n, years=60, ticks=4):
    return list(product([mode], range(71, 71 + n), range(2), range(2), [years], [ticks]))


def report(data, n, year, keys):
    print(n, year)
    d = {(s, l, j): res[year] for (_, s, l, j, _, _), res in data if s < 71 + n and year in res}
    assert len(d) == 4 * n
    for k in keys.split():
        rows = [
            [d[s, l, j][k] for l, j in [(0, 0), (1, 0), (0, 1), (1, 1)]] for s in range(71, 71 + n)
        ]
        interaction = [b - x - y + a for a, x, y, b in rows]
        diff = [b - a for a, x, y, b in rows]

        def summary(v):
            m, h = mean(v), 1.96 * stdev(v) / n**0.5
            return [round(x, 2) for x in (m, m - h, m + h)]

        print(k, [round(mean(v), 2) for v in zip(*rows)], summary(interaction), summary(diff))


if __name__ == "__main__":
    with ProcessPoolExecutor(6) as pool:
        for mode, n in [("fixed", 32), ("links", 32), ("pulse", 24)]:
            jobs = batch(mode, n)
            if mode == "fixed":
                jobs += [x for x in batch(mode, 96, 10) if x[1] >= 103]
            rows = list(pool.map(trial, jobs))
            print(mode)
            if mode in ("fixed", "pulse"):
                late(rows, 24)
            split_total(rows, n, 60)
            if mode == "fixed":
                report(rows, 24, 60, "born per1000")
            if mode == "fixed":
                report(rows, 5, 10, "born first siblings first_attempts")
                report(
                    rows,
                    96,
                    10,
                    "born first siblings first_attempts later_attempts default_born planned_born",
                )
            for t in (10, 25, 40, 60):
                report(rows, n, t, "born per1000 wy first siblings g0 g1 g2plus g-1")
```

## 4. Är omgivningens signal stabil?

Hela normkartan aktiv utan lås. Samma tolv frön, först ordinarie kohorter, sedan jämnt viktade födelseår 1975–2006. Varje ort och kvartal vägs med antalet kvinnor i åldern 18–49 vid stegets slut. Först anges periodens slutår räknat från start och andelen av dessa personsteg där A understiger 0,5. Sedan följer medel av A, C, D, L, J, F och S. Det är periodvärden, inte ackumulerade tal.

```python
from collections import Counter
from nativity.flow_events import World
from nativity.flow_people import Config


def observe(job):
    seed, wide = job
    cohorts = {y: 1 for y in range(1975, 2007)} if wide else Config().cohorts
    w = World(Config(cohorts=cohorts, population=300, years=60, ticks=4, seed=seed, norm_first=0.4, norm_next=0.4))
    moments = Counter()
    for i in range(240):
        w.tick()
        k = next(t for t in (5, 10, 20, 30, 40, 50, 60) if i < 4 * t)
        for z, current in w.norm.items():
            n = sum(
                p.zone == z and p.female and 18 <= w.time - p.born < 50 for p in w.people.values()
            )
            moments[k, "n"] += n
            moments[k, "below"] += n * (current["A"] < 0.5)
            for x in "ACDLJFS":
                moments[k, x] += n * current[x]
    return moments


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor

    with ProcessPoolExecutor(3) as pool:
        for wide in (False, True):
            jobs = [(s, wide) for s in range(71, 83)]
            m = sum(pool.map(observe, jobs), Counter())
            for k in (5, 10, 20, 30, 40, 50, 60):
                print(wide, k, [round(m[k, key] / m[k, "n"], 5) for key in ["below", *"ACDLJFS"]])
```
