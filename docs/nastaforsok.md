# Från första barnet till nästa försök, graviditet och födsel

[Uppföljning av de 1 092 öppna paren](beslutstid.md) · [Biologiska skillnader mellan par](parfertilitet.md)

**Vi har hittat två skilda fel.** När vi beräknar pågående försök och graviditeter separat för ett- och tvåbarnsmödrar kommer första årets antal andra och tredje barn närmare Sverige. Det upprepas vid omstart 2020. Redan andra året blir det återigen ungefär hälften så många andrabarn som i Sverige. Modellen fyller alltså på med nya graviditeter för långsamt efter första barnet.

Det tydligaste stället att undersöka härnäst är tiden **före första försöket**. Av 3 078 nya ettbarnsmödrar har 1 411 efter tre år varken försökt eller blivit gravida och är fortfarande kvar i simuleringen. Av dessa har 1 092 en partner och båda står som öppna för barn i senaste kvartalsmätningen. Den statusen innebär att ingen just då har valt stopp eller paus. Gemensam beredskap, åldersgränser och tid till handling prövas sedan var för sig i [beslutsregeln](../nativity/flow_events.py).

Det här är en diagnos av simuleringen. Den svenska nedgången i barnafödandet är fortfarande oförklarad.

## Vad händer efter första födseln?

I detta delprov placeras första födseln direkt i den levande befolkningen enligt svensk åldersfördelning och antal. Vi följer alla som nådde exakt ett barn under 2012–16 i referenskörningen. Alla har åtta möjliga års uppföljning. Tabellen visar andelar av samma 3 078 mödrar över 24 simuleringar.

| Tid från första födseln | Minst ett försök | Minst en graviditet | Ny födsel | Utträde före ny födsel |
|---|---:|---:|---:|---:|
| 1 år | 12,2 % | 3,7 % | 0,0 % | 1,4 % |
| 2 år | 34,1 % | 17,6 % | 5,9 % | 2,5 % |
| 3 år | 48,4 % | 32,4 % | 17,7 % | 3,4 % |
| 5 år | 65,7 % | 54,8 % | 40,7 % | 4,7 % |
| 8 år | 76,7 % | 70,8 % | 59,5 % | 6,2 % |

En graviditet kan uppstå utan registrerat försök. Kolumnerna överlappar. Utträde betyder dödsfall eller utvandring, och personerna ligger kvar i nämnaren. Sex månaders väntan efter födseln och nio månaders graviditet gör en ny födsel inom ett år omöjlig här. Vi räknar en tvillingförlossning som en födelsehändelse. Förstföderskor som fick tvillingar går direkt in i gruppen med två barn.

**Vid tre år** har 544 fött igen, 454 har varit eller är gravida utan ny födsel, 584 har försökt utan registrerad graviditet och 1 496 har varken försökt eller blivit gravida. Den sista gruppen innehåller 85 utträden. Bland de 1 411 kvarvarande saknar 147 partner, 172 har en partner och minst en i paret har valt paus eller stopp, och 1 092 har bådas planer öppna. Det är en ögonblicksbild vid sista kvartalsskiftet före treårsdagen. Vi vet ännu inte hur länge paret befunnit sig där.

- 63 av 544 nya födslar saknar ett registrerat försök sedan föregående barn. Totalt 98 kvinnor har haft minst ett missfall, 59 minst ett avbrott och 61 har inlett minst två försök. Dessa grupper kan överlappa.
- Bland dem som var under 30 vid första födseln födde 341 av 1 815 igen inom tre år. Vid 30–34 år var det 163 av 866, vid 35 år eller mer 40 av 397. I den äldsta gruppen hade 200 försökt och 78 blivit gravida. Ålder är alltså relevant också efter att ett försök har börjat. Gruppskillnaderna isolerar ingen biologisk effekt.
- Med den nya fördelningen vid start får 555 av 3 078 ett nästa barn inom tre år, mot referensens 544. Startförändringen räcker inte för att ändra förloppet särskilt mycket för dem som blir mödrar under simuleringen. Det kan vara olika individer i de två körningarna.
- För de 1 616 som nådde två barn under 2012–16, inklusive 43 efter en första tvillingförlossning, har 469 försökt, 313 blivit gravida och 155 fött igen inom tre år. Vid åtta år har 520 fött igen. Bland 1 031 kvarvarande utan försök eller graviditet vid tre år hade 562 ett stopp eller en paus i paret. Här är stopp och paus betydligt vanligare än efter första barnet.

