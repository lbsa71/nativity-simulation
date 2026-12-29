# Varför växer befolkningen och varför spelar tidssteget roll?

[Försökskod](../nativity/diagnostics.py) · [Alla 48 körningar](tidssteg-44.csv) · [Krav](../specs/SPEC-044.md) · [Beslut](../adrs/ADR-018.md) · [Kapacitetsprov](livslopp.md)

**Det finns två problem.** Den unga startgruppen och höga sannolikheten för fortsatta födslar ger stark tillväxt även i en sluten befolkning. Att avsluta varje graviditet först vid stegets slut gör samtidigt att årssteg bromsar upprepade födslar. Därmed kan ett grovt tidssteg dölja en för hög fruktsamhet.

Det här är diagnoser av den syntetiska modellen. Sveriges faktiska befolkningsutveckling är en separat [återspelning](historisk-aterspelning.md). Parametrarna har inte kalibrerats om.

## Först balansräkningen

Tre arkiv från kapacitetsprovet med 1 000 startpersoner, frö 71 och 90 år har följande flöden. Varje barn räknas en gång, inklusive vid flerbörd. Samma startkohorter är 24, 28 och 32 år, i proportionerna 1, 2 och 1.

| Steg | Födda | Döda | Invandrade | Utvandrade | Slut |
|---|---:|---:|---:|---:|---:|
| År | 6 344 | 1 524 | 1 843 | 1 136 | 6 527 |
| Kvartal | 7 505 | 1 455 | 1 955 | 1 450 | 7 555 |
| Månad | 7 647 | 1 522 | 2 055 | 1 365 | 7 815 |

Skillnaden månad minus år är +1 288 invånare. Den består av +1 303 födda, två färre döda och 17 lägre nettomigration. Befolkningsbokföringen går ihop. I kvartalsfallet stod födelseöverskottet för 6 050 av ökningen på 6 555 personer. Indirekta effekter av invandring på framtida födslar ingår då i födelseöverskottet.

### Vilka får många barn?

De 493 kvinnorna vid start fick tillsammans 1 130 barn i kvartalsfallet. De saknar tidigare rekonstruerade födslar. De som föds under körningen går i stället in i modellen som barn och kan senare exponeras under hela perioden 18–49 år.

För att minska högercensur jämför vi kvinnor födda i simuleringen till och med årskull 2063 som var kvar minst till 50 års ålder. Personer som lämnade tidigare ingår inte. Urvalen skiljer sig därför mellan körningarna.

| Steg | Kvinnor | Barn per kvinna | Utan barn | Minst 3 barn | Minst 4 barn |
|---|---:|---:|---:|---:|---:|
| År | 800 | 3,17 | 7 | 589 | 299 |
| Kvartal | 847 | 3,41 | 12 | 643 | 413 |
| Månad | 800 | 3,52 | 7 | 641 | 415 |

Här kan man se en viktig förenkling i [decide och readiness](../nativity/flow_events.py). Ett par som ligger över tröskeln 0,36 kan börja försöka igen efter födsel och sex månaders paus. Barnantal dämpar beredskapen men det finns inget separat beslut att familjen är färdig. När försöket väl har börjat ligger det normalt kvar till graviditet, upplösning av paret eller åldersgräns. I kvartalsarkivet kom 2 515 av 2 567 barn i ordning tre eller högre efter registrerade försök. Vägen utan föregående försök gav 52. I samma körning föddes totalt nio barn genom behandling utan partner.

