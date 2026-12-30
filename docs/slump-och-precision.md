# Kan slumpen förklara felen i Sveriges befolkningsmodell?

[Uppföljning med syskon, dödlighet och SCB:s justeringsposter](syskon-och-dodlighet.md) redovisar vad som ändras när dessa mekanismer prövas var för sig.

**Huvudmodellen förkastas i det historiska provet 2016–2024.** Ingen av 1 000 simulerade utvecklingar avvek lika mycket från modellens typiska utveckling som Sverige gjorde. Monte Carlo-värdet blir 1/1 001 ≈ 0,001. Även födda för sig och döda för sig ger samma resultat. Alla fyra modellvarianter missar det föreslagna precisionsmålet.

![Ackumulerat prognosfel](fel71.svg)

Den [tidigare träffen på 52 av 54 år](vandpunkter.md) mätte hur ofta årsvärden låg inom praktiska gränser när svenska födelse- och dödstal fördes in med ett års fördröjning. Här låter vi varje simulering fortsätta med sina egna utfall efter 2015. Skillnaden visar hur mycket det betyder att löpande få nya observationer. Period, slump och gränser skiljer sig också mellan proven.

## Två krav för att gå vidare

1. **Statistisk förenlighet.** Skulle Sverige kunna vara en av modellens möjliga utvecklingar, givet startbefolkning, migration och angivna scenarier? Förkasta vid p ≤ 0,05 i ett gemensamt prov av hela perioden. Ett högre p-värde ger ingen sannolikhet för att modellen är sann.
2. **Praktisk träffsäkerhet.** Följ det genomsnittliga förloppet över 1 000 körningar. Varje årsslut måste klara samtliga gränser. Jag valde följande provisoriska arbetsgränser innan Sveriges prov kördes. De är öppna för beslut. De tidigare felmarginalerna finns kvar för jämförelse.

| Mått | Gräns | Största fel för födda | Största fel för döda |
|---|---:|---:|---:|
| Årets fel i procent av årets utfall | 2 % | 19,25 % (2023) | 14,40 % (2024) |
| Ackumulerat nettofel i procent av hittills observerat antal | 1 % | 11,07 % | 5,74 % |
| Summan av årsfel utan tecken i procent av hittills observerat antal | 1,5 % | 11,26 % | 5,82 % |

Folkmängdens maxfel blev **0,313 %** mot gränsen 0,25 %. Avståndet mellan ålderspyramiderna blev som mest **0,989 procentenheter** mot 0,25. Avståndet är halva summan av absoluta skillnader i befolkningsandel per kön och ettårsålder, med 95+ samlat. [Alla gränser, värsta år och andelen enskilda körningar som klarade dem](accuracy71.csv) · [Årlig och ackumulerad avvikelse](annual71.csv).

För födda spräcks nettogränsen redan 2017, då överskottet är 3 387 av 232 841 födda. För döda sker det 2016. Att gränserna gäller även vid första årsslutet gör första årets nettokrav strängare än årsgränsen. Årsgränsen fångar sedan enskilda stora missar som kan döljas när nämnaren växer.

## Nära i folkmängd av fel skäl

| 2016–2024 | Sverige | Huvudmodellens medel | Skillnad |
|---|---:|---:|---:|
| Födda, sammanlagt | 993 772 | 1 103 779 | +110 007 |
| Döda, sammanlagt | 834 377 | 882 240 | +47 863 |
| Folkmängd vid utgången av 2024 | 10 587 710 | 10 620 860 | +33 150 |

Samma invandring och utvandring används i alla banor. SCB:s observerade förändring av folkmängden innehåller dessutom en sammanlagd differens på +28 994 utöver de fyra flödena. Vi har lämnat den utanför modellen. Balansen blir därmed 110 007 − 47 863 − 28 994 = 33 150. [Årlig registerdifferens och avrundning i HFD](checks71.csv). Även en modell med perfekta födelse- och dödstal hade med dessa flöden missat befolkningsmålet 2024 med cirka 0,274 %. Behåll gränsen synlig och redovisa registrering separat i nästa prov.

### Var uppstår överskottet?