[Full uppföljning efter ålder, partnerstatus, tid sedan födseln och starttillstånd](stages65.csv). Varje etikett inom en uppdelning är en delgrupp. Summera inte olika uppdelningar med varandra.

## När börjar väntan på en graviditet?

Vi flyttar tidpunkten noll till det första försöket. Vi tar då bara med dem som påbörjat ett försök inom tre år och före eller samtidigt med nästa graviditet. De två grupperna kan inte användas för att uppskatta alla mödrars sannolikhet.

| Från första försöket | Efter ett barn | Efter två barn |
|---|---:|---:|
| Startade inom tre år före eller vid graviditet | 1 488 | 468 |
| Graviditet inom ett år | 844 (56,7 %) | 212 (45,3 %) |
| Graviditet inom två år | 1 136 (76,3 %) | 301 (64,3 %) |
| Ny födsel inom tre år, även efter omförsök | 997 (67,0 %) | 257 (54,9 %) |

Efter ett barn kom i 94 fall graviditeten först inom tre år. En av dessa kvinnor började senare försöka under samma period. Därför är det 1 489 med något försök och 1 488 med försök först. Av de 1 136 första graviditeterna inom två år efter försöksstart slutade 925 med en födsel, 126 med missfall och 79 med avbrott. Sex kvinnor lämnade simuleringen under graviditeten. Motsvarande antal efter två barn var 240, 47, 13 och 1. Behandlingsstart med IVF eller insemination ingår i försök. Ett nytt försök räknas vid ny start, inte varje kvartal ett par fortsätter.

[Tider från försök och utfall av första graviditeten](clocks65.csv) · [Kod för uppföljningen](../nativity/progression_times.py)

## Pågående försök och graviditeter vid årsskiftet

Vi behåller [den rekonstruerade startbefolkningen](starthistorik.md) med HFD:s fördelning av tidigare barn och samma viktade fördelning av födelseintervall. I den tidigare modellen beräknas pågående graviditeter och försök utifrån ålderns samlade barnafödande. Sannolikheten att just nästa barn är nummer två eller tre skiljer sig kraftigt mellan grupperna.

| Vid starten 2012 | Antal kvinnor | Försöker, tidigare → ny | Gravida, tidigare → ny |
|---|---:|---:|---:|
| Ett barn | 3 791 | 410 → 704 | 177 → 380 |
| Två barn | 6 834 | 671 → 353 | 231 → 160 |

Antalen är summor av 24 syntetiska startbefolkningar. Graviditeter och försök är beräknade. HFD ger födelsetal och kvinnoår, inga individuella försöksdatum. Vi räknar tid från årsskiftet för dessa kvinnor. Vi vet därmed inte hela längden på ett pågående försök.

I den direkt styrda referenskörningen födde 231 av ettbarnsmödrarna igen inom ett år. Av dessa var 161 redan gravida och 63 försökte vid starten. Bara sju kom från gruppen utan pågående försök eller graviditet. För tvåbarnsmödrar var motsvarande fördelning 208, 74 och 16 av 298. Det förklarar varför det första året blir så känsligt. [Samtliga startgrupper](initial65.csv).

### Motprov med svenska förstfödslar låsta per år och ålder

