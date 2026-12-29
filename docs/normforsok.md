# När påverkar förklaringsbördan försöken?

**Uppföljning.** [Ett större prov med 96 frön och en separat 60-årskörning](normsamspel.md) ändrar tolkningen av siffrorna nedan. Med fler frön ger kombinationen en tydligare nedgång än varje ändring för sig. Den ligger nära summan av effekterna. De ursprungliga fem fröna behålls för jämförelsen.

[Normkarta](normer.md) · [Dagspress](dagspress.md) · [Inställningar](flodesmodell.md) · [SPEC-039](../specs/SPEC-039.md)

**Försökets fråga.** Räcker lägre tryck att få barn och högre krav på att motivera föräldraskap för att förstärka varandra i modellen? I det här syntetiska exemplet föll antalet födda i båda fallen. Tillsammans gav de ungefär samma antal födda som var för sig. Vi fick inget stöd för extra förstärkning i detta prov.

## Från norm till försök

Varje ort har egna signaler. A närmar sig andelen personer 18–49 år utan registrerade barn, även den som längtar, försöker eller väntar ett första barn. I närmar sig föregående värde på ortens förväntade materiella standard. Vid tom grupp ligger kartan kvar. Ja och nej till barn kan båda ge social belöning, via P respektive R. L är kravet att förklara frånvaro av barn. J gäller att motivera att skaffa barn. T är pressen att ge barn syskon och gäller här alla som redan har barn. Det är en förenkling.

I [beslutssteget](../nativity/flow_events.py) dras norm_first × (F − 0,5) från beredskapen för den som saknar barn. För en förälder används norm_next × (S − 0,5). Bådas egen paritet används, också vid ombildade par. Efter begränsning till 0–1 gäller ordinarie gemensam beslutsregel. En pågående försöksperiod avbryts inte. Inga direkta ändringar görs i längtan, motvilja eller graviditetsrisker. Efterföljande livshändelser kan ändå påverka önskan och sammansättningen av grupperna.

Båda reglagen är **0 som standard**. Den nya kartan räknas då ut utan att ändra förloppet. Använd 0–1 i JSON. Exempel på ett påslaget scenario där positivt språk inte ökar kraven på föräldrar.

```json
{"norm_first": 0.4, "norm_next": 0.4, "weights": {"norm.D>J": 0}}
```

## Medel per körning

Tio år från 2024, 300 startpersoner, kohorter 1992, 1996 och 2000 i proportion 1:2:1, kvartalssteg, fem frön per rad. Alla börjar utan barn. Den höga initiala exponeringen är konstruerad. I alla aktiva försök är båda reglagen 0,4. Värdena prövar mekanismer och kommer inte från pressen eller ESS.

| Scenario | Starter 0→1 | Starter efter barn | Första barn | Syskon | Födda |
| --- | ---: | ---: | ---: | ---: | ---: |
| Av, tidigare förlopp | 191,6 | 162,0 | 129,2 | 83,6 | 212,8 |
| På, hela kartan | 190,4 | 153,6 | 127,4 | 77,8 | 205,2 |
| På, utan språkets utgående pilar | 188,6 | 154,2 | 128,2 | 80,2 | 208,4 |
| På, utan G→H från umgänge | 190,6 | 159,4 | 127,4 | 77,8 | 205,2 |
| L och J låsta vid 0,5 | 188,4 | 156,8 | 129,6 | 79,4 | 209,0 |
| Bara L sänkt till 0,2 | 191,4 | 143,8 | 124,6 | 69,0 | 193,6 |
| Bara J höjt till 0,8 | 192,2 | 141,8 | 126,8 | 64,8 | 191,6 |
| L 0,2 och J 0,8 | 183,6 | 141,8 | 123,8 | 68,0 | 191,8 |
| Båda plus syskontryck T 0,8 | 182,4 | 147,2 | 125,4 | 71,6 | 197,0 |
| Båda plus belöning P 0,8 | 189,2 | 154,0 | 126,6 | 73,4 | 200,0 |

Starter räknas per ny försöksperiod efter kvinnans tidigare barnantal. Omstarter kan ingå. Födda inkluderar också graviditeter utan föregående försök. Tvilling nummer två räknas som syskon. Det här är antal under observationstiden. De ger varken avslutad fertilitet eller risk per berättigat par.

* **Samspel.** Skillnaden mot additivt utfall är 191,8 − 193,6 − 191,6 + 209,0 = +15,6 födda. Extra förstärkning av en nedgång hade gett ett negativt tal. Motsvarande skillnad för starter 0→1 är −11,6. Tidpunkt, omstarter, syskon och vilka som blir kvar i riskgruppen kan ge olika riktning för olika utfall.
* **Slump och motexempel.** Hela kartan jämfört med av gav −10, −15, −10, +4 och −7 födda för frön 71–75. Ett frö gav alltså fler. Utan G→H blev medelantalet födda oförändrat men de enskilda körningarna ändrades. Samma start och frö innebär inte identiska slumpdrag för varje individ när händelser och urval ändras.
* **Fortsatt prövning.** Skilj tid till första försök från återstart, jämför fler frön, längre uppföljning och hushåll med barn redan från start. Låt framtida observationer av upplevda krav pröva L, J och T separat. Provet avgör inte om språkbruk orsakar födelsetal i Sverige.

## Reproduktion från projektroten

```python
from nativity.flow import Config, run
cases = {
    "off": {},
    "on": {},
    "neutral": {"fixed": {"norm.L": 0.5, "norm.J": 0.5}},
    "less": {"fixed": {"norm.L": 0.2, "norm.J": 0.5}},
    "more": {"fixed": {"norm.L": 0.5, "norm.J": 0.8}},
    "both": {"fixed": {"norm.L": 0.2, "norm.J": 0.8}},
    "sibling": {"fixed": {"norm.L": 0.2, "norm.J": 0.8, "norm.T": 0.8}},
    "reward": {"fixed": {"norm.L": 0.2, "norm.J": 0.8, "norm.P": 0.8}},
    "no_language": {"weights": {"norm.D>B": 0, "norm.D>R": 0, "norm.D>J": 0}},
    "no_activities": {"weights": {"norm.G>H": 0}},
}
for name, changes in cases.items():
    gain = 0 if name == "off" else 0.4
    rows = []
    for seed in range(71, 76):
        cfg = Config(population=300, years=10, ticks=4, seed=seed,
                     norm_first=gain, norm_next=gain, **changes)
        t = run(cfg)["totals"]
        assert t["attempts"] == t["first_attempts"] + t["later_attempts"]
        rows.append([t[k] for k in ("first_attempts", "later_attempts", "first", "siblings", "born")])
    print(name, [sum(x)/len(rows) for x in zip(*rows)], [r[-1] for r in rows], flush=True)
```
