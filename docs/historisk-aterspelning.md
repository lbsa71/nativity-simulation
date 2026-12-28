# Historisk återspelning från 1968

Nativity återspelar Sveriges observerade födslar, dödsfall, invandringar och utvandringar efter kön och uppnådd ålder. Ettårsprovet startar om från föregående observerade stock varje år. Den sammanhängande körningen startar en gång och använder sedan sina beräknade stockar. Årliga observationer efter öppningsåret används för jämförelse. Residualer visas som observerat minus beräknat. En negativ beräknad cell stoppar den sammanhängande körningen och ettårsproven fortsätter. [SPEC-031](../specs/031-historical-replay/specks.md) · [ADR-009](../adrs/ADR-009.md).

## Körda steg bakåt

| Första flödesår | Underlag och modellval | Beräknad folkmängd 1999 | Residual 1999 | Medelabsolut residual per ålders- och könscell 1999 |
| --- | --- | ---: | ---: | ---: |
| 1997 | Åldersfördelad migration i TAB1212 och åldrar 0–99 samt 100+. | 8 861 684 | −258 | 14,91 |
| 1974 | TAB1211 före 1997, med separat avstämning av bruttomigrationen. SCB:s befolkningsstatistik bygger helt på registret över totalbefolkningen från årsskiftet 1973/74. Åldrar 0–99 samt 100+. | 8 857 840 | +3 586 | 45,88 |
| 1968 | De första registeråren och en öppningsstock för 1967 där den äldsta redovisade gruppen är 95+. Samtliga år harmoniseras till 0–94 samt 95+. | 8 858 469 | +2 957 | 63,48 |

