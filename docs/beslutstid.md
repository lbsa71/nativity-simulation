# Varför börjar 1 092 öppna par inte försöka?

**För 707 av 1 092 fanns tid när båda klarade beslutströskeln och alla övriga villkor var uppfyllda.** Under den tiden fick de ändå ingen försöksstart i modellens slumpdragningar. De andra 385 kom aldrig så långt före treårsdagen. En lägre tröskel hjälper därför bara en del av gruppen. I hela födelsekohorten ändrar hastigheten att börja försöka utfallet mer än en sänkning från 0,36 till 0,26.

Vi följer mödrar. De 1 092 är kvinnor som nådde exakt ett barn under 2012–16, varken hade försökt igen eller blivit gravida tre år senare och fortfarande var kvar. Vid sista kvartalsmätningen före treårsdagen hade både kvinnan och hennes partner öppna planer. Det är samma urval som i [föregående prov](nastaforsok.md). I 47 fall fanns minst en tidigare beslutssituation med en annan partner. En öppen plan betyder att man inte har valt stopp eller paus vid mättillfället. Viljan att agera just nu bedöms separat.

## Vad hände under de tre åren?

Modellen väntar minst sex månader efter födseln. Vi mätte de följande 30 månaderna hos varje kvinna och klippte kvartalen vid båda tidsgränserna.

| Tid med möjlighet att börja försöka | Ett barn | Två barn, motsvarande urval |
|---|---:|---:|
| Ingen tid | 385 | 63 |
| Delar av perioden | 445 | 177 |
| Hela perioden | 262 | 129 |
| Totalt | 1 092 | 369 |

| Hur tiden fördelades i genomsnitt | Ett barn, månader | Två barn, månader |
|---|---:|---:|
| Utanför gemensam prövning, bland annat tid utan partner | 0,99 | 1,46 |
| Någon hade pausat eller valt stopp | 2,39 | 2,42 |
| Modellens åldersregel stängde för planerade försök | 0,76 | 1,14 |
| Enbart modern under beredskapströskeln | 2,99 | 2,37 |
| Enbart partnern under beredskapströskeln | 6,95 | 2,75 |
| Båda under tröskeln | 2,19 | 1,04 |
| Alla villkor uppfyllda, inget försök hann börja | **13,73** | **18,82** |

Raderna summerar till 30 månader före avrundning. Vi räknar varje tidsdel en gång i tabellens ordning. Åldersregeln gäller det planerade beslutet och ska hållas isär från den biologiska möjligheten att bli gravid. Att enbart partnerns beredskap oftare underskrider tröskeln är ett resultat av regelverket och urvalet. Det belägger ingen motsvarande könsskillnad i Sverige.

I [beslutsregeln](../nativity/flow_events.py) avgör den lägre av de bådas beredskap om paret når tröskeln. Grundsannolikheten på årsbasis för att börja försöka är 0,78 gånger denna lägre beredskap. När villkoren är uppfyllda dras en väntetid. Om den ligger utanför den återstående delen av kvartalet görs en ny bedömning nästa kvartal. Ett par kan därför ha varit redo varje gång och ändå aldrig ha kommit igång. Exempelvis ger oförändrad gemensam beredskap på 0,40 en årssannolikhet på 31,2 %. Vid 30 månaders oavbruten möjlighet återstår då cirka 39 % sannolikhet att fortfarande vänta, givet att inget annat ändras.

### Samma kvinnor och samma slumptal

- En tröskel på 0,26 skulle ge minst en möjlighet för ytterligare **135 av 385** som tidigare saknade en. För 250 skulle inte heller den räcka. För 232 av de 445 med möjligheter under delar av perioden tillkommer mer tid. Att få en möjlighet garanterar inget försök.
- Om försöksintensiteten fördubblas halveras varje dragen väntetid vid oförändrade villkor. För **404 av 1 092** skulle minst en sådan väntetid rymmas före kvartalets slut och treårsdagen. Bland dem som uppfyllde villkoren under alla 30 månader gäller det 198 av 262.
- När vi i stället följer den oförändrade modellen till åtta år har **784** av de 1 092 börjat försöka, **646** blivit gravida och **489** fött igen. 46 har avlidit eller utvandrat före ny födsel. Bland 369 motsvarande tvåbarnsmödrar är antalen 213, 145, 101 och 15.

Dessa beräkningar använder den ursprungliga historiken fram till ett möjligt första ändrat beslut. De säger inget säkert om vilka som föder om hela befolkningens beteende ändras. [Sammanställning av väntetider](waiting66.csv) innehåller tid i månader per kvinna och antal kvinnor per grupp. Never, intermittent och full avser tid med samtliga villkor uppfyllda. Different anger en annan partner vid minst en prövning, faster en tidigare möjlig start och low minst en möjlighet vid 0,26.

## Motprov i hela befolkningen

