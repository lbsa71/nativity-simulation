# Sverige vid ingången av 2024 och beslutet om nästa barn

[Öppna scenariot](../examples/sverige.json) · [Klockproven](handelseklocka.md) · [Första försöket](sverige-foersta.csv) · [Omkörningen](sverige-utfall.csv) · [Två års utfall](sverige-tva-ar.csv)

Med en svensk åldersstruktur och möjlighet att avstå från nästa barn kommer antalet födda nära rikets de två första åren. Men modellen missar riktningen mellan åren, ger för få födslar bland yngre kvinnor och för få dödsfall. Tillväxten tar fart igen. Använd scenariot för att undersöka mekanismer. Det är för tidigt för en prognos.

## Jämförelse med Sverige

Åtta frön 71–78, 10 000 personer per start, fyra uppdateringar per år och kontinuerlig graviditetstid. Alla tal nedan är per 10 000 personer **vid ingången av 2024**, också för 2025. Sveriges fasta nämnare är 10 551 707. Vi jämför antal födda barn, inklusive flerbörder, med [SCB:s födelsetal](https://www.scb.se/hitta-statistik/sverige-i-siffror/manniskorna-i-sverige/fodda-i-sverige/) och [rikets årsbalans](scb-riket-2012-2024.csv).

| Händelse | Utan beslut | Med beslut | Sverige |
|---|---:|---:|---:|
| Födda 2024 | 88,25 | 90,75 | 93,30 |
| Födda 2025 | 105,13 | 94,38 | 92,39 |
| Döda 2024 | 54,88 | 54,88 | 86,50 |
| Invandrade 2024 | 56,75 | 56,75 | 110,12 |
| Utvandrade 2024 | 43,00 | 43,00 | 81,93 |
| Förändring 2024 | +47,13 | +49,63 | +34,12 |

SCB:s förändring inkluderar en justering på −928 personer i riket. Modellen kontrollerar att alla personer kan förklaras av ingående befolkning och de fyra flödena vid varje steg.

**Vad användes för att förbättra modellen?** Första provet gav 69,25 respektive 68,88 födda 2024. Startfamiljerna hade för jämnt fördelade syskonskaror och saknade par som redan försökte. Efter att ha sett 2024 lade vi till fördelningen av hushållens barnantal och uppskattade antalet pågående försök. Ändringarna prövades tillsammans. Deras enskilda bidrag är okända. Därför är omkörningen för 2024 ett utvecklingsprov. 65,88 av födslarna i båda fallen kommer från graviditeter som redan pågick. Ändrad följd av slumptal kan också flytta enskilda födslar mellan scenarierna.

**Separat kontroll 2025.** Modellen hölls sedan fast. För varje frö och scenario subtraherades första årets födda från de två årens sammanlagda antal. Med beslut blev det 85–107 födda, i snitt 94,38 mot 97 491 i riket omräknat till 92,39. En enkel jämförelse som upprepar 2024 års verkliga 98 451 födda skulle ha gett 93,30 och därmed mindre absolut fel. Ett år och åtta frön räcker inte för att avgöra vilken modell som håller över tid. Spridningen mellan frön mäter bara slumpen inom scenariot.

### Moderns ålder vid årets slut 2024

| Ålder | Med beslut | [SCB](scb-mothers-2024.csv) |
|---|---:|---:|
| Till och med 19 | 0,13 | 0,30 |
| 20–24 | 3,88 | 5,51 |
| 25–29 | 16,25 | 21,03 |
| 30–34 | 36,38 | 38,53 |
| 35–39 | 25,75 | 22,13 |
| 40–44 | 7,50 | 5,25 |
| 45+ | 0,88 | 0,56 |

Åldersfilen omfattar 98 447 födda med känd ålder. Fyra med okänd ålder ingår i rikstotalen. För få födda i åldern 25–29 kompenseras delvis av för många från 35 år. Jämför framöver förstabarn per barnlös kvinna och syskon per kvinna med rätt tidigare barnantal. Ålderstotalerna identifierar inte vilken övergång som är fel.

## Hur den svenska starten skapas

[Underlag](../nativity/se2024.csv) · [Hämtning](../nativity/swedish_tables.py) · [Fördelning till personer](../nativity/sweden.py) · [SPEC-046](../specs/SPEC-046.md) · [ADR-020](../adrs/ADR-020.md)

1. [SCB:s hushållsställning](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101S/HushallT07/) den 31 december 2023 ger antal för två kön och ettårsåldrar 0 till 100+. Systematiskt urval ger önskad storlek. Hushållsroller lottas inom grupperna. Gifte och sambor matchas var för sig efter ålder, med slumpvariation och högst 15 års skillnad. Matchningen omfattar hittills bara olikkönade par. Överskott kan bli utan partner.
2. [SCB:s fördelning av antal barn](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101S/HushallT04kon/) ger vägledning för 1, 2 eller 3+ i hushåll där yngsta barnet är under 25 år. Vi använder 25-åringarnas fördelning även för yngre vuxna. Hushållsbarn kan vara vuxna. Fördelningen är därför ett mjukt mål för länkning av minderåriga. Föräldern ska ha varit minst 16 år, syskon ges minst 1,25 års mellanrum vid start. Det utesluter redan födda tvillingar som syskonpar i länkningen. Nya tvillingfödslar är möjliga. Barn vid start visas i Livslopp utan att räknas som nya födslar.
3. Tidigare barn som nu är vuxna uppskattas med [födda efter moderns ålder](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101H/FoddaK/) 1968–2023 och [kvinnlig folkmängd](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101A/BefolkningR1860N/) 1967–2023. Summera födelsetal längs årskullen, låna 1968 för tidigare år och anta två års åldersskillnad för män. En antagen andel på 15 procent får noll i fördelningen av äldre barn. Dessa barn bidrar bara till historik och barnantal. Vi saknar fullständiga släktträd, ombildade familjer och observerade individuella samband mellan ekonomi, bostadsort och familj.
4. Pågående graviditeter uppskattas från 2023 års födelsetal per ålder, antagen graviditetslängd, förluster, avbrytanden och tvillingandel. Försök uppskattas separat som inflöde gånger förväntad väntetid vid konstant takt och fördelas bland tillgängliga par. Pågående försök har redan startat och får inget nytt beslut vid starten. Det här är antaganden om hur läget byggts upp. Startmodulen läser aldrig 2024 års utfall.

I snitt innehöll starten 2 062,4 minderåriga, 2 986 personer i gifta par och 1 485,3 i sambopar. Motsvarande skalade SCB-tal är 2 062,4, 3 035,0 och 1 530,1. Varje minderårig fick minst en föräldralänk i dessa prov. Det finns ingen sådan garanti i små urval. I snitt pågick 71,5 graviditeter och 162,3 par försökte redan.

## Ett individuellt beslut om nästa barn

[Regler och inställningar](../nativity/flow_people.py) · [Händelser](../nativity/flow_events.py) · [SPEC-047](../specs/SPEC-047.md) · [ADR-021](../adrs/ADR-021.md)

Utelämna `stopping` för jämförelsen utan beslut. Med `"stopping": {}` får vardera personen vid ett nytt barnantal välja att vara öppen, vänta eller avstå. Planen följer personen även efter ett uppbrott. Båda måste vara öppna för planerade gemensamma försök. Paus och stopp gäller också ensamståendes behandling. Ett beslut raderar varken önskan eller en pågående graviditet. Ett barn kan fortfarande bli till utan föregående försök.

Alla värden i följande tabell är **oprövade scenarioantaganden**. De kan ändras var för sig i samma objekt.

| Inställning | Antaget värde | Tillämpning |
|---|---:|---|
| stop0, stop1, stop2, stop3, stop4 | 0,04 / 0,12 / 0,46 / 0,64 / 0,70 | Grundsannolikhet per person vid 0, 1, 2, 3 respektive minst 4 barn |
| sensitivity | 0,25 | Vikt för skillnaden G−F i önskan, ekonomisk press och tidigare erfarenhet |
| pause | 0,15 | Ett års paus bland dem som inte avstår |
| reopen | 0,015 | Årlig sannolikhet för omprövning av stopp, omräknad till väntetid |

Beslut dras en gång per barnantal. Återgång kontrolleras vid stegens gränser. I Livslopp syns händelser för öppenhet, paus, stopp och omprövning. En person kan stå för flera beslut.

### Tjugo år med samma start i varje par av körningar

1 500 personer per start, åtta frön, 2024–2043. Antal avser medelvärden per körning.

| Mått | Utan beslut | Med beslut |
|---|---:|---:|
| Födda | 655,0 | 483,5 |
| Första barnet | 262,1 | 225,0 |
| Andra barnet | 193,8 | 163,4 |
| Tredje eller senare | 199,1 | 95,1 |
| Födda utan registrerat försök via modellens standardväg | 8,4 | 34,6 |
| Tid mellan förlossningar i månader | 43,5 | 45,4 |
| Slutbefolkning | 1 989,3 | 1 816,4 |

I samtliga åtta par föddes färre barn, mellan 137 och 193 färre. Minskningen var 26,2 procent i medel. Tredje och senare barn stod för 104 av 171,5 färre födda, cirka 61 procent. Intervallen är genomsnitt av körningarnas medianer och omfattar bara mellanrum med båda förlossningarna observerade. Urvalet ändras när fler slutar.

**Motprov.** Fler som avstår innebär mer tid utan försök och därmed fler födslar via standardvägen. Pröva preventivmedel och graviditeter utan planerat försök separat innan skillnaden tolkas kausalt. Utfallet jämför hela beslutspaketet inklusive paus och omprövning. Varken det svenska beslutets storlek eller individernas slutliga barnantal är därmed fastställt.

## Kör och följ en individ

Kör från projektroten i Pythonmiljön. Välj lediga filnamn. De incheckade tabellerna räcker för alla körningar. För att uppdatera dem separat från SCB kan man köra `python -m nativity.swedish_tables`.

```powershell
python -m nativity.flow --config examples/sverige.json --sqlite outputs/Sverige-2024b.sqlite --output outputs/Sverige-2024b.json
python -m nativity.livslopp outputs/Sverige-2024b.sqlite --open
python -m nativity.sweden_check outputs/sverige.csv --workers 6
```

Det lokala exemplet med 10 000 personer och frö 71 finns redan skapat. Kör bara andra raden för att öppna det igen. Följ exempelvis **4157 Mikael Jansson** genom ett befintligt barn, födslar 2028 och 2030, paus, återgång, stopp och skilsmässa. **4393** omprövar sitt stopp 2035. I denna enskilda körning föds 97 barn 2024, 107 år 2025 och 203 år 2031. Slutbefolkningen är 12 242 efter 3 362 födda, 1 595 döda, 1 341 invandrade och 866 utvandrade. Tillväxten behöver fortfarande förklaras.

För att återskapa andra årets jämförelse från samma start kan man köra följande i Python.

```python
from nativity.sweden_check import trial
from statistics import mean

for case in ("base", "choice"):
    births = []
    for seed in range(71, 79):
        first = trial((10000, 1, seed, case))
        both = trial((10000, 2, seed, case))
        births.append(both["born"] - first["born"])
    print(case, min(births), mean(births), max(births))
```

Nästa kontroll bör hålla dödlighet och migration till observerade flöden i ett separat återspelningsprov, och sedan mäta om uppgången kvarstår när de första graviditeterna klingat av. Jämför tid till försök, första barn och syskon med ålders- och barnantalsspecifika riskgrupper innan någon av de nya sannolikheterna används som svenskt huvudantagande.
