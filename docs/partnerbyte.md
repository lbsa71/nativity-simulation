# När samma två personer får barn med andra

**Det händer även när all bestående variation följer individerna.** En separat effekt för just paret förstärker mönstret i ett kontrollerat räkneprov. Med lika stor total variation ser vi ingen säker skillnad i hur ofta ettbarns- och tvåbarnsmödrar får nästa barn i befolkningsmodellen. Ingen variant återger den svenska nedgången för både andra och tredje barnet.

## Vad följer med vid ett partnerbyte?

[Modellen](../nativity/fecundability.py) ger varje person ett bestående värde. En valfri del beror på vilka två som träffas. Om A och B återförenas får de tillbaka sitt gemensamma värde. Vid A+C finns A:s egen del kvar. Värdena beräknas från körningens frö och identiteterna, oberoende av ordningen mellan partnerna. De sammanfattar okända skillnader. Vi har inga genotyper och kan inte tillskriva resultaten genetik. Se [forskningsbakgrund och kunskapsluckor](parfertilitet.md).

För en åldersjusterad månadssannolikhet p för naturlig befruktning används p + p(1−p)s. Poängen s summerar två slumptecken per aktiv komponent, vart och ett gånger komponentens vikt. Individtecknen följer varsin person. Partecknen följer kombinationen. För slumpmässiga nya par med samma åldrar och beteende blir första månadens sannolikhet i genomsnitt oförändrad. De som väntar länge får en annan fördelning av s.

| Scenario | Individ | Extra individ | Par |
|---|---:|---:|---:|
| Referens, control | 0 | 0 | 0 |
| Individ, individual | 0,20 | 0 | 0 |
| Svag pareffekt, mild | 0,20 | 0 | 0,10 |
| Lika spridning på individer, matched | 0,20 | 0,20 | 0 |
| Pareffekt, pair | 0,20 | 0 | 0,20 |

De sista två raderna har exakt samma fördelning för ett nytt slumpmässigt par. Det gör att vi kan skilja var variationen sitter från hur stor den är. Alla vikter är antaganden i ett känslighetsprov. Standardkörningen behåller referensen. För att aktivera parscenariot sätts `fecundability` till `{"individual": 0.2, "pair": 0.2}`. Ändringen gäller naturlig befruktning i par både vid försök och utan planerade försök. Den ändrar inte direkt försöksstart, behandling, graviditetsförlust, abort eller tilldelade förstfödslar.

## Lika lång tid att försöka

[Det kontrollerade provet](../nativity/partner_controls.py) räknar igenom samtliga profiler för fyra personer. Åldrarna hålls vid 30 respektive 32 år. Varje par börjar med i genomsnitt 9,83 % chans första månaden. Efter tolv månaders försök utan graviditet viktas varje ursprunglig kombination med sannolikheten för just den historiken. Vi låter sedan alla försöka direkt och lika länge, tillsammans eller med varsin slumpmässig ny partner. En återförening utan förlorad tid motsvarar samma par.

| Efter ett år utan graviditet | Graviditet nästa år, samma par | Graviditet nästa år, ny partner per person | Båda får barn med andra inom två år |
|---|---:|---:|---:|
| Referens | 71,11 % | 71,11 % | 42,18 % |
| Individ | 66,31 % | 68,00 % | 38,76 % |
| Svag pareffekt | 64,99 % | 67,61 % | 38,27 % |
| Lika spridning på individer | 60,93 % | 64,66 % | 35,10 % |
| Pareffekt | 60,93 % | 66,40 % | 36,78 % |

Sista kolumnen kräver för vardera personen att den första graviditeten börjar inom 15 månader och leder till levande födsel nio månader senare. Här ingår inga nya försök efter en förlust eller abort. [Alla tidpunkter och historiker](scenarios67.csv).

**Urvalet spelar stor roll.** Bland dem som väntat ett år är låga värden överrepresenterade. Även med enbart individuella skillnader kan en ny partner därför höja genomsnittet med 3,73 procentenheter. Med pareffekt blir ökningen 5,48. Pareffekten tillför därmed 1,75 procentenheter vid samma spridning. För att båda ska få barn med andra är skillnaden 1,68 procentenheter.

**Motprovet vänder riktningen.** Utan urval på tidigare resultat är årschansen 68,08 % med både samma och ny partner i parscenariot. Efter en tidigare gemensam graviditet inom ett års försök som lett till barn är den 71,43 % med samma och 68,86 % med ny partner. Efter två sådana födslar är den 73,79 respektive 69,47 %. Gemensamma framgångar gör höga parvärden vanligare i urvalet. Provet säger inget om hur lång tid det tar att träffa en ny partner i verkligheten.