Här använder vi [exakt omviktning av förstfödslar](forstfodda.md). Tabellen visar barn efter födelseordning i svensk skala under startåret. Det andra barnet kan vara den andra tvillingen. Det är ett annat mått än mödrar med en ny förlossning.

| Starttillstånd | Andra 2012 | Tredje 2012 | Andra 2020 | Tredje 2020 |
|---|---:|---:|---:|---:|
| Sverige | 42 064 | 14 804 | 41 710 | 15 457 |
| Tidigare fördelning | 18 599 | 23 786 | 19 935 | 24 098 |
| Tar bort pågående försök | 13 944 | 17 938 | 16 264 | 17 815 |
| Tar bort pågående graviditeter | 6 691 | 7 744 | 6 366 | 7 918 |
| Tar bort båda | 1 449 | 1 422 | 1 778 | 1 893 |
| Ny fördelning efter ålder och barnantal | **37 004** | **15 963** | **33 725** | **17 643** |

Med den nya fördelningen minskar det absoluta startfelet 2012 med 78 % för andra barnet och 87 % för tredje. Den parade förändringen är +18 405 ± 3 879 respektive −7 823 ± 3 937 barn. Även vid omstart 2020 är ändringarna större än två standardfel. De två åren delar modell och källor.

**År två försvinner mycket av förbättringen.** År 2013 får vi 21 435 andra barn mot Sveriges 42 450. Vid omstarten får vi 22 347 år 2021 mot 42 892. I den direkt styrda körningen faller frekvensen av andra barn från 122,1 till 74,2 per 1 000 kvinnoår mellan 2012 och 2013. HFD ligger kvar på 139,6 respektive 139,9.

### Längre utfall med samma låsning

| Förändring | Sverige | Tidigare fördelning | Ny fördelning ± 2 SE |
|---|---:|---:|---:|
| Andra 2016–24 | −5 870 | +1 522 | +4 370 ± 3 375 |
| Tredje 2016–24 | −3 758 | +1 973 | −1 123 ± 3 285 |
| Andra, treårsmedel 2016–18 mot 2022–24 | −4 773 | −199 | +4 146 ± 1 949 |
| Tredje, samma treårsmedel | −3 131 | +2 845 | +605 ± 1 891 |
| Andra 2021–24 vid omstart | −5 763 | +16 500 | +11 370 ± 3 950 |
| Tredje 2021–24 vid omstart | −3 392 | −6 708 | +4 328 ± 2 880 |

För start 2012 ändras det genomsnittliga absoluta årsfelet 2020–24 från 2 676 till 2 574 för andra barnet och från 1 692 till 1 786 för tredje. Alla syskon tillsammans ökar med 2 418 under 2016–24 mot Sveriges minskning med 11 886. I den direkt styrda varianten blir motsvarande förändringar +1 659 för andra och −2 766 för tredje barnet. År 2024 har den fortfarande 12,1 % för många kvinnoår med ett barn och 30,4 % för få med två. Tredjebarnsfrekvensen är 32,4 mot HFD:s 23,6 per 1 000 kvinnoår. De motverkande felen från förra provet kvarstår.

[Årsnivåer](paths65.csv) · [Samtliga motprov](contrasts65.csv) · [Frekvenser och fel i kvinnoår](rates65.csv). I filerna är original referensen från SPEC-064 och rebuilt respektive prov. Control behåller referensen, no_try tar bort försök, no_preg graviditeter, neither båda, conditional gör en ny fördelning. Exact är omviktning, live är direkt styrning. Årsnivåernas paired_two_se gäller skillnaden mot referensen. Förändringarna räknas före avrundning.

## Metod, osäkerhet och nästa steg