Den observerade folkmängden var 8 861 426 i december 1999. Ändringen till 95+ bevarar 1967 års öppningsstock utan att tolka tomma äldre åldersrader som noll personer. Det absoluta medelfelet för rikets ettårsbalans var 2 697,83 personer 1968–1973 och 182,76 personer 1974–1990. Båda resultaten redovisar möjliga skillnader i täckning och registrering. [TAB5890:s åldersfotnot](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101A/BefolkningR1860N/) · [SCB:s kvalitetsdeklaration för 1997, avsnitt 5 och F](https://www.scb.se/contentassets/9299bfcd87ba4c828a8d46b4db49d67a/be0101_kd_1997_tj_200703.pdf#page=16).

**Motprov med finare ålder.** Start 1969 har en tillgänglig öppningsstock med 100+, men den sammanhängande körningen stannar 1984 med −4 män i gruppen 100+. Det är den första negativa cellen i den körningen. Den kvarvarande avvikelsen ska kunna granskas som ett resultat av de observerade flödena och hur de stämmer med stocken.

**Källskifte 1997.** TAB1212 ger 44 872 invandringar och 39 074 utvandringar. TAB4365 anger 44 818 respektive 38 543. Ettårsresidualen blir +152 med de åldersfördelade flödena och −325 med riksserien. Skillnaden mellan residualerna, 477 personer, följer av skillnaden i nettomigration. SCB beskriver att tabellerna som ursprungligen sammanställdes för kommunredovisning kan avvika från den officiella riksstatistiken, särskilt för migration. Registeraviseringar som ingår i stocken har också andra bryttider än flödena. Det fastställer ingen fördelning av justeringen per ålder och kön. Under 1998 och 1999 stämmer alla fyra bruttoflöden mellan de två uttagen. [SCB:s kvalitetsdeklaration, avsnitt 5.1 och 5.4](https://www.scb.se/contentassets/9299bfcd87ba4c828a8d46b4db49d67a/be0101_kd_1997_tj_200703.pdf#page=16) · [SCB:s samtida befolkningsstatistik för 1997, del 4](https://www.scb.se/hitta-statistik/statistik-efter-amne/befolkning-och-levnadsforhallanden/befolkningens-sammansattning-och-utveckling/befolkningsstatistik/produktrelaterat/Fordjupad-information/aldre-efterfragad-befolkningsstatistik/befolkningsstatistik-1991-2003/#1997).

## Kör om

Kör från projektroten med Python 3.12. De [frysta ålders- och könsraderna](scb-age-sex-1967-1999.csv) och [riksraderna](scb-national-1967-1999.csv) finns i repot.

```powershell
python -m nativity.historical_replay --start-year 1997 --end-year 1999
python -m nativity.historical_replay --start-year 1974 --end-year 1999
python -m nativity.historical_replay --start-year 1968 --end-year 1999
python -m nativity.historical_replay --start-year 1969 --end-year 1999
```

Kommandot skriver JSON. Det fjärde kommandot returnerar status 1 och visar stoppåret. Samtliga körningar redovisar klassificerade flöden minus rikets flöden i `flow_differences` och rikets egen balans i `national_residual`. Ettårs- och kontinuerliga jämförelser innehåller beräknad folkmängd, signerad residual och medelabsolut fel över ålders- och könsceller. Dokumentets siffror använder hela utskriften från respektive körning. Byt indata via `--age-data` och `--national-data` när ett nytt källsteg är färdigt.

## SCB-uttag och normalisering

Uttagen använder SCB:s JSON-stat i PxWeb API v2 med `lang=sv` och de angivna `valueCodes`. Ålder och kön är de publicerade kategorierna. Befolkningsstocken avser 31 december. Födslar läggs i ålder 0 efter barnets kön. Dödsfall och båda migrationstalen avser uppnådd ålder under året. Tabellernas rikskod `00` används där region finns. Ingen omviktning görs för att passa rikstotalerna.

| Serie | Version | Urval |
| --- | --- | --- |
| [TAB5890, befolkning](https://statistikdatabasen.scb.se/api/v2/tables/TAB5890/metadata?lang=sv) | `2025-02-21T07:00:00Z` | `Tid=1967…1999`, `Alder=*`, `Kon=1,2`, `ContentsCode=0000053A`. Åldersraden 95 kodas `95+` för 1967 enligt fotnot. De publicerade stockarna från 1968 har gruppen `100+`. |
| [TAB1264, födslar](https://statistikdatabasen.scb.se/api/v2/tables/TAB1264/metadata?lang=sv) | `2025-02-21T07:00:00Z` | `Tid=1968…1999`, `Region=00`, `AlderModer=tot`, `Kon=1,2`, `ContentsCode=BE0101E2`. |
| [TAB959, dödsfall](https://statistikdatabasen.scb.se/api/v2/tables/TAB959/metadata?lang=sv) | `2025-02-21T07:00:00Z` | `Tid=1968…1999`, `Region=00`, `Alder=*`, `Kon=1,2`, `ContentsCode=BE0101D8`. |
| [TAB1211, migration](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101J/Flyttningar/) | `1997-02-05T10:04:00Z` | `Tid=1968…1996`, `Region=00`, `Alder=*`, `Kon=1,2`, `ContentsCode=BE0101C3,BE0101C4`. Tabellen inkluderar överföringar till och från obefintligregistret. |
| [TAB1212, migration](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101J/Flyttningar97/) | `2025-02-21T07:00:00Z` | `Tid=1997…1999`, `Region=00`, `Alder=*`, `Kon=1,2`, `ContentsCode=BE0101AX,BE0101AY`. |
| [TAB4365, riksserien](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101G/BefUtvKon1749/) | `2026-02-24T07:00:00Z` | `Tid=1967…1999`, `Kon=1+2`, `ContentsCode=000000LV,0000001H,0000001F,000000LX,0000001G`. |

Årtalsintervallen skrivs som kommaseparerade årskoder i API-anropet. De frysta åldersraderna har en stock för vart och ett av 33 år och fyra bruttoflöden för de 32 återspelningsåren. Samtliga 33 summerade stockar stämmer med riksserien. Åldersraden `tot` används inte som en extra cell. För 1967 används den publicerade 95-årsraden som öppen grupp och de ej redovisade äldre raderna utelämnas. För senare år samlas eventuella stockrader från 100 år och uppåt i `100+`. Flöden för öppningsåret behövs inte i åldersuttaget.

## Nästa steg mot tidigare år

Pröva först 1967 års samtida riksvolym och serien för 1961–1966. Fastställ om båda bruttoflödena publiceras per kön och med tillräckligt jämförbar ålder för att kunna åldra stocken ett år. Om en källa bara har femåriga åldersgrupper eller ålder vid händelsen behövs en dokumenterad metod för att jämföra den med årets slut. Kör under tiden den upplösning som faktiskt stöds. Gå därefter vidare mot 1950, med folkräkningarna som kontrollpunkter och separat kontroll av vilka döds- och födelseserier som kan kopplas till stocken. [SCB:s riksvolymer 1967–1990](https://www.scb.se/hitta-statistik/statistik-efter-amne/befolkning-och-levnadsforhallanden/befolkningens-sammansattning-och-utveckling/befolkningsstatistik/produktrelaterat/Fordjupad-information/aldre-efterfragad-befolkningsstatistik/befolkningsforandringar-1967-1990/) · [Folkmängdens förändringar 1961–1966](https://www.scb.se/hitta-statistik/aldre-statistik/innehall/sveriges-officiella-statistik-sos/befolkningsstatistik-19112001/folkmangdens-forandringar-19611966/).
