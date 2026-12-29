# Historisk kalibrering av Nativity

[Livsloppsscenario](../examples/historik.json) · [Förhandsval för individmodellen](../adrs/ADR-024.md) · [Riksproven](../adrs/ADR-025.md) · [Åldersprovet](../adrs/ADR-026.md) · [Felgränser](kalibrering.md)

**Använd observerad in- och utvandring som två givna flöden när vi undersöker barnafödandet i ett känt historiskt förlopp.** Behåll en prognoskörning där båda flödena måste uppskattas och ett motprov med konstant migrationsprofil. På så sätt går det att skilja fel i den externa utvecklingen från fel i hushållens beteende. I den nya tolvåriga körningen är födelserna för många även när migrationen är given. En nära träff under ett år räcker inte.

## Hur långt bakåt håller underlaget?

| Tidigaste data | Möjlig användning och begränsning |
|---|---|
| 1749 | [SCB:s riksserie](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101G/BefUtvKon1749/) innehåller folkmängd, födda och döda. Årsrisker med känd öppningsstock kan beräknas från 1750. Efter tio träningsår är 1760 första möjliga testår. |
| 1851 och 1875 | Rapporterad utvandring finns från 1851 och invandring från 1875. Först 1885 har vi tio föregående år med båda bruttoflödena. Äldre utvandring är underskattad enligt SCB. Tomma celler förblir okända. |
| 1860 | [Ålder och kön](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101A/BefolkningR1860N/) medger en årlig jämförelse från 1861. De första årens ålderssummor behöver särskild försiktighet. Se [avvikelser i 18 äldre år samt 2025](chocker.md). |
| 1966 | [Tidigare återspelning](historisk-aterspelning.md) har separata bruttoflöden efter kön och ålder från 1966. För 1966–1967 finns källor i tryck. Behåll registeröverföringarna separat. Från 1974 är registerunderlaget mer jämförbart i den tidigare kontrollen. |
| 1968 | [Födda efter moderns ålder](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101H/FoddaK/) ger möjlighet att kontrollera åldersmönstret. Antalet kvinnor med ett visst tidigare barnantal behöver andra källor. |
| 2011 | [Hushållsställning](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101S/HushallT07/) och [barnantal i hushåll](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101S/HushallT04kon/) finns samtidigt. Första jämförbara starten med den nuvarande hushållsgeneratorn är 1 januari 2012. |

Filerna [riket](../nativity/annual.csv), [hushåll](../nativity/se2012.csv) och [migration](../nativity/migration.csv) kan återskapas med [uttagsprogrammet](../nativity/history_inputs.py). SCB anger att dödstalen i flera krigsperioder har reviderats. Vi använder rikstotalen. År 2025 har ett nytt röjandeskydd. Skillnader i bokföring får inte automatiskt tolkas som migration eller som okända födslar.

## Individprovet 2012–2023

[Kalibrering](train50.csv) · [Fryst kontroll](test50.csv) · [Kompletterande motprov](pool50.csv) · [Körprogram](../nativity/history.py)

Starten är ett urval på 5 000 av 9 482 855 invånare vid årsskiftet 2011/2012. Åldrar, kön och hushållsmarginaler kommer från 2011. För tidigare barn, graviditeter och pågående försök används födelser till och med 2011. Åldern vid födelseårets slut förskjuts ett år. Samma antaganden om familjeband som i [2024 års start](sverigestart.md) gäller. Övriga mekanismer, bland annat sysselsättning, boende, digitalisering och besluten om nästa barn, är fortfarande scenarier. Det finns ingen fullständig historisk rekonstruktion av dem.

Basrisken för död är 0,002053, beräknad från dödsfall 2011 och modellens åldersvikter på öppningsbefolkningen. Den fria modellens årliga sannolikheter för migration är 0,012493 in och 0,005452 ut från 2012–2015 års summerade flöden delade med summan av årens öppningsbefolkningar. Vi behöll den ursprungliga formen på åldersrisken för död.

### Låsning och kontroll

Under 2012–2015 prövades tre nivåer för takten att börja försöka, åtta frön 301–308 per nivå och given migration. Årsmedelfelet för antal födda blev 23,99 vid 0,18, 14,40 vid 0,36 och 10,88 vid 0,78. **0,78 valdes före jämförelsen**, samma nivå som originalet, vid sökintervallets kant. Det är ingen skattning av hur stor andel av svenskarna som försöker. Nivån samverkar med bland annat bådas beredskap.