| Födelseordning | För många 2016–2024 | Sverige 2024 | Modell 2024 |
|---|---:|---:|---:|
| Första | 37 782 | 43 007 | 47 669 |
| Andra | 47 868 | 37 129 | 44 057 |
| Tredje | 18 514 | 12 813 | 16 882 |
| Fjärde eller senare | 5 843 | 5 502 | 7 658 |

Andrabarn ger det största felet i antal. Högre födelseordningar avviker relativt mer 2024. Modellen räknar födda per kvinna i en viss ålder, oavsett hur många som faktiskt har rätt antal tidigare barn. Därför bör nästa prov använda risken för nästa barn villkorad på tidigare barnantal och tid sedan föregående födsel.

Vi följde även åldrarna 20–35 år 2015 fram till 29–44 år 2024. Här är varje ettårsålder lika tung. Tabellen gäller andelar av kvinnoår med respektive antal tidigare barn. Den mäter varken slutligt barnantal eller antalet hushåll.

| Tidigare barn | HFD 2024 | Beräknad andel | Modellens 95 % intervall |
|---|---:|---:|---:|
| 0 | 29,73 % | 27,81 % | 27,21–28,48 % |
| 1 | 18,45 % | 17,04 % | 16,36–17,76 % |
| 2 | 35,17 % | 37,08 % | 36,39–37,79 % |
| 3 | 12,28 % | 13,42 % | 13,02–13,82 % |
| 4+ | 4,37 % | 4,65 % | 4,46–4,84 % |

Startandelarna kommer från HFD. Därefter flyttas andelar med medelvärdet av föregående och årets födda i respektive ordning per kvinna längs samma kohorter. Detta är en separat approximation. Den påverkar inte födelseriskerna. Den saknar selektiv migration och dödlighet efter barnantal och har ingen individuell historik. Skillnaderna är diagnostiska.

## Hur mycket variation krävs för att rymma Sverige?

| Modell | Gemensamt p | Förkastade syntetiska kontroller av 200 | Ackumulerat födelsefel 2024 | 95 % intervall för födda 2024 |
|---|---:|---:|---:|---:|
| Huvudmodell, demografisk slump | 0,001 | 14 | +11,07 % | 113 007–119 540 |
| Huvudmodell med gemensamma störningar | 0,161 | 15 | +12,32 % | 84 530–159 808 |
| Enkel åldersmodell, demografisk slump | 0,001 | 11 | +11,56 % | 122 806–127 125 |
| Enkel åldersmodell med gemensamma störningar | 0,066 | 10 | +12,53 % | 90 189–167 606 |

[Årsvisa prediktionsintervall för alla utfall](bands71.csv)

Sverige hade 98 451 födda 2024. I huvudmodellen ligger Sverige utanför det årsvisa födelseintervallet alla nio år. Med bredare variation ryms Sverige alla nio år samtidigt som medelfelet för hela perioden ökar. Ingen av de 4 000 jämförelsebanorna klarar alla praktiska gränser. De syntetiska kontrollerna visar hur ofta testet förkastar en bana från sin egen modell. Andelarna 5–7,5 % är osäkra och varje grupp delar samma referensfördelning.

### Vad som är givet och vad som simuleras

- [SCB:s ålderstabeller](sverige69.md) ger öppningen i december 2015 och de observerade migrationsflödena per ålder och kön. Endast migrationen matas in under kontrollperioden. Tidigare statistik används för ingångsfrekvenser och trend.
- Huvudmodellen använder reglerna i benefit_now från [vändpunktsanalysen](vandpunkter.md), inklusive halva senaste relativa förändringen i födda per kvinna 15–44, begränsad till ±4 %, och den redan antagna impulsen −6 % under 2022. Övriga historiska reformeffekter ligger utanför dessa nio år. Åldersmodellen saknar båda påslagen. Perioden har redan studerats och impulsen valdes med kännedom om nedgången. Detta är ett retrospektivt modellprov.
- I varje bana dras födda separat med binomialfördelningar per modersålder och fem födelseordningar. Riskerna utgår från föregående antal per uppskattad kvinnlig exponering. Könsfördelning och ålders- och könsspecifik dödlighet uppdateras från banans egna utfall. Små celler som når noll kan fastna där. Oberoende räkning av födelseordningar förenklar beroenden inom familjer och flerbörder. Detta är en stokastisk gruppmodell.
- I det bredare provet dras tre sammanhängande treårsblock med återläggning från 1971–2015. Varje år används paret av svenska kvoter mellan faktiskt och förutsagt antal födda respektive döda i den egna modellens [tidigare ettårsprov](errors70.csv). Gemensamma fel, historisk drift och modellbrister följer med och slump kan dubbelräknas. Detta ger en känslighetsanalys. Historiska fel identifierar inga orsakssamband.