## Hur ofta händer det i simulerade liv?

Här får även förstfödslarna uppstå fritt. Vi följer varje pars första registrerade försöksstart 2012–2016 under åtta år. Ingen av personerna hade då tidigare barn i simuleringen. Historiken före invandring kan vara ofullständig. Året utan graviditet kan innehålla avbrott i försöken.

| Händelse | Lika spridning på individer | Pareffekt |
|---|---:|---:|
| Ursprungliga par | 4 546 | 4 540 |
| Fortfarande ihop och kvar utan gemensam graviditet efter ett år | 1 713 | 1 724 |
| Därav kvar tillsammans hela tiden | 1 178 | 1 185 |
| Därav dödsfall eller utvandring före separation | 226 | 245 |
| Därav separerade | 309 | 294 |
| Separerade utan gemensamt barn under åtta år | 142 | 127 |
| Av dessa började båda försöka med andra senast år sex | 8 | 6 |
| Båda fick barn med sina nya försöksparter inom två år från respektive start | 1 | 2 |

I parscenariot var första händelsen under första året gemensam graviditet för 2 653 par, separation för 95 och utträde för 68. Bland de 1 185 som stannade tillsammans efter det första resultatlösa året fick 882 gemensamma barn. Av de 294 separerade hade 167 någon gång fått gemensamt barn under observationstiden. Av alla 294 hade båda träffat andra i 57 fall och båda börjat försöka med andra i tio fall senast år sex. I fyra fall blev båda nya paren gravida inom två år från respektive nya försöksstart.

[Alla ursprungliga par och delgruppen utan tidigare barn](former67.csv). Antalet utan gemensamma barn är separated minus original_birth. Vi kontrollerade även den snävare gruppens nya försök och födslar genom en separat genomgång av båda personernas händelser och graviditetsdatum. **Ett respektive två fall räcker inte för att avgöra vilken modell som stämmer bäst.** De få som båda hinner försöka igen är ett starkt urval.

## Nästa födsel med svenska förstfödslar låsta

Vi följer alla som efter en förlossning 2012–2016 har ett eller två barn. En första tvillingfödsel ger inträde vid två barn. Utfallet är nästa förlossning. Även de som aldrig börjar försöka och de som lämnar simuleringen finns kvar i nämnaren.

| Scenario | 1→2 inom 3 år | 2→3 inom 3 år | 1→2 inom 8 år | 2→3 inom 8 år |
|---|---:|---:|---:|---:|
| Referens | 17,67 % | 9,59 % | 59,52 % | 32,18 % |
| Individ | 16,90 % | 9,93 % | 57,43 % | 33,12 % |
| Svag pareffekt | 16,48 % | 10,98 % | 56,97 % | 33,95 % |
| Lika spridning på individer | 17,00 % | 11,16 % | 55,55 % | 34,26 % |
| Pareffekt | 16,98 % | 9,93 % | 56,55 % | 32,43 % |
| Pareffekt minus lika spridning, procentenheter | −0,03 ± 2,02 | −1,23 ± 2,48 | +1,00 ± 2,90 | −1,83 ± 3,69 |

Jämfört med den enklare individmodellen är skillnaderna efter tre år +0,08 ± 1,83 och +0,01 ± 2,00 procentenheter. [Hela förloppet](stages67.csv) och [parvisa skillnader](effects67.csv). ± betyder två standardfel från simuleringen, beräknade före avrundning genom att lämna ute samma frö i båda scenarierna i taget. Osäkerhet om parametrar och datakällor tillkommer.

### När försöket gäller en annan medförälder

Vi tar första försöket i par inom fem år från förlossningen, före en annan graviditet eller behandlingsstart. Tabellen visar födsel med just den försökspartern inom 24 månader från försöksstart.

| Modell och övergång | Samma far som tidigare | Annan far |
|---|---:|---:|
| Lika spridning, 1→2 | 935/1 837 (50,9 %) | 70/130 (53,8 %) |
| Pareffekt, 1→2 | 982/1 881 (52,2 %) | 47/112 (42,0 %) |
| Lika spridning, 2→3 | 245/555 (44,1 %) | 13/34 (38,2 %) |
| Pareffekt, 2→3 | 226/519 (43,5 %) | 16/45 (35,6 %) |