Här följer vi alla som nådde respektive barnantal 2012–16. Förstfödslarna styrs direkt med svenska års- och ålderskvoter. Tabellen visar andelen med nytt försök, graviditet eller ny födsel inom tre år. Kvinnor som avlider eller utvandrar före nästa födsel ligger kvar i nämnaren. Försök och graviditet kan uppträda i olika ordning.

| Regel | Försök efter ett | Gravid efter ett | Fött igen efter ett | Försök efter två | Gravid efter två | Fött igen efter två |
|---|---:|---:|---:|---:|---:|---:|
| Referens 0,36 | 48,4 % | 32,4 % | 17,7 % | 29,0 % | 19,4 % | 9,6 % |
| Tröskel 0,26 | 50,3 % | 33,3 % | 18,1 % | 31,0 % | 19,9 % | 10,3 % |
| Tröskel 0,46 | 41,6 % | 28,8 % | 15,8 % | 21,5 % | 17,6 % | 9,5 % |
| Halv försöksintensitet | 31,7 % | 21,4 % | 10,4 % | 18,8 % | 12,3 % | 6,0 % |
| Dubbel försöksintensitet | 63,0 % | 44,1 % | 25,6 % | 40,8 % | 28,2 % | 15,9 % |
| 0,26 enbart för 1→2 | 50,2 % | 33,7 % | 17,1 % | 28,2 % | 20,1 % | 9,6 % |
| Dubbel intensitet enbart för 1→2 | 62,2 % | 44,5 % | **26,3 %** | 29,3 % | 20,1 % | 10,1 % |

**Tröskeln** påverkar när ett par får börja försöka. Sänkningen för båda övergångarna ger +0,44 ± 1,83 procentenheter fler nya födslar efter ett barn och +0,70 ± 1,93 efter två. Ingen av skillnaderna är tydlig vid två standardfel. En lägre tröskel släpper in fler par med låg beredskap, som fortfarande har en låg försöksintensitet. Det finns också en motverkande regel. När ett par är redo men måste vänta till nästa kvartal körs ingen oplanerad befruktning i det steget. Andelen med minst en sådan graviditet efter två barn blir 3,6 % vid tröskel 0,26, 4,3 % vid 0,36 och 6,2 % vid 0,46. Detta är en möjlig konstruktionseffekt att pröva separat.

**Intensiteten** styr hur snabbt ett första eller förnyat försök inleds när villkoren är uppfyllda. Den styr varken samlagsfrekvens eller chans till graviditet under ett pågående försök. Dubbel intensitet för båda övergångarna ger +7,95 ± 1,95 procentenheter fler nya födslar efter ett barn och +6,33 ± 1,99 efter två. Om enbart 1→2 ändras blir skillnaderna +8,58 ± 1,83 och +0,54 ± 2,15.

**Sammansättningen ändras också.** När bara vägen till andra barnet går snabbare ökar gruppen som når två barn under 2012–16 från 1 616 till 2 014. Av dem föder 204 i stället för 155 igen inom tre år. Antalet kan alltså öka även om andelen knappt ändras. Tvillingar vid första födseln går direkt till gruppen med två barn. Därför kan också antalet nya ettbarnsmödrar variera något trots låsta förstfödslar.

[Fullständiga förlopp och parade skillnader efter 1, 2, 3, 5 och 8 år](stages66.csv)

## Håller förändringarna mot Sveriges utfall?

I huvudprovet viktas förloppen till exakt svenskt antal förstfödda per år och ålder enligt [SPEC-063](forstfodda.md). Här räknas barn efter ordning, även vid flerbörd. Årsfelet är medelvärdet av de absoluta avvikelserna 2020–24, i antal barn per år.

| Regel | Andra, ändring 2016–24 | Tredje, ändring 2016–24 | Årsfel andra | Årsfel tredje |
|---|---:|---:|---:|---:|
| Sverige | −5 870 | −3 758 | | |
| Referens | +1 522 | +1 973 | 2 676 | 1 692 |
| Tröskel 0,26 | −3 134 | +1 338 | 2 730 | 1 493 |
| Tröskel 0,46 | −607 | +931 | 3 904 | 1 765 |
| Halv intensitet | +9 111 | −2 123 | 9 339 | 5 103 |
| Dubbel intensitet | −4 891 | +341 | 2 624 | 4 938 |
| 0,26 enbart för 1→2 | −1 508 | +2 438 | 2 828 | 1 093 |
| Dubbel intensitet enbart för 1→2 | −3 653 | +1 217 | 2 611 | 2 313 |

Den till synes goda träffen på andra barn vid dubbel intensitet i båda stegen har flera problem.

- I huvudprovet är förändringen −4 891 ± 3 744 för andra barnet men +341 ± 3 372 för tredje. Den parade skillnaden mot referensen är −6 413 ± 4 160 respektive −1 633 ± 3 385. År 2024 blir det 18 404 tredje barn mot Sveriges 12 813. I provet där första barn föds direkt är förändringen för andra barnet bara −316 ± 4 644.
- För medelåren 2016–18 mot 2022–24 minskar Sverige med 4 773 andra och 3 131 tredje barn per år. Huvudprovet med dubbel intensitet ger −3 069 respektive +266. Vid ändring enbart för 1→2 blir det −2 777 och +1 500.
- Vid omstart 2020 ger **alla sju varianter** fler andrabarn 2024 än 2021, mellan +10 483 och +22 133 mot Sveriges −5 763. Dubbel intensitet enbart för 1→2 ger +18 715 andra och −3 012 tredje mot Sveriges −3 392 tredje. Att den sista siffran ligger nära räcker inte för att godkänna versionen.