### Hur vi räknar p

200 pilotbanor bestämmer medel och standardavvikelse för varje år och för nioårssumman av födda, döda samt födda i ordning 1, 2, 3 och 4+. Vi tar största absoluta standardiserade avvikelsen över alla dessa mått med minst ett barns eller en persons skala. För vändår mäts genomsnittligt antal avvikande klassningar mot pilotbanorna för 2016–2023. En strikt lokal topp, botten eller ingetdera jämförs med 2015 som vänster granne. Även denna avvikelse ingår i maximumet, ensidigt uppåt.

Alla huvudmodellens piloter gav samma vändmönster. Vi rättade efter första körningen hanteringen av noll spridning till en enhet per avvikande klassning. Det gav fyra avvikande tidpunkter. Huvudresultatet förblev detsamma och nu är dödsfallen största bidraget till teststorheten. Alla simulerade utfall och praktiska poäng förblev identiska.

Ytterligare 1 000 banor ger referensen. För varje bana beräknas samma maximum. Vi lägger ett till antalet minst lika extrema banor och delar med 1 001, vilket gör 0,001 till lägsta rapporterbara avrundade p. Se [metodreferens för Monte Carlo-test](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.monte_carlo_test.html). Därefter behandlar vi 200 nya banor som syntetiska Sverige. Det blir 1 400 banor per modell, totalt 5 600. De årsvisa intervallen använder plats 25 och 976 bland de 1 000 sorterade värdena. De gäller en punkt i taget. [Alla rangprov](ranks71.csv). Bara huvudmodellens gemensamma prov styr slutsatsen. Enskilda mått och alternativ är utforskande. Pyramidmåttet i rangprovet avser avstånd till piloternas medelpyramid. I precisionsprovet jämförs modellens medelpyramid direkt med Sverige.

## Nästa prov

1. Särredovisa registerdifferenser för att kunna skilja fel i flöden från skillnader i bokföring. Behåll även det ojusterade resultatet.
2. Pröva 1→2 efter födelseintervall och ålder parallellt med en dödlighetsmodell med långsiktig förbättring och särskilda krisår. Jämför mot oförändrade regler med samma mål.
3. Lås reglerna före ett nytt prov på grupper eller perioder som inte har styrt modellvalet. Ingen breddning av intervallen får ersätta bättre precision.

## Reproduktion

[Specifikation](../specs/SPEC-071.md) · [Beslut](../adrs/ADR-045.md) · [Körning](../nativity/chance_panel.py) · [Simulering](../nativity/chance_path.py) · [Rangprov](../nativity/chance_score.py) · [Träffsäkerhet](../nativity/chance_accuracy.py)

Python 3.12.10, ny målkatalog. Fröna börjar med nativity71 följt av modell, blockval, index 0–1399 och separat ström för antal eller block. Två slutkörningar gav identiska fem CSV-filer.

```powershell
python -m nativity.chance_panel "$env:USERPROFILE/Downloads/SWE (1).zip" outputs/replik71
```

[Human Fertility Database, Sverige](https://www.humanfertility.org/Country/Country?cntr=SWE&lastUpdate=20250724), Max Planck Institute for Demographic Research och Vienna Institute of Demography, 24 juli 2025, registerkälla SCB. Bearbetade ålders- och ordningssummor från SWEbirthsRRbo samt exponeringsandelar från SWEexposRRpa enligt [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Råarkivet stannar lokalt.