Därefter kördes 16 nya frön 401–416 per variant genom hela perioden med kvartalssteg och kontinuerlig graviditetstid. Ingen omstart eller korrigering av befolkningen vid kontrollårens början. De två fyraårsperioderna hålls utanför kalibreringen men följer samma livsförlopp och är statistiskt beroende. Historiska utfall har delvis varit kända i projektet. Detta är retrospektiva kontroller, inte en blind framtidsprognos. För varje frö bildas ett periodmedel innan spridningen mellan frön beräknas.

| Årligt medel per 5 000 startpersoner | Sverige | Fri modell | Given migration | Två standardfel, given |
|---|---:|---:|---:|---:|
| Födda 2016–2019 | 61,06 | 101,22 | 95,47 | 2,31 |
| Födda 2020–2023 | 56,96 | 103,08 | 94,55 | 1,72 |
| Döda 2016–2019 | 47,97 | 55,48 | 56,98 | 1,75 |
| Döda 2020–2023 | 49,98 | 58,13 | 60,91 | 2,24 |

Både födda och döda underkänns i båda perioderna med båda metoderna. Redan felet minus två standardfel är större än 5 procent för födda och 10 procent för döda. Att bara upprepa antalet födda 2015 ger medelabsolutfel 0,58 och 3,61 mot 34,41 och 37,59 med given migration. År 2023 slutar den fria modellen på i snitt 5 873 personer, modellen med given migration på 5 754 och Sveriges skalade utfall på 5 564. Registerjusteringar är inte tillagda.

**En ledtråd till felet.** Med given migration kommer i snitt 52,0 första barn och 43,5 senare barn per år 2016–2019. Under 2020–2023 skiftar det till 39,5 respektive 55,0. I den senare perioden föds nästan lika många syskon i modellen som det föds barn totalt i verkligheten. Den starka första vågen av förstabarn kan skapa en andra våg av syskon. Pröva den kedjan med barnlösa som riskgrupp, tid till försök och tid mellan födslar. Vi saknar fortfarande ett oberoende facit för hur mycket av felet som hör till respektive övergång.

### Givna flöden och kontroll av migrationsantagandet

[SCB:s ålders- och könsfördelade flyttningar](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101J/Flyttningar97/) summerar exakt till båda rikstalen alla tolv år. [Koden](../nativity/migration.py) använder bara de två utrikes bruttoflödena. Modellen får aldrig nästkommande folkmängd som mål för justering.

- **given** skalar varje års antal in och ut separat med samma urvalsandel som vid start. Avrunda en gång per riktning och år. Fördela över stegen med kumulativ avrundning. Åldrar vid årets slut och kön samplas från årets publicerade fördelning. Säsongsmönstret är antaget. Vid utflyttning prioriteras samma kön och närmaste ålder. Två av 5 200 utflyttningar behövde en ersättningscell i kontrollkörningarna. Nyfödda kan flytta ut tidigast nästa steg. För utrikes migration spärras dubbla externa störningar. De givna flödena är indata.
- **free** använder modellens egna flöden och de frysta sannolikheterna. Den gamla modellen tar bara in personer i åldern 18–45. Antal, ålder, kön och tidpunkt ändras samtidigt jämfört med given migration. I andra kontrollperioden blir invandringen 72,56 mot 48,79 i Sverige. Det överskrider felgränsen.
- **pooled** är ett tillägg efter inspektion av de två första körningarna. Fram till och med 2015 är alla årsresultat identiska med given migration för samma frö. Från 2016 används den genomsnittliga ålders- och könsfördelade volymen 2012–2015 med exakt samma fördelningsmetod som i given. Det ger 63 in och 28 ut varje år. Denna kontroll isolerar variationen i årens volym och sammansättning tillsammans. Den skattar ingen ren kausal effekt.

