# När slutar startvillkoren spela roll?

[Uppföljning med 32 nya par och dubblerad startpopulation](kvarstaende-effekt.md) prövar specifikt hur en tillfällig skillnad i barnönskan påverkar senare födelsetal och folkmängd.

**Efter 120 år kan vi i det här provet jämföra andelen barn och andelen äldre. För folkmängden finns ingen godkänd uppvärmningstid inom 240 år.** För födelsetalen är precisionen otillräcklig. Det går alltså inte att använda sista startpersonens död som ett generellt klartecken.

[112 körningar, 896 perioder](convergence55.csv) · [504 parade jämförelser](konvergens-utfall.csv)

## Samma antal vid start, olika många efterkommande

Alla startpersoner dog inom 100,25–113 år beroende på körning, i genomsnitt efter 108,01 år. År 120 var första gemensamma periodgräns efter sista dödsfallet. Då var medianpersonen i tredje ledet på mödernet i samtliga körningar. År 240 var motsvarande led sju.

| Start | Medelålder vid start | År 0 | År 30 | År 120 | År 240 | Födda per 1 000 personår under år 210–240 |
|---|---:|---:|---:|---:|---:|---:|
| Svensk referens | 41,9 | 500 | 569 | 715 | 913 | 12,81 |
| Fler 18–34-åringar | 37,4 | 500 | 693 | 965 | 1 333 | 13,09 |
| Fler 65+ | 51,9 | 500 | 419 | 441 | 519 | 11,94 |
| Stark längtan, svagt undvikande | 41,9 | 500 | 581 | 748 | 954 | 13,00 |
| Svag längtan, starkt undvikande | 41,9 | 500 | 545 | 607 | 784 | 12,84 |
| 600 000 kr per vuxen | 41,9 | 500 | 570 | 675 | 851 | 12,77 |
| 0 kr per vuxen | 41,9 | 500 | 568 | 704 | 920 | 12,98 |

Folkmängderna är avrundade medelvärden över 16 körningar per start. Varje kolumn med år anger invånare vid den tidpunkten.

**Barnönskan illustrerar hur en tidig skillnad kan leva kvar.** Under de första 30 åren föddes i genomsnitt 223 respektive 185 barn i de två ytterligheterna. Under de sista 30 åren låg födelsetalen nära varandra, men det föddes fortfarande 359 respektive 292 barn. Fler invånare kan ge fler födda även vid samma födelsetal. Skillnaden i folkmängd vid år 240 var i genomsnitt 170 personer och positiv för 13 av 16 frön. Den parade relativa skillnaden var 19,14 ± 8,59 %. Det krävs ingen nedärvd preferens för att en tidig skillnad ska kunna bestå på det sättet. Provet avgör inte hur mycket varje mekanism bidrar.

**Åldersfördelningen gav störst utslag.** Den yngre starten gav större slutbefolkning för alla 16 frön. Den parade skillnaden i folkmängd var 87,72 ± 8,23 %. Samtidigt skilde det bara 1,59 ± 0,67 procentenheter i andel barn och −1,53 ± 0,86 i andel äldre under sista perioden.

**Sparandet ger ingen säker riktning.** Skillnaden i slutbefolkning för högre jämfört med lägre startkapital var −8,42 ± 9,55 %. Intervallet omfattar noll. Det här provet ger inget stöd för att tolka minustecknet som en påvisad effekt av högre sparande.

## Vilka mått klarar alla starter?

Varje cell anger hur många av nio jämförelser som klarade gränsen. För folkmängden används värdet vid periodens slut. Övriga mått avser hela perioden.

| Mått | År 120–150 | 150–180 | 180–210 | 210–240 | Tydligt utanför sista perioden | Osäkra sista perioden |
|---|---:|---:|---:|---:|---:|---:|
| Under 18 år | 9 | 9 | 9 | 9 | 0 | 0 |
| 65 år och äldre | 9 | 9 | 9 | 9 | 0 | 0 |
| Med partner, 18–49 år | 7 | 9 | 8 | 8 | 0 | 1 |
| Födda per personår | 4 | 3 | 4 | 2 | 0 | 7 |
| Första födslar per barnlöst kvinnoår | 1 | 5 | 3 | 2 | 0 | 7 |
| Döda per personår | 9 | 8 | 9 | 8 | 0 | 1 |
| Folkmängd | 0 | 0 | 0 | 0 | 4 | 5 |

De breda åldersandelarna klarade gränserna redan före år 120. Den tiden får inte tillgodoräknas enligt protokollet. Hela ålderspyramiden har inte prövats. För födda och första födslar var sju jämförelser vardera osäkra under sista perioden. Exempelvis låg skillnaden i födelsetal mellan stark och svag längtan på +1,35 ± 3,75 %. Intervallet sträcker sig strax över gränsen +5 %. Att förlänga en sådan serie ger inte automatiskt bättre precision för en enskild 30-årsperiod.

## Rekommendation för fortsatta körningar

Behåll den explicita uppvärmningsflaggan och dödsvillkoret. Redovisa sedan stabilitet för varje utfall. År 120 är en användbar gräns för de två åldersandelarna i just denna slutna panel. Ändra ingen generell standardtid utifrån den. En annan startstorlek eller migration kräver ett eget prov.

