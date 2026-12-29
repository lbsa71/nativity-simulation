# Varför ökar syskonen i simuleringen?

[Uppföljning med olika väntetider efter första, andra och senare barn](syskonintervall.md)

**Syskonvågen följer delvis tiden sedan start.** Vid tre olika starter stiger antalet syskon med omkring 15 000–18 000 från det andra till det femte modellåret efter kalibrering. Omstart 2020 sänker nivån rejält för exakt samma kalenderår. Att nollställa pågående försök räcker däremot inte för att ta bort vågen.

**Avvisa den nya kalibreringen som standard.** Den förbättrar träningsfelet men förvärrar felet i antalet födda 2024. Sverige hade 98 451 födda. Ursprunglig modell gav 138 055 och den nya 147 854. En enkel jämförelse som upprepar 2013–2015 års medelvärde slår den nya modellen i genomsnittligt absolut årsfel i samtliga åtta jämförelser av barnordning och kontrollperiod. Ingen försvarbar andel av den svenska nedgången kan därmed tillskrivas de tre åldersmekanismerna.

[Kalibrering](training61.csv) · [Kontrollperioder](parity-check61.csv) · [Omstarter](paths61.csv) · [Alla motprov](report61.csv) · [Reproduktion](#reproduktion)

## När byter modellen riktning?

| Förändring 2016–2024 | Sverige | Ursprunglig modell | Kalibrerad modell ± två standardfel |
|---|---:|---:|---:|
| Första barnet | −6 942 | −12 328 | −10 115 ± 7 099 |
| Andra | −5 870 | +17 227 | +8 930 ± 4 676 |
| Tredje | −3 758 | +7 665 | +7 112 ± 3 676 |
| Fjärde och senare | −2 258 | +316 | +948 ± 2 029 |
| Alla kända syskon | −11 886 | +25 209 | +16 990 ± 5 453 |
| Samtliga inklusive okänd ordning | −18 974 | +12 881 | +6 875 ± 7 248 |

Förändringarna räknas före avrundning. I huvudkörningen ökar syskonen från 68 039 till 85 030. Förändringen av totalt antal födda är osäker i tecken men ligger långt från den svenska minskningen. Jämförs treårsmedlen 2016–18 och 2022–24 ökar syskonen med 14 224 ± 4 173 i modellen och minskar med 9 646 i Sverige.

**Andrabarnen ökar trots att antalet ettbarnsmödrar i modellen minskar.** Kvinnoåren med ett tidigare barn sjunker från cirka 350 000 till 334 000. Antalet andrabarn per tusen sådana kvinnoår stiger från 138 till 171, samtidigt som påbörjade parförsök per tusen sjunker från 207 till 188. Det gör väntetiden från tidigare försök, graviditeter och sammansättningen av ettbarnsgruppen särskilt viktiga. En ökning av gruppens storlek kan inte ensam förklara utfallet.

En beskrivande uppdelning per frö ger −2 662 ± 1 572 från förändrade kvinnoår och +11 592 ± 5 146 från förändringen i antalet andrabarn per kvinnoår. Beräkna skillnaden i kvinnoår gånger genomsnittet av de två årens kvoter, och skillnaden i kvot gånger genomsnittet av kvinnoåren. Termerna summerar till +8 930. Kvoten kan påverkas av bland annat ålder, tidigare försök och flerbörd. Den mäter inte enbart beslut.

## Flyttar sig syskonvågen med starten?

[Omstarter](restarts61.csv) · [Årskurvor med osäkerhet](paths61.csv)

Varje omstart drar nya hushåll utifrån SCB:s uppgifter från december året före start. Befolkningarna var 9 482 855, 9 851 017 och 10 327 589. Varje modell följer 5 000 personer vid start, räknar upp med sin fasta startkvot och matar in svenska bruttoflyttningar efter ålder och kön. Startår 2016 och 2020 använder nyare befolkningsuppgifter, även föregående års åldersspecifika födelsetal för pågående försök och graviditeter. De är därför diagnostiska omstarter. Bara huvudkörningen från 2012 prövar hela den efterföljande perioden utan en sådan återställning.

| Start | Ursprunglig, syskon per år 2022–24 | Kalibrerad, samma år | Kalibrerad, andra → femte modellåret |
|---|---:|---:|---:|
| 2012 | 72 913 ± 2 429 | 83 897 ± 2 835 | +15 252 ± 5 641 |
| 2016 | 70 052 ± 2 157 | 84 582 ± 3 887 | +16 500 ± 4 946 |
| 2020 | 48 109 ± 2 975 | 67 674 ± 2 622 | +17 643 ± 5 847 |
| Sverige | 57 119 | 57 119 | Olika kalenderår |

**Samma kalenderår.** Före kalibrering ger start 2020 i snitt 24 803 ± 4 033 färre syskon än start 2012 under 2022–24. Skillnaden mellan 2016- och 2012-starten är bara −2 861 ± 3 176. Efter kalibrering är motsvarande skillnader −16 223 ± 4 280 och +685 ± 4 655. Det går alltså att få en helt annan slutsats genom att flytta modellens start. Vid en sådan flytt ändras både historiklängd, åldersfördelning och hushåll. Jämförelsen isolerar inte en enskild orsak.

**Samma tid efter start.** I den kalibrerade 2020-starten stiger syskonen från 52 929 år 2021 till 70 572 år 2024. Sverige går samtidigt från 66 467 till 55 444. Före kalibreringen är ökningen mellan modellår två och fem svagare och osäker för två av tre startår. Därmed är stödet starkare för en generell effekt av omstart än för ett exakt återkommande toppår.

**Rikta ingreppet mot en del av starten.** När vi enbart nollställer pågående försök hos 2012 års par, med pågående graviditeter kvar och samma kalibrerade parametrar, blir det 29 397 syskon 2013. År 2016 är de 61 006 och 2024 har de nått 81 315. Ökningen från 2016 blir 20 309 ± 6 961. Skillnaden i ökning jämfört med att behålla pågående försök är +3 319 ± 8 562. De inlagda försöken behövs alltså inte för att vågen ska uppstå.

**Varifrån kommer syskonen?** Vi följer moderns tidigare förlossningar. Vid en första flerbörd särredovisas barn efter det första. Övriga syskon delas efter om modern redan har fött i simuleringen. Även en kvinna som hade barn vid start byter grupp efter sin första simulerade förlossning.

| Förändring 2016–2024, start 2012 | Ursprunglig | Kalibrerad |
|---|---:|---:|
| Äldre barn bara från starthistoriken | −20 467 | −25 920 |
| Efter simulerad förlossning | +45 597 | +42 752 |
| Extra barn vid första flerbörden | +79 | +158 |
| Alla syskon | +25 209 | +16 990 |

Att den andra raden växer och den första krymper är delvis mekaniskt när åren går. Det är nettot och omstarterna som visar problemet. I ursprungsmodellen står andrabarn för 17 227 av ökningen på 25 209. Varken flerbörder eller enbart gamla familjer förklarar vågen. Ett överskott av första barn kan sedan ge fler möjliga syskon. För att skilja det från för kort tid till nästa barn behöver vi mäta födelseintervall bland jämförbara mödrar.

## Hur klarar sig kalibreringen efter 2015?

[Fullständig poängtabell](parity-check61.csv). För godkänt ska absolut fel i periodmedel plus två standardfel rymmas inom 10 procent av observerad nivå. Om även absolut fel minus två standardfel överskrider marginalen underkänns resultatet. Övriga fall är osäkra. MAE är genomsnittligt absolut fel i årsantal, efter att modellens frön har medelvärdesbildats per år.

| År | Barn | Sverige per år | Kalibrerad ± två standardfel | MAE konstant | MAE ursprunglig | MAE kalibrerad |
|---|---|---:|---:|---:|---:|---:|
| 2016–19 | 1 | 48 896 | 71 951 ± 2 385 | 514 | 25 485 | 23 055 |
| | 2 | 42 445 | 51 267 ± 1 831 | 431 | 5 942 | 8 821 |
| | 3 | 16 348 | 17 069 ± 1 428 | 641 | 2 657 | 1 668 |
| | 4+ | 7 780 | 4 287 ± 632 | 922 | 4 718 | 3 493 |
| 2020–24 | 1 | 45 342 | 66 111 ± 1 619 | 3 649 | 22 350 | 20 770 |
| | 2 | 39 546 | 56 281 ± 1 748 | 3 262 | 10 902 | 16 734 |
| | 3 | 14 356 | 22 380 ± 995 | 1 551 | 3 997 | 8 024 |
| | 4+ | 6 605 | 5 184 ± 544 | 732 | 3 207 | 1 421 |

Sju underkända och ett osäkert resultat för den nya inställningen. Det osäkra är tredje barn 2016–19. För få andrabarn under träningsåren övergår alltså i för många redan under första kontrollperioden. Att anpassa hastigheten när startbefolkningen fortfarande ändrar sammansättning kan överkompensera för ett tillfälligt underskott.

## Motprov med samma fyra faktorer

[14 varianter](panel61.csv) × 24 frön 701–724, samt sex extra startkontroller per frö. Totalt 480 kontrollkörningar utöver 72 träningskörningar. Samtliga 5 664 årsbalanser i kontrollkörningarna sluter. För originalvarianten från 2012 stämmer alla tidigare kolumner för 312 årsrader mot [föregående körning](age-panel59.csv). Samma frö används för differenser. Händelseföljder kan skilja sig efter första ändringen. Osäkerheten avser enbart slumpvariationen i medelvärdet med fasta parametrar. Varken osäkerheten i kalibreringen, datakvaliteten eller modellvalet ingår. Kontrollåren har varit kända i tidigare undersökningar och används inte i själva optimeringen.

I följande tabell är **positiva värden färre födda**, enligt [det tidigare protokollet](../adrs/ADR-033.md). D står för åldersstyrda beslut inklusive tidspress, P för partnerns faktiska ålder i åldersreglerna och B för de biologiska åldersreglerna. Samtliga inställningar använder samma kalibrerade faktorer, även varianten med äldre åldersregler.

| Minskning i födda | 2016 mot 2024 | 2016–18 mot 2022–24 |
|---|---:|---:|
| Sverige | 18 974 | 15 146 |
| DPB | −6 875 ± 7 248 | −2 397 ± 4 910 |
| Utan D, P, B | 10 194 ± 12 443 | 14 093 ± 6 451 |
| Utan D | 11 616 ± 8 154 | 14 356 ± 5 819 |
| Utan P | −8 456 ± 8 834 | −3 740 ± 5 824 |
| Utan B | −11 537 ± 10 289 | −6 401 ± 6 074 |
| Normer frysta 2012 | −15 647 ± 10 010 | −4 136 ± 4 848 |
| Idealålder höjd ytterligare två år | 10 826 ± 7 560 | 4 741 ± 4 664 |

Shapleyfördelningen i [rapporten](report61.csv) räknar över alla sex ordningar att slå på D, P och B. Bidragen till minskningen är D −18 031 ± 6 743, P −329 ± 4 679 och B +1 291 ± 8 328. Tillsammans −17 069 jämfört med alla avstängda. Det negativa bidraget från D gäller hela paketet av beslutsregler, inklusive brådska. Att isolerat höja idealåldern kan ge motsatt riktning.

**Ett motexempel på att rätt riktning skulle räcka.** Med ytterligare två års höjning blir minskningen 57 procent av Sveriges mellan ändåren men bara 31 procent vid treårsmedel. Nivån 2024 blir fortfarande 130 152 födda. I huvudkörningen underkänns alla tre åldersgrupper och totalen 2024. Förstagångsmammans ålder stiger bara med 0,26 ± 0,64 år mot observerade 1,44 år. Pappans ålder bland barn med känd pappa ökar med 0,15 ± 0,47 mot 0,68 år i Sverige. [Svenska åldrar](scb-parent-age60.csv).

## Nästa prövning

1. Kontrollera startens fördelning av ålder och tidigare födda barn mot registerbaserade kvinnoår. Skilj särskilt på inflyttade med tidigare barn och dem som kommer in utan historik. Dagens migration skapar personer utan tidigare barn.
2. Följ tiden sedan förra födseln, redan pågående försök och graviditeter separat. Pröva om en rimligare fördelning av födelseintervall tar bort den tidiga bristen på andrabarn utan att skapa ett senare överskott.
3. Upprepa omstarterna innan en ny kalibrering. Kräv att en ny modell klarar periodgränserna och slår det konstanta jämförelsevärdet även på år som inte styrt anpassningen. Behåll de öppna forskningsbesluten och aktivera inga av dessa försöksvärden som standard.

## Vad säger de svenska födslarna?

[Eurostat, demo_fordager](https://ec.europa.eu/eurostat/databrowser/view/demo_fordager/default/table?lang=en) redovisar levande födda efter moderns uppnådda ålder under året och barnets ordning. [Utdraget](eurostat61.csv) stämmer med [SCB:s rikstotaler](../nativity/annual.csv) alla 13 år och med [SCB:s åldersuppgifter](scb-cohorts57.csv) i samtliga 442 ettårsceller 15–48 år. Det här kontrollerar summering och definitioner. Källorna kan bygga på samma register.

| Barnets ordning | 2016 | 2024 | Förändring | Mamma under 30 | Mamma 30+ |
|---|---:|---:|---:|---:|---:|
| Första | 49 766 | 42 824 | −6 942 | −10 257 | +3 315 |
| Andra | 42 999 | 37 129 | −5 870 | −6 842 | +972 |
| Tredje | 16 571 | 12 813 | −3 758 | −1 979 | −1 779 |
| Fjärde och senare | 7 760 | 5 502 | −2 258 | −724 | −1 534 |
| Okänd ordning | 329 | 183 | −146 | −95 | −54 |
| Samtliga | 117 425 | 98 451 | −18 974 | −19 897 | +920 |

De två sista kolumnerna visar förändring. Antalet med okänd ålder steg från ett till fyra. Åldersgrupperna summeras från enskilda åldrar inklusive de öppna ändgrupperna, utan överlappande femårsgrupper. Bland mödrar från 30 år ökade första och andra barn tillsammans med 4 287, medan tredje och senare barn minskade med 3 313. Summan för äldre mödrar döljer därmed två olika rörelser. Årsdata följer olika generationer och visar inte hur många enskilda kvinnor som senare hämtar igen en uppskjuten födsel.

Kända syskon stod för 62,6 procent av den totala minskningen. Om alla med okänd ordning förs till syskon vid bara den ena ändpunkten ligger minskningen av syskon ändå mellan 11 703 och 12 215. Tolkningen av riktningen håller även i dessa ytterfall.

## Hur kalibreringen fungerar

[Protokoll](../adrs/ADR-035.md) · [Krav](../specs/SPEC-061.md) · [Alla sex parameteruppsättningar](training61.csv)

Samma fyra inställningar används alla år. Vid ett nytt planerat försök används moderns tidigare barnantal. Båda måste ha en öppen plan och paret måste nå beredskapströskeln. Om väntetiden tidigare motsvarade årssannolikheten p ger faktorn f den nya sannolikheten `1 − (1 − p)^f`. Faktorn ändrar väntetiden. Andra vägar till graviditet, missfall, biologisk möjlighet och upphörande av försök har kvar sina egna regler. Den fjärde faktorn gäller alla med minst tre tidigare barn. Vid första förlossningen med tvillingar bokförs ett första och ett andra barn trots att det bara var ett beslut.

Start 2012 med SCB:s befolkning i december 2011. För varje parameteruppsättning körs 12 frön 801–812 med 5 000 personer och fyra tidssteg per år i kontinuerlig händelsetid. Årsgenomsnitt 2013–2015 jämförs med fyra svenska antal. Viktningen är lika efter division av varje fel med 10 procent av respektive måltal. Efter varje omgång multipliceras faktorn med kvoten mellan måltal och simulering upphöjd till 0,8, inom intervallet 0,15–6. Alla fyra justeras samtidigt eftersom ett första barn ändrar populationen som kan få ett andra. Den sjätte prövade uppsättningen vann med förlust 1,83 mot ursprungliga 10,16. Detta är ett begränsat sökförfarande. Vi vet inte om det finns en unik eller bättre lösning.

| Föregående barn | Sverige per år | Ursprunglig | Vald | Faktor | Fel efteråt |
|---|---:|---:|---:|---:|---:|
| 0 | 48 991 | 55 580 | 47 414 | 0,818 | −3,2 % |
| 1 | 42 753 | 23 128 | 38 353 | 3,692 | −10,3 % |
| 2 | 15 707 | 14 066 | 15 436 | 1,178 | −1,7 % |
| 3+ | 6 858 | 4 057 | 5 163 | 3,863 | −24,7 % |

**Vad som är identifierat.** Detta är kalibrering mot antal barn efter ordning. Vi har ännu inga svenska kvinnoår med exakt n tidigare barn i detta prov. [Human Fertility Database för Sverige](https://www.humanfertility.org/Country/Country?cntr=SWE) listar sådana nämnare och villkorade födelsetal 1970–2024. Nedladdningen kräver inloggning. Hushållets hemmavarande barn kan ha andra föräldrar och tidigare barn kan ha flyttat ut. Därför kan en faktor på 3,692 också kompensera för exempelvis för få ettbarnsmödrar i modellen.

I [panelen](panel61.csv) är `women0`–`women3` simulerade kvinnoår vid 18–49 år utifrån tillståndet vid varje kvartals början, inklusive dem som saknar partner. `starts0`–`starts3` räknar påbörjade parförsök. `b1`–`b4plus` är födda oavsett väg till graviditet. Det ingår även eventuella födslar efter 50-årsdagen. Det vore missvisande att tolka födda per sådant kvinnoår som en direkt övergångssannolikhet.

## Reproduktion

[Modellkod](../nativity/parity.py) · [Körningar](../nativity/parity_panel.py) · [Kontroller](../nativity/parity_report.py) · [Ursprungligt åldersprov](aldersprov.md)

Från repots rot med Python 3.12 och en ny utdatakatalog. De incheckade indata räcker utan nätverk. Antalet arbetsprocesser kan ändras.

```powershell
python -m nativity.parity_panel fit outputs/repro61/training61.csv --workers 6
python -m nativity.parity_panel replay outputs/repro61/panel61.csv --fit outputs/repro61/training61.csv --workers 6
python -m nativity.parity_panel restarts outputs/repro61/restarts61.csv --fit outputs/repro61/training61.csv --workers 6
python -m nativity.age_report outputs/repro61/panel61.csv outputs/repro61/report61.csv
python -m nativity.parity_report outputs/repro61
```

Vid ny källhämtning skriver `python -m nativity.parity_inputs` om Eurostatutdraget. `python -c "from nativity.history_inputs import opening; opening(2015); opening(2019)"` bygger [2016](../nativity/se2016.csv) och [2020](../nativity/se2020.csv) från SCB:s HushallT07, HushallT04kon, BefolkningR1860N och FoddaK. Arkivera jämförelseversionen före uppdatering eftersom källorna kan revideras. För den egna simuleringen kan man ange `parity_hazards` som fyra värden i ordning enligt tabellen. Använd full precision från den valda raden i träningsfilen för att reproducera resultaten. Utelämnad inställning behåller originalbeteendet.