För en svensk storleksjämförelse, se [SCB:s kohortkurvor i Sveriges framtida befolkning 2024–2070](https://www.scb.se/contentassets/548afb898d0a46419ec6f01189811cc2/be0401_2024i70_br_be51br2401.pdf#page=51). Dessa skiljer mellan observerade årskullar och framtidsantaganden. En validering behöver matcha ålder, födelseår, migrationsurval och tidigare barn. Vår tabell är ingen sådan validering.

## Motprov med sex frön

Kör från projektroten med Python 3.12 och en ledig utdatafil.

```powershell
python -m nativity.diagnostics outputs/growth44.csv --workers 6
```

Varje fall följer 160 personer vid start, frö 71–76, från 2024 under 90 år med familjetillägget aktivt. Samma frö ger gemensam start i tidsjämförelsen men de följande slumpdragen kan tillfalla olika personer. Varje steg stämmer av totalbefolkningen. Första, andra och högre ordning summerar till födda. Följande tabeller visar aritmetiska medel över sex körningar.

| Kvartalsfall | Födda | Därav tredje eller senare | Döda | Slut |
|---|---:|---:|---:|---:|
| Grundfall | 1 121,8 | 384,5 | 234,5 | 1 143,2 |
| Utan in- eller utvandring | 1 062,7 | 399,5 | 232,3 | 990,3 |
| Sluten, jämn ålder 0–79 år vid start | 447,5 | 170,7 | 171,5 | 436,0 |
| Sluten, inga nya graviditeter efter två barn | 395,5 | 2,5 | 205,3 | 350,2 |

- **Startåldrar.** Den slutna jämnåldersblandningen ger 4 225 kvinnoår i ålder 18–49 mot 9 656 med den unga starten. Båda har noll ingående barn per vuxen. Ett jämnt åldersurval ger varken svenska hushåll eller korrekta tidigare födslar. Det visar vilken roll åldersfördelningen kan spela.
- **Fortsatta födslar.** Spärren efter två barn minskade slutbefolkningen i alla sex fröpar, med 498–813 personer mot det slutna grundfallet. Tvillingar efter ett första barn kan fortfarande ge tre. Det är ett extremt mekanismprov, ingen föreslagen regel. Åtgärden stoppar befruktningar och kan lämna försök aktiva.
- **Migration.** Utan migration var slutbefolkningen 2–271 personer lägre i de sex jämförelserna. Effekten omfattar senare barn, nya par och ändrade slumptal. Effekterna i tabellen överlappar och ska inte summeras.

## Tidsfelet

Väntetiden till befruktning kan vara en bråkdel av ett steg. Vid befruktning väljer [conceive](../nativity/flow_events.py) nio månader till födsel eller tre till ett annat utfall. Tidpunkten avrundas därefter **uppåt** till nästa steggräns. Personen är fortfarande gravid fram till dess. Vid födsel börjar även barnets ålder och den följande pausen vid den avrundade tidpunkten. Ett utfall i februari kan därmed belasta större delen av året. Att årliga sannolikheter omräknas till stegrisker löser inte det problemet.

I två motprov flyttas enbart förfallosteget för samtliga graviditetsutfall till slutet av kalenderåret. Övriga mekanismer körs fortfarande varje kvartal respektive månad. Extra tid är genomsnittlig fördröjning från önskad till schemalagd upplösning över alla befruktningar i varje körning, även när observationen upphör dessförinnan.

| Beräkning | Extra månader | Födda | Första | Andra | Tredje och fler | Slut |
|---|---:|---:|---:|---:|---:|---:|
| År | 6,07 | 909,2 | 362,0 | 274,0 | 273,2 | 940,5 |
| Kvartal | 1,48 | 1 121,8 | 417,2 | 320,2 | 384,5 | 1 143,2 |
| Månad | 0,50 | 1 172,2 | 431,8 | 330,8 | 409,5 | 1 205,2 |
| Kvartal med årsavrundning | 6,05 | 904,7 | 356,3 | 271,0 | 277,3 | 930,0 |
| Månad med årsavrundning | 6,04 | 921,2 | 365,0 | 274,0 | 282,2 | 943,3 |

Med månadssteg blev populationen 195–354 personer större än med årssteg i alla sex jämförelser. När vi införde årsavrundning i månadsmodellen minskade den med 153–334 personer. Skillnaden i medel mot årsmodellen sjönk från 264,7 till 2,8. Det återstod stora skillnader per frö, −125 till +201. Kvartal mot månad gav också ett motexempel där kvartalsfallet slutade 60 personer högre. Medelvärdenas närhet bevisar inte att modellerna i övrigt är likvärdiga.

Effekten växer med generationerna. Skillnaden i födda mellan månad och år var 263,0 barn i snitt. Endast 8,0 av skillnaden var barn till startgruppens kvinnor. 177,2 var barn i tredje eller senare födelseled från en startperson eller invandrare, räknat längs mödernet. Antalet kvinnoår 18–49 steg från 9 521 till 11 090. Fler födda och tidigare födslar ger fler möjliga föräldrar och mer tid för nästa kull inom observationsfönstret.

### Kontroll med exakt samma väntetider

I ett separat räkneprov används identiska väntetider för 10 000 fasta par. Varje födsel följs av sex månaders paus. Vi antar enbart för detta prov årlig sannolikhet 0,4 att börja försöka och 0,75 att bli gravid när försöken pågår. Alla graviditeter ger ett barn. Inga andra processer ingår. Med 20 års uppföljning blev genomsnittet 4,364 födslar med årssteg, 4,723 med kvartal, 4,810 med månad, 4,846 med 52 steg och 4,857 med kontinuerlig tid. Skillnaden finns alltså även utan nya slumpdrag vid ändrat tidssteg.

```python
from random import Random
from nativity.diagnostics import birth_clock
from nativity.flow_events import delay

rng = Random(71)
paths = [[delay(.4, rng.random()) + delay(.75, rng.random()) for _ in range(20)]
         for _ in range(10_000)]
for steps in (1, 4, 12, 52, 0):
    print(steps, sum(sum(t <= 20 for t in birth_clock(w, steps)) for w in paths) / len(paths))
```

## Vad som behöver ändras och prövas

1. Behåll de ursprungliga körningarna. Skilj rapportfrekvens från intern händelsetid. Spara exakt tid för befruktning, utfall och nästa möjliga försök. Pröva även parbildning, uppbrott och utträde inom samma intervall. Att bara flytta ett datum i visningen frigör ingen tid.
2. Jämför samma händelseförlopp vid års-, kvartals- och månadsrapportering. Kontrollera tid till nästa försök, födelseintervall och ålder vid första barn. Undersök återstående stegberoende i partnerurval, åldersgränser, graviditetsförlust, ekonomi och rundor för solobehandling.
3. Bygg en svensk startbefolkning med åldrar, ingående relationer, tidigare barn och graviditeter. Pröva sannolikhet att fortsätta, göra paus eller avsluta försök separat vid 0, 1, 2 och fler barn. Jämför mot oberoende svenska ålders- och paritetstal, slutligt barnantal och överlevnad. Kalibrera först när tidsfelet är hanterat.

I resultatfilen är base grundfall, round årsavrundning, closed sluten population, spread jämn startålder utan migration och stop_two spärren i sluten population. gen1 avser barn till startkvinnor eller invandrade kvinnor, gen2 deras barnbarn via döttrar och gen3 alla senare led via döttrar. start_births är delmängden födda till kvinnor i startgruppen. woman_years mäts vid början av steget. Intervallen ovan är observerad variation, inga konfidensintervall.