### Hur ofta föds nästa barn per kvinnoår?

För att kunna mäta verklig tid med ett respektive två barn använder vi den direkt styrda befolkningen. Frekvenserna gäller 2024 per 1 000 kvinnoår vid föregående barnantal.

| Variant | Andra | Fel i kvinnoår med ett barn | Tredje | Fel i kvinnoår med två barn |
|---|---:|---:|---:|---:|
| Sverige, HFD | 121,2 | | 23,6 | |
| Referens | 96,9 | +13,7 % | 33,6 | −31,9 % |
| Dubbel intensitet | 129,2 | −1,8 % | 43,7 | −32,0 % |
| Dubbel intensitet enbart för 1→2 | 111,7 | −3,7 % | 33,5 | −25,6 % |

**Slutsats.** En kortare väntan på försöksstart efter första barnet är värd att pröva vidare. När samma ändring görs efter andra barnet förstärks överskottet på tredje barn per kvinnoår. Modellen får fortfarande fel utveckling efter omstart. Inget av försöken ger underlag för att ange hur stor del av den verkliga nedgången som orsakats av väntan. Standardreglerna ligger kvar.

**Nästa prov.** Variera tiden till försök efter första barnet med tiden sedan förlossningen. Håll beslutet efter andra barnet separat. Kontrollera samtidigt om vägen till oplanerad graviditet ska kunna vara aktiv under väntan på planerade försök. Jämför först med data om försök och graviditeter om sådana kan erhållas. [Biologisk variation mellan individer och parkombinationer](parfertilitet.md) behöver ett eget prov efter försöksstart.

## Underlag och reproduktion

504 försök med 24 gemensamma frön 701–724, 5 000 personer, fyra tidssteg per år och den oförändrade referensstarten från [SPEC-065](nastaforsok.md). Vi varierade en regel åt gången vid ett och två tidigare barn. Försöksintensiteten multipliceras på den kontinuerliga tidsskalan. För en årssannolikhet p ger dubbel intensitet 1 − (1 − p)². Intervallen är förutbestämda känslighetsprov. Alla modeller har samma biologiska parametrar och samma migration. Direkt styrning och omviktning har olika partnerurval och olika återkoppling till hushållen. Samma frön garanterar inte identiska liv när besluten ändras.

Samtliga 5 208 årsbalanser kontrollerades. Referensens årsdata återgavs oförändrade. I referensens omviktning lånar 6 655 av 619 074 första barn förlopp från närmaste ålder samma år. Alla direkta scenarier höll sina ålderskvoter. Skillnader beräknas före avrundning. ± anger två standardfel från simuleringen med ett frö utelämnat i taget. Vikterna och andelarna räknas om med samma utelämnade frö i paret. Osäkerhet om modellval och data ingår inte. Urvalet av väntande gäller bara referensen. Vid enskilda parameterändringar jämförs hela födelsekohorter.

[Årsnivåer](paths66.csv) · [Förändring, osäkerhet och årsmedelfel](contrasts66.csv) · [Exponering och frekvenser](rates66.csv). Original avser referens och rebuilt respektive variant. Low och high är lägre och högre tröskel, slow och fast är halv och dubbel intensitet. Suffixet _second begränsar ändringen till 1→2. Exact är omviktningen, live är direkt styrning.

[Svenska födda från Eurostat](eurostat61.csv) och [HFD. Human Fertility Database](https://www.humanfertility.org/Country/Country?cntr=SWE&lastUpdate=20250724), Max Planck Institute for Demographic Research (Germany) and Vienna Institute of Demography (Austria), hämtad 29 december 2026, Sverigeversion 24 juli 2025. Registerkälla SCB. HFD:s beräknade frekvenser och exponeringar har vägts samman enligt [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Metod och begränsningar för riskgrupperna](starthistorik.md). De svenska utfallen har tidigare granskats. Detta är en omprövning på kända serier.

Med Python 3.12 och [den lokala HFD-banken](starthistorik.md) körs provet till en ny katalog.

```powershell
$archive = "$env:USERPROFILE/Downloads/SWE (1).zip"
python -m nativity.decision_panel outputs/hfd64/derived outputs/replik66 --workers 16
python -m nativity.decision_report outputs/replik66 $archive
```

[Specifikation](../specs/SPEC-066.md) · [Metod](../adrs/ADR-040.md) · [Beslutstid](../nativity/decision_history.py) · [Körning](../nativity/decision_panel.py) · [Utvärdering](../nativity/decision_report.py)
