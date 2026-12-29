# Föräldrar och mor- och farföräldrar redan från start

[Scenario](../examples/slakt.json) · [Kopplingen mellan årskullar](../nativity/ancestry.py) · [Parade körningar](ancestry53.csv) · [SPEC-053](../specs/SPEC-053.md) · [ADR-027](../adrs/ADR-027.md)

Vid den gamla starten hade vuxna inga länkar till sina föräldrar. Samtidigt fanns tidigare vuxna barn med i äldre personers beräknade barnantal. Den nya starten förbinder generationerna inom befintlig befolkning. Alla relationer är syntetiska. Vi vet aldrig vilka verkliga personer som är släkt.

## Prova i Livslopp

Välj början av 2012. Sök på **#4342 Gustav Eriksson**. Välj hans mor Helen (#2461) och därefter hennes mor Karin (#583). Gå tillbaka till Helen och flytta tiden till 2024. Då visas att Karin avled i modellen under 2021. Vid ingången av 2012 syns inte den framtida händelsen. Både föräldrar och barn går att öppna från familjeraden.

```powershell
python -m nativity.flow --config examples/slakt.json --stride 1 --sqlite outputs/slakt53.sqlite --output outputs/slakt53.json
python -m nativity.livslopp outputs/slakt53.sqlite --open
python -m nativity.ancestry_check
```

Den lokala körningen finns redan. Andra raden räcker för att öppna den på nytt. Använd lediga sökvägar för nya arkiv. Det sista kommandot skriver outputs/ancestry53.csv och jämför med [det frysta historiska provet](test50.csv).

Nya svenska starter med SE2012 och SE2024 använder släktlänkning när `ancestry` utelämnas. Sätt `"ancestry": false` för den tidigare metoden. De äldre exemplen historik.json, sverige.json och chocker.json samt deras jämförelseprogram väljer den uttryckligen så att tidigare resultat går att upprepa. I [slakt.json](../examples/slakt.json) är den nya metoden aktiv. Redan sparade databaser ändras inte. För syntetiska starter med enbart unga årskullar saknas normalt föräldragenerationen. Senare invandrare saknar fortfarande bakåtlänkad familj.

## Observerat, uppskattat och okänt

- [SCB:s årliga livslängdstabell](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101I/LivslangdEttariga/) ger dödsrisker per år, ålder och kön från 1960. [Födda efter moderns ålder](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101H/FoddaK/) används för att dra en tänkbar ålder för modern vid barnets födelse, 16–48 år. Fadern antas vara två år äldre i utgångsfördelningen. Kör `python -m nativity.ancestry_tables` för att återskapa [tabellen](../nativity/parents.csv).
- För år före 1968 lånas 1968 års fördelning av mödrars ålder. För år före 1960 lånas 1960 års dödsrisker. Överlevnaden är produkten av de årsvisa överlevnadssannolikheterna längs en tänkt förälders årskull, från barnets födelse fram till starten. Inga efterföljande år används. Det är en approximation, särskilt vid höga åldrar. Samma antagna föräldraålder används för överlevnadsdragningen även om bästa matchning avviker med några år.
- Om en simulerad förälder inte överlever anges det som ett antagande före start. Inget dödsår uppfinns. Saknas en risk eller möjlig match anges orsaken som okänd. Det kan exempelvis röra sig om en släkting utanför landet, ett otillräckligt urval eller ett felaktigt skattat barnantal. Inget av dessa fall räknas som ett dödsfall eller en flytt i körningen. Efter starten kan en länkad förälder avlida eller utvandra. Händelsen visas först när den inträffat. [SCB:s dokumentation av Flergenerationsregistret](https://www.scb.se/contentassets/02c23ecbf8194d10a94ba77963a87ff3/be0102_star_2024.pdf) belyser täckningsproblem även i verkliga register.
- Minderårigas föräldralänkar behålls. En förälder får högst så många länkade barn som det redan uppskattade antalet. Åldersgapet är minst 16 år, högst sex år från den dragna målåldern och under 49 år för mor respektive 65 år för far. Syskon med en gemensam länkad förälder har minst 1,25 års mellanrum vid start. Det utesluter historiska tvillingpar. En möjlig partner till modern får företräde. För ett befintligt par med gemensamma barn antas relationen ha börjat senast vid första gemensamma barnets födelse. Separation och återförening före starten återskapas inte.
- Vuxna barn behåller sina hushåll. Startbefolkning, åldrar, antal tidigare barn, minderårigas kopplingar, pågående försök och graviditeter är oförändrade. Nya länkar påverkar släktbaserad namngivning, kända gemensamma barn och vilka som kan bilda nya par. Vid parbildning utesluts direkt släktskap och gemensamma anor inom två led även när en förälder senare lämnat befolkningen. Det tillkommer inga automatiska bidrag, möten, omsorgstimmar eller effekter på barnönskan.

## Täckning vid start

5 000 personer per år, frö 401, fyra steg per år, kontinuerlig graviditetstid och opening_shift 1. Siffrorna beskriver modellens länkar. De mäter inte den verkliga andelen som har en förälder i livet.

| Ålder | 2012 med minst en föräldralänk | 2024 med minst en föräldralänk |
|---|---:|---:|
| 0–17 | 1 012 / 1 012 | 1 031 / 1 031 |
| 18–29 | 611 / 793 | 536 / 699 |
| 30–44 | 869 / 979 | 903 / 1 019 |
| 45–59 | 713 / 960 | 738 / 942 |
| 60–74 | 209 / 832 | 228 / 780 |
| 75+ | 2 / 424 | 3 / 529 |
| Vuxna sammanlagt | 2 404 / 3 988 | 2 408 / 3 969 |
| Vuxna med båda | 1 551 | 1 517 |
| Minderåriga med minst en mor- eller farförälder | 965 | 996 |

**Kvarstående skevhet.** De yngsta vuxna har färre länkar än 30–44-åringarna trots högre beräknad överlevnad. Vi blandar nu ordningen inom knappt 16 år för att dämpa effekten av att äldre väljer först. Skillnaden kvarstår. Resultatet begränsas av de befintliga barnantalen och av vilka som går att matcha. Matchningen söker lokalt och är ingen global optimering. Det går därför inte att härleda verklig tillgång till hjälp från dessa andelar. Nästa prövning bör använda oberoende skattningar av vuxna barns och föräldrars åldrar, boendeavstånd och kontakt samt jämföra med en längre simulerad förhistoria.

## Påverkan på födda

[16 frön 401–416](../nativity/ancestry_check.py), samma givna in- och utvandring och samma startvillkor som i [historiska provet](historisk-kalibrering.md). Årsmedel per 5 000 startpersoner. Två standardfel beräknas på de parade skillnaderna mellan körningarna. Ingen omkalibrering.

| Period | Tidigare | Med länkar | Skillnad | Två standardfel | Sverige |
|---|---:|---:|---:|---:|---:|
| 2012–2015, kalibrering | 63,52 | 65,09 | +1,58 | 1,32 | 60,18 |
| 2016–2019, kontroll | 95,47 | 94,88 | −0,59 | 2,21 | 61,06 |
| 2020–2023, kontroll | 94,55 | 93,70 | −0,84 | 2,32 | 56,96 |

Ingendera kontrollperioden visar en tydlig förändring med dessa regler. Den stora överskattningen kvarstår. Ändrad följd av slumptal kan påverka enskilda par av körningar. Resultatet säger inget säkert om hur närhet, praktisk hjälp, föräldrars normer eller omsorgsbehov påverkar barnafödandet i Sverige. De mekanismerna återstår att pröva.