Nästa kontroll för födelsetalen bör öka antalet oberoende frön och populationsstorleken med samma toleranser och nya frön. För totalbefolkningen bör vi förankra ålder, kön och antal i observerade svenska startbestånd och jämföra efterföljande tillväxt per invånare parallellt med antalet. Att skriva om befolkningen till samma antal efter uppvärmningen skulle dölja den skillnad vi just mätt. Inget av dessa syntetiska stressprov validerar Sveriges framtida utveckling.

## Så genomfördes provet

[Protokoll](../adrs/ADR-029.md) · [Krav](../specs/SPEC-055.md) · [Simulering](../nativity/convergence.py) · [Utvärdering](../nativity/convergence_report.py) · [Uppvärmningsflaggan](uppvarmning.md)

Varje försök börjar med 500 personer. För varje slumpfrö 501–516 körde vi sju starter. Den första utgår från modellens svenska profil 2024. De andra ändrar en sak vid starten.

| Start | Ändring |
|---|---|
| `base` | Svensk referens, med uppskattade familjeband |
| `young` och `old` | Tredubblad urvalsvikt för 18–34 år respektive 65+. Samma villkorade vikter för hushållsroller inom ålder och kön. |
| `poor` och `rich` | Varje vuxen har 0 respektive 600 000 kr i likvida besparingar. |
| `low` och `high` | Vuxnas längtan F och undvikande G sätts till 0,05 och 0,95 respektive 0,95 och 0,05. |

Längtan och undvikande uppdateras redan under första kvartalet. Individens fasta drivkraft, pågående försök och graviditeter skrivs inte om i det provet. Det testar en övergående skillnad i två komponenter av barnönskan. Ändrad åldersstruktur påverkar också hur många som kan bilda par och få barn. Varje ytterlighet jämförs med referensen och med sin motsats. Samma frö ger besläktade slumptal, men personerna kan snabbt få olika liv.

Vi använder kvartalssteg, kontinuerlig graviditetstid, familjebildning och beslut om att sluta få barn. Ingen passerar landsgränsen. År noll motsvarar starten 2024. Alla får samma 240 år även om uppvärmningen tar olika lång tid. Varje startperson tillhör led noll oavsett kända föräldrar. Ett barn som föds under försöket får moderns led plus ett. Vi tar medianen bland dem som finns kvar vid varje periodslut. Ett släktled kan vara både kortare och längre än 30 år.

### När är en skillnad tillräckligt liten?

| Mått | Gräns åt varje håll |
|---|---:|
| Födda per 1 000 personår och folkmängd vid periodens slut | 5 % |
| Första födslar per 1 000 barnlösa kvinnoår i ålder 18–49 och döda per 1 000 personår | 10 % |
| Andel under 18, andel 65+ och andel med partner bland 18–49-åringar | 3 procentenheter |

Exponering och andelar räknas vid kvartalens början och vägs med persontid. En första tvillingförlossning ger en första födsel och två födda. Förstagångsmåttet använder modellens samtliga första förlossningar och en approximativ riskpopulation. Åldersgränser kan passeras före förlossningen.

För varje frö är den relativa skillnaden `200 × (A − B) / (A + B)`. Andelar subtraheras direkt i procentenheter. Tabellen med jämförelser innehåller båda nivåernas medelvärden, medelvärdet av de parade skillnaderna och två standardfel över de 16 fröna. Därför kan man inte alltid återskapa skillnaden från enbart de två medelnivåerna.

- **Inom** betyder att hela intervallet medelvärde ± två standardfel ligger inom gränserna.
- **Utanför** betyder att hela intervallet ligger bortom en av gränserna.
- **Osäkert** betyder att intervallet överlappar en gräns. Saknade mått kan aldrig godkännas.

För ett mått krävs att samtliga nio jämförelser ligger inom gränserna i minst två hela 30-årsperioder i följd fram till provets slut. Endast perioder som börjar när alla startpersoner i samtliga körningar redan är borta får räknas. Årtalet avser början av den första godkända perioden och kan fastställas först i efterhand. Det är ett känslighetsprov med förvalda praktiska gränser. Två standardfel beskriver variationen mellan slumpfrön och ger ingen gemensam säkerhetsnivå för alla jämförelser eller garanti för svensk träffsäkerhet.

## Kör om

Från projektroten med Python 3.12 och nya filnamn kan du först kontrollera den sparade panelen på några sekunder och sedan köra hela försöket från början. Antalet processer kan sänkas.

```powershell
New-Item -ItemType Directory -Force outputs
python -m nativity.convergence_report docs/convergence55.csv outputs/kontroll55.csv
python -m nativity.convergence outputs/panel55.csv --workers 6
python -m nativity.convergence_report outputs/panel55.csv outputs/nytt55.csv
```

I rådata är `elapsed` förflutna år vid periodens slut, `exit_tick` antalet kvartal till sista startpersonens död och `depth` medianled. I utvärderingen visar `eligible` om perioden får räknas. `pass`, `miss`, `uncertain` och `missing` beskriver en enda jämförelse. `None` i kommandots slutsummering betyder att provet inte kunde fastställa någon godkänd start för måttet.