[Full fördelning](partners67.csv) med okänd tidigare far, andra graviditeter eller behandling först, utträde och utebliven start. Partnerbyten är få och grupperna kan skilja sig i ålder, tidigare utfall och väntetid. En påtvingad första födsel säger dessutom inget om parets tidigare chans till graviditet. Det går därför inte att tolka skillnaderna som orsakade av partnerbytet.

## Prövning mot Sverige

Vi viktar de fria förloppen så att antalet förstfödda stämmer exakt per år och moderns ålder. Vid tomma åldersgrupper lånas förlopp från närliggande ålder. Här räknas barn efter ordningsnummer, inklusive flerbörder. MAE är genomsnittlig absolut årsavvikelse i antal barn 2020–2024.

| Scenario | Ändring andra barn 2016–2024 | Ändring tredje barn | MAE andra | MAE tredje |
|---|---:|---:|---:|---:|
| Sverige | −5 870 | −3 758 | — | — |
| Referens | +1 522 | +1 973 | 2 676 | 1 692 |
| Individ | +141 | +2 211 | 2 498 | 2 114 |
| Svag pareffekt | +2 398 | +1 168 | 2 526 | 1 382 |
| Lika spridning på individer | +2 088 | +2 289 | 3 006 | 1 221 |
| Pareffekt | +1 986 | +616 | 4 307 | 1 612 |

Vid samma spridning ändrar pareffekten utvecklingen med −101 ± 6 376 andra och −1 673 ± 4 450 tredje barn. Treårsmedel 2016–2018 mot 2022–2024 ger −835 och +988 i parscenariot mot −4 773 och −3 131 i Sverige. Omstart 2020 ger +17 840 och −5 284 mellan 2021 och 2024 mot svenska −5 763 och −3 392. Startvillkoren spelar fortfarande stor roll.

Direkt styrning av förstfödslarna i hushållen ger +1 027 och −2 371 för 2016–2024 i parscenariot. År 2024 ger modellen 87,2 andra och 34,6 tredje barn per 1 000 kvinnoår i respektive riskgrupp. HFD ger 121,2 och 23,6. Referensen ger 96,9 och 33,6. Exponeringen i parscenariot ligger 18,1 % för högt vid ett barn och 34,0 % för lågt vid två. Vi behåller därför pareffekten som valbart scenario. För att skatta den behövs uppgifter om båda personernas försökstid, relationer och utfall även när det aldrig blev något barn.

[Årsnivåer](paths67.csv) · [Förändringar och fel](contrasts67.csv) · [Jämförelser med individmodellerna](paired67.csv) · [Exponering och frekvenser](rates67.csv). I de två första filerna är original referensen och rebuilt respektive variant. I jämförelsefilen anger reference vilken individmodell som är original. Exact är omviktning och live direkt styrning.

## Reproduktion och underlag

360 körningar med 5 000 personer vid start, 24 gemensamma frön 701–724, fyra tidssteg per år och kontinuerlig händelsetid. Samma viktade start, migration och sex månaders syskonväntan som i [tidigare prov](nastaforsok.md). Inga parametrar passades till utfallen. Alla 3 720 årsbalanser kontrollerades. Referensens årsresultat återgavs och startens föräldrar verifierades i ytterligare 24 körningar. Profiler skattas inte från barn som fötts före starten. Svenska serier har granskats tidigare och utgör ingen ny oberoende kontrollperiod.

[Svenska födda från Eurostat](eurostat61.csv) och [HFD. Human Fertility Database](https://www.humanfertility.org/Country/Country?cntr=SWE&lastUpdate=20250724), Max Planck Institute for Demographic Research (Germany) and Vienna Institute of Demography (Austria), Sverigeversion 24 juli 2025, hämtad 29 december 2026. Registerkälla SCB. HFD:s exponeringar och frekvenser har vägts samman enligt [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Startdata och begränsningar](starthistorik.md).

Med Python 3.12 och den lokala HFD-banken körs följande till en ny katalog. Endast sammanställningar publiceras.

```powershell
$archive = "$env:USERPROFILE/Downloads/SWE (1).zip"
python -m nativity.fecundity_panel outputs/hfd64/derived outputs/replik67 --workers 16
python -m nativity.fecundity_openings outputs/hfd64/derived outputs/replik67 --workers 16
python -m nativity.fecundity_report outputs/replik67 $archive
```

[Specks](../specs/SPEC-067.md) · [Metodbeslut](../adrs/ADR-041.md) · [Uppföljning](../nativity/partner_follow.py) · [Utvärdering](../nativity/fecundity_report.py)