Med givna flöden jämfört med den upprepade profilen föds **1,20 fler** per år 2016–2019 och **5,00 fler** 2020–2023. Två standardfel för de parade skillnaderna är 1,44 respektive 2,72. Det första utfallet är oklart även inom modellen. Vid den senare jämförelsen är skillnaden betydligt mindre än födelsefelet på 37,59. Även tidigare inflyttningar påverkar vilka som senare bildar familj. Båda varianterna saknar ännu fullständiga inflyttande hushåll, tidigare barn för invandrare, migrationsorsak, vistelsetid och återvandring kopplad till rätt person. De här bristerna kan påverka resultatet.

**För framtidsscenarier** bör en separat indatafil ange låg, central och hög årlig bruttoinvandring samt bruttoutvandring efter ålder och kön. Ta även med sammanhängande förlopp som en kort våg följd av återvandring. Byt samma indatafil i alla familjescenarier vid en jämförelse. Nästa förbättring är att fördela ankomster på familjer och modellera avresa med hänsyn till vistelsetid, under en gemensam årsram. Dessa framtidsbanor är ett förslag och har inte använts som svenska observationer.

## Långt prov med verkliga samhällshändelser

[Alla årsrader](backtest.csv) · [Beräkning](../nativity/backtest.py) · [SCB:s historiska översikt](https://www.scb.se/hitta-statistik/artiklar/2017/sveriges-folkmangd-fran-1749-och-fram-till-idag/)

För att kunna gå längre tillbaka används en enkel riksmodell. I varje block beräknas varje flödes intensitet från tio föregående års summor och öppningsbefolkningar. Kontrollperioden startar en gång från observerad folkmängd. Därefter räknas den fram med födda minus döda plus invandrade minus utvandrade. Före full täckning hålls öppningsexponeringen konstant och inget befolkningsutfall skattas. Kontrollårens flöden ingår inte i de tio träningsblocken. Tidsfönstren valdes bland annat för att fånga kända kriser och är inte ett slumpurval av alla år.

| Kontrollår | Fel födda, fri | Fel födda, upprepa senaste år | Fel döda, fri | Slutfel personer, fri | Slutfel personer, given migration |
|---|---:|---:|---:|---:|---:|
| 1770–1774 | 12,49 % | 8,51 % | 25,27 % | — | — |
| 1806–1810 | 6,47 % | 5,41 % | 21,62 % | — | — |
| 1866–1870 | 11,97 % | 9,47 % | 4,47 % | — | — |
| 1885–1889 | 3,40 % | 1,89 % | 10,18 % | 38 994 | 15 102 |
| 1916–1920 | 14,94 % | 5,22 % | 8,73 % | 46 050 | 99 147 |
| 1941–1945 | 23,81 % | 21,42 % | 8,40 % | 192 983 | 176 467 |
| 1966–1970 | 5,91 % | 6,87 % | 3,37 % | 44 635 | 21 587 |
| 1986–1990 | 13,84 % | 11,88 % | 2,29 % | 156 973 | 65 103 |
| 2001–2005 | 7,80 % | 7,47 % | 3,43 % | 15 447 | 23 108 |
| 2016–2025 | 11,88 % | 6,01 % | 6,87 % | 119 852 | 37 713 |

Procenttalen är summan av absoluta årsfel delad med summan av observerade utfall. Slutfel är absolut differens i antal personer. I en separat teknisk kontroll med första möjliga åren, träning 1750–1759 och kontroll 1760–1769, blev felet för födda 1,45 procent och döda 7,24 procent. Denna period används som träning i huvudprovets första block och är därför inte ett elfte oberoende prov. Den stora förändringen redan under nästa decennium talar emot att överföra en träff till en hel epok.

### När brister modellen?

- Under missväxt och sjukdom 1773 dog 105 139 mot beräknade 55 926. Under krig, tyfus och dysenteri 1809 dog 96 532 mot 60 741. År 1887 under Amerikautvandringen registrerades 50 786 utflyttningar mot modellens 25 806. [SCB:s historik](https://www.scb.se/hitta-statistik/artiklar/2017/sveriges-folkmangd-fran-1749-och-fram-till-idag/).
- Under spanska sjukan 1918 dog 104 591 mot 82 588. Under krigsårens uppgång 1945 föddes 135 373 mot 93 505. Med observerade döda och migration som givna flöden är födelsefelet 1941–1945 fortfarande 23,64 procent. Uppgången kan inte återges av den fasta födelseintensiteten.
- [År 2016 var Syrien vanligaste födelselandet bland invandrade](https://www.scb.se/hitta-statistik/artiklar/2017/Syrien-vanligaste-fodelselandet-bland-invandrade-2016/). Riksmodellen beräknade 112 815 invandrade mot 163 005. Under [pandemiåret 2020](https://www.scb.se/pressmeddelande/invandringen-minskade-med-over-en-fjardedel-2020/) blev förhållandet det omvända, 116 718 mot 82 518. I individprovet förs de verkliga flödena in respektive år. Historiktexterna ändrar inte andra sannolikheter.
- Givna migrationstal minskar slutfel i fem av sju perioder. Under 1916–1920 och 2001–2005 blir slutfelet större. En missad utvandring kan tidigare ha dolt ett födelsefel. Kontrollera alltid bruttoflöden, födda och döda separat. Kolumnen residual i årsfilen är observerad förändring minus de observerade nettoflödena. Den är aldrig en extra migrationsterm.

Detta är historiska jämförelser. Ett års hela dödstal är inte detsamma som antalet döda av en viss orsak. I varianten given_deaths tillförs alla observerade dödsfall tillsammans med migration för att pröva återstående fel. Vi har inte skattat en särskild effekt av krig, epidemi eller politiskt beslut på barnönskan.

## Räcker kvinnornas åldersstruktur?

[63 kompletterande årsprov](exposure.csv) · [Program](../nativity/exposure.py)

Med tidigare års observerade antal kvinnor 15–44 som nämnare prövas ett gemensamt födelsetal för hela gruppen. Detta är en grov exponeringsvariabel. Vi räknar alla födda, även med mödrar utanför intervallet. Varje femårsprov från 1871–1875 till 2021–2025 föregås av en egen tioårsperiod. Till skillnad från den sammanhängande prognosen får detta prov observerad åldersstruktur inför varje år. Det prövar inte förmågan att själv skapa strukturen.

Bara två av elva femårsprov klarar både fem procents fel och en förbättring mot att upprepa senaste årets antal födda. Det är 1871–1875 med 1,59 procent och 1886–1890 med 2,16 procent. Det första har kända summeringsavvikelser, och i det andra är försprånget bara 0,07 procentenheter. Under 1931–1935 blir felet 27,95 procent. Med samma träningsår som individprovet ger jämförelsen 1,72 procent 2016–2019 och 11,06 procent 2020–2023 mot 0,95 respektive 6,33 för upprepning. Dessa tillägg gjordes efter huvudprovet och överlappar dess kalenderår.

## Reproduktion och nästa kontroll

Kör från projektroten. Använd lediga sökvägar för nya körningar. Det fjärde kommandot läser redan arkiverade resultat. För en separat uppdatering från SCB finns `python -m nativity.history_inputs` och `python -m nativity.pyramid`.

```powershell
python -m nativity.history outputs/train50.csv --workers 10
python -m nativity.history outputs/train50.csv --test outputs/test50.csv --workers 10
python -m nativity.history outputs/train50.csv --test outputs/pool50.csv --pooled --workers 10
python -m nativity.history docs/train50.csv --test docs/test50.csv --report
python -m nativity.backtest
python -m nativity.exposure
python -m nativity.flow --config examples/historik.json --stride 1 --sqlite outputs/historik50.sqlite --output outputs/historik50.json
python -m nativity.livslopp outputs/historik50.sqlite --open
```

Riksproven skriver outputs/backtest.csv och outputs/exposure.csv. Den tidigaste extrakontrollen kan återskapas i Python med `project(source(),1760,1769,"free")` från nativity.backtest. I den sparade SQLite-körningen med frö 401 stämmer alla fyra bruttoflöden varje år mot motsvarande kontrollrad. Ålderspyramidens avstånd från Sverige går från 0,27 till 5,41 procent.

**Nästa test** bör mäta åldersspecifik överlevnad, första barn bland barnlösa och syskon bland föräldrar med rätt tidigare barnantal. Reservera nya utfall eller geografier före nästa justering. Behåll kontrollresultaten även när en modell förkastas. Varken valet av en ny svensk fertilitetsparameter eller en prognos för framtida invandring har godkänts här.