- **Fördelningen.** Vid 2012 års start använder vi 2009–11, vid 2020 års start 2017–19. Vi väger HFD:s frekvens för nästa barn med kvinnoår inom varje ettårsålder 18–49 och föregående barnantal. Föregående års svenska data ger information om nivån. Jämförelsen är villkorad på observerade förstfödslar. Det är ingen fristående prognos.
- **Antaganden.** Vi använder samma schabloner som i [startmodellen](../nativity/sweden.py) för graviditetslängd, förluster, flerbörd och väntetid till graviditet. Antalet pågående försök beräknas som ett stationärt flöde gånger förväntad väntetid. Det fördelas på kvinnor med partner, utan graviditet och minst sex månader från senaste födseln. Sannolikheten begränsas till ett. Graviditeter vars början skulle bryta sexmånadersgränsen faller bort. Att använda födda för att uppskatta försök är osäkert, bland annat eftersom graviditet kan uppstå utan föregående försök.
- **Motproven.** Vid borttagning släcks bådas försöksstatus, tidigare prövade planer kvarstår. Vid ny fördelning får tidigare försökspar en ny prövning om de inte tilldelas ett pågående försök igen. Därmed kan även beslut och slumptalsföljder ändras. De är känslighetsprov. HFD:s historiska intervall och familjeband är fortfarande [delvis rekonstruerade](starthistorik.md). Uppföljningen mäter simulerade försök och graviditeter. Svenska jämförelser avser födda och kvinnoår.
- **Kontroller.** 360 körningar ger 3 720 årsbalanser. Varje scenario använder 24 frön 701–724, 5 000 personer, fyra tidssteg per år, samma åldersregler, migration och sex månaders väntan. Vid direkt styrning tilldelades 7 834 förstfödslar per scenario utan byte av åldersgrupp. Omviktningen kan låna syskonförlopp från närmaste ålder samma år vid glesa celler. Referensens årsresultat återskapades och 24 direkta körningar upprepades för försöksklockan. En separat summering kontrollerade omviktning och parade standardfel för andra och tredje barn. Två standardfel beräknas genom att utelämna samma frö i båda versionerna och skatta om vikterna. Det mäter simuleringsvariation givet modellen, inte osäkerheten om antagandena.
- **Nästa prov.** Följ varje månad efter födseln hur länge det saknas partner, hur ofta någon valt paus eller stopp, hur ofta båda är öppna men under tröskeln för gemensam beredskap och hur lång tid det tar innan ett berättigat försök inleds. Jämför ändringar av tröskel och försöksfrekvens var för sig. Kontrollera samtidigt tiden till nästa graviditet, båda riskgruppernas storlek och båda födelseordningarna. Behåll standardmodellen tills förbättringen håller även efter startåret.

## Reproduktion och källor

[HFD. Human Fertility Database](https://www.humanfertility.org/Country/Country?cntr=SWE&lastUpdate=20250724). Max Planck Institute for Demographic Research (Germany) and Vienna Institute of Demography (Austria). Hämtad 29 december 2026, Sverigeversion 24 juli 2025, registerkälla SCB. Ålders- och barnantalsspecifika frekvenser och kvinnoår från SWEmic och SWEexposRRpac har vägts samman enligt [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [HFD:s villkor](https://www.humanfertility.org/Data/UserAgreement). [Svenska födda efter ordning och ålder från Eurostat](eurostat61.csv). Källorna överlappar svenska register.

Använd Python 3.12 och [den lokala HFD-banken från SPEC-064](starthistorik.md). Byt sökväg till arkivet vid behov och använd en ny resultatkatalog.

```powershell
$archive = "$env:USERPROFILE/Downloads/SWE (1).zip"
python -m nativity.progression_panel outputs/hfd64/derived $archive outputs/replik65 --workers 16
python -m nativity.progression_report outputs/replik65 $archive
python -m nativity.progression_times outputs/hfd64/derived outputs/replik65 --workers 16
```

[Specifikation](../specs/SPEC-065.md) · [Metodbeslut](../adrs/ADR-039.md) · [Förlopp](../nativity/progression.py) · [Startfördelning och körning](../nativity/progression_panel.py) · [Utvärdering](../nativity/progression_report.py)
