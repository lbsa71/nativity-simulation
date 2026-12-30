# Historisk återspelning från 1966

[Den sammanhängande återspelningen är nu förlängd till 2024](sverige69.md). Här följer de ursprungliga kontrollerna fram till 1999.

Nativity återspelar Sveriges observerade födslar, dödsfall, invandringar och utvandringar efter kön och uppnådd ålder. Ettårsprovet startar om från föregående observerade stock varje år. Den sammanhängande körningen startar en gång och använder sedan sina beräknade stockar. Årliga observationer efter öppningsåret används för jämförelse. Residualer visas som observerat minus beräknat. En negativ beräknad cell stoppar den sammanhängande körningen och ettårsproven fortsätter. [SPEC-031](../specs/031-historical-replay/specks.md) · [ADR-009](../adrs/ADR-009.md).

## Körda steg bakåt

| Första flödesår | Underlag och modellval | Beräknad folkmängd 1999 | Residual 1999 | Medelabsolut residual per ålders- och könscell 1999 |
| --- | --- | ---: | ---: | ---: |
| 1997 | Åldersfördelad migration i TAB1212 och åldrar 0–99 samt 100+. | 8 861 684 | −258 | 14,91 |
| 1974 | TAB1211 före 1997, med separat avstämning av bruttomigrationen. SCB:s befolkningsstatistik bygger helt på registret över totalbefolkningen från årsskiftet 1973/74. Åldrar 0–99 samt 100+. | 8 857 840 | +3 586 | 45,88 |
| 1968 | De första registeråren och en öppningsstock för 1967 där den äldsta redovisade gruppen är 95+. Samtliga år harmoniseras till 0–94 samt 95+. | 8 858 469 | +2 957 | 63,48 |
| 1967 | Tryckta bruttoflöden med ålder vid årets slut och observerad öppningsstock från 1966. Åldrar 0–94 samt 95+. | 8 860 364 | +1 062 | 75,21 |
| 1966 | Tryckta bruttoflöden med observerad öppningsstock från 1965, åldrar 0–94 samt 95+. Migrationens publicerade ålder tolkas här som ålder vid årets slut. | 8 861 936 | −510 | 79,76 |

Den observerade folkmängden var 8 861 426 i december 1999. Ändringen till 95+ bevarar 1967 års öppningsstock utan att tolka tomma äldre åldersrader som noll personer. Det absoluta medelfelet för rikets ettårsbalans var 2 697,83 personer 1968–1973 och 182,76 personer 1974–1990. Båda resultaten redovisar möjliga skillnader i täckning och registrering. [TAB5890:s åldersfotnot](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101A/BefolkningR1860N/) · [SCB:s kvalitetsdeklaration för 1997, avsnitt 5 och F](https://www.scb.se/contentassets/9299bfcd87ba4c828a8d46b4db49d67a/be0101_kd_1997_tj_200703.pdf#page=16).

**Motprov med finare ålder.** Start 1969 har en tillgänglig öppningsstock med 100+, men den sammanhängande körningen stannar 1984 med −4 män i gruppen 100+. Det är den första negativa cellen i den körningen. Den kvarvarande avvikelsen ska kunna granskas som ett resultat av de observerade flödena och hur de stämmer med stocken.

**Källskifte 1997.** TAB1212 ger 44 872 invandringar och 39 074 utvandringar. TAB4365 anger 44 818 respektive 38 543. Ettårsresidualen blir +152 med de åldersfördelade flödena och −325 med riksserien. Skillnaden mellan residualerna, 477 personer, följer av skillnaden i nettomigration. SCB beskriver att tabellerna som ursprungligen sammanställdes för kommunredovisning kan avvika från den officiella riksstatistiken, särskilt för migration. Registeraviseringar som ingår i stocken har också andra bryttider än flödena. Det fastställer ingen fördelning av justeringen per ålder och kön. Under 1998 och 1999 stämmer alla fyra bruttoflöden mellan de två uttagen. [SCB:s kvalitetsdeklaration, avsnitt 5.1 och 5.4](https://www.scb.se/contentassets/9299bfcd87ba4c828a8d46b4db49d67a/be0101_kd_1997_tj_200703.pdf#page=16) · [SCB:s samtida befolkningsstatistik för 1997, del 4](https://www.scb.se/hitta-statistik/statistik-efter-amne/befolkning-och-levnadsforhallanden/befolkningens-sammansattning-och-utveckling/befolkningsstatistik/produktrelaterat/Fordjupad-information/aldre-efterfragad-befolkningsstatistik/befolkningsstatistik-1991-2003/#1997).

## Kör om

Kör från projektroten med Python 3.12. De [frysta ålders- och könsraderna](scb-age-sex-1967-1999.csv) och [riksraderna](scb-national-1967-1999.csv) finns i repot. Körningarna verifierades med implementationen i Git-commit `f4f3c00` och Specks avslutade PLAN-031 i `adfc2b3`.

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

## Avstämning före 1968 med tryckta registeruppgifter

SCB redovisade överföringar till och från boken över obefintliga separat. Lägg dem som två egna flöden. Då balanserar riket varje år 1961–1967 från en enda öppningsstock i december 1960. I december 1967 blir slutstocken 7 892 774. För 1958–1960 återstår residualerna +472, −2 128 och −683 personer när samma överföringar ingår. Alla tre avvikelserna lämnas synliga.

För 1966 och 1967 transkriberades också de fyra bruttoflödena efter kön från årsvolymerna. Samtliga summerar till TAB4365. För 1966 är residualerna före registeröverföringarna −987 för män och −585 för kvinnor. För 1967 är de −1 301 och −594. De tryckta registeröverföringarna förklarar alla fyra residualer exakt. Könsstockarna kommer från TAB5890. [Folkmängdens förändringar 1966, tabell 4.11, 5.1, 7.7 och 7.10](https://share.scb.se/ov9993/data/historisk%20statistik/SOS%201911-%2FBefolkningsstatistik%2FFolkm%C3%A4ngdens%20f%C3%B6r%C3%A4ndringar%20%28SOS%29%201961-1966%2FBefolkning-Folkmangdens-forandringar-1966.pdf) · [Befolkningsförändringar 1967, del 3, tabell 4.6, 5.6, 7.8 och 7.11](https://share.scb.se/OV9993/Data/Historisk%20statistik/SOS%201911-/Befolkningsstatistik/Befolkningsf%C3%B6r%C3%A4ndringar/Befolkningsf%C3%B6r%C3%A4ndringar.%20Del%203%2C%20Hela%20riket%20%28SOS%29%201967-1990/Befolkning-Befolkningsforandringar-1967-Del-3.pdf).

Kör om från projektroten med de frysta [rikstalen](scb-national-1958-1967-adjustments.csv) och [könstalen](scb-sex-1966-1967-adjustments.csv).

```powershell
@'
import csv

def rows(path):
    with open(path, newline="", encoding="utf-8") as file:
        return [{key: int(value) for key, value in row.items()} for row in csv.DictReader(file)]

def change(row):
    return row["births"] - row["deaths"] + row["immigration"] - row["emigration"]

def register(row):
    return row["registry_in"] - row["registry_out"]

national = {row["year"]: row for row in rows("docs/scb-national-1958-1967-adjustments.csv")}
population = national[1961]["opening"]
for year in range(1961, 1968):
    row = national[year]
    population += change(row) + register(row)
    assert population == row["observed"], year
print(f"1961–1967: 7/7 national balances, final stock {population}")

by_sex = rows("docs/scb-sex-1966-1967-adjustments.csv")
for year in (1966, 1967):
    pair = [row for row in by_sex if row["year"] == year]
    assert {row["sex"] for row in pair} == {1, 2}
    for field in ("opening", "births", "deaths", "immigration", "emigration", "registry_in", "registry_out", "observed"):
        assert sum(row[field] for row in pair) == national[year][field], (year, field)
    for row in pair:
        assert row["opening"] + change(row) + register(row) == row["observed"], row
print("1966–1967: 4/4 year-sex balances")

earlier = [row["observed"] - row["opening"] - change(row) - register(row)
           for year, row in national.items() if year < 1961]
assert earlier == [472, -2128, -683]
print(f"1958–1960 remaining residuals: {earlier}")
'@ | python -
```

## Arkivsteget 1966–1967

De [frysta ettårsraderna](scb-age-sex-1965-1967.csv) innehåller folkmängden den 31 december 1965–1967 från TAB5890, med ålder 0–94 och 95+, samt födslar, dödsfall och båda bruttoflödena för migration 1966–1967. Födslar läggs i ålder 0 efter barnets kön. Dödsfall förs till årets ålder genom kalenderår minus födelseår. Migration hämtas ur kolumnerna för hela antalet. 1967 års migrations- och registertabeller anger ålder vid årets slut. 1966 års tabeller anger ålder utan uttrycklig referenstid. Körningen behandlar den publicerade åldern som årsslutsålder och jämför med en separat start 1967. Dödsfall och migration från 95 års ålder summeras till den öppna gruppen. [1966, tabell 4.11, 5.12, 7.7 och 7.12](https://share.scb.se/ov9993/data/historisk%20statistik/SOS%201911-%2FBefolkningsstatistik%2FFolkm%C3%A4ngdens%20f%C3%B6r%C3%A4ndringar%20%28SOS%29%201961-1966%2FBefolkning-Folkmangdens-forandringar-1966.pdf) · [1967, del 3, tabell 4.6, 5.6 (delen efter födelseår), 7.8 och 7.13](https://share.scb.se/OV9993/Data/Historisk%20statistik/SOS%201911-/Befolkningsstatistik/Befolkningsf%C3%B6r%C3%A4ndringar/Befolkningsf%C3%B6r%C3%A4ndringar.%20Del%203%2C%20Hela%20riket%20%28SOS%29%201967-1990/Befolkning-Befolkningsforandringar-1967-Del-3.pdf) · [SCB TAB5890 och åldersfotnot](https://statistikdatabasen.scb.se/api/v2/tables/TAB5890/metadata?lang=sv).

De [frysta registerraderna](scb-register-age-groups-1966-1967.csv) behåller de tryckta åldersgränserna för varje riktning. 1967 års tabell har 5–8 för överföring **från** registret och 5–9 **till** registret. Båda läggs hela i jämförelsegruppen 5–9. Inga överföringar tilldelas enskilda åldrar. De tryckta grupperna summerar till respektive köns hela registerflöde, så jämförelsegruppen 90+ har noll registeröverföringar. Åldersgrupperna kontrolleras för ett år i taget. Den sammanhängande registerjusterade balansen förs vidare efter kön.

Öppningsstock, slutstock, vart och ett av de fyra bruttoflödena samt båda registerflödena stämmer med samtliga fyra tidigare slutna könsbalanser och med riksbalanserna. Summerade ettårsflöden stämmer även med alla 156 tryckta åldersgruppssummor för in- och utvandring efter kön i de två årsvolymerna. 1967 års åldersstock stämmer cell för cell där serierna möts. Den registerjusterade körningen från december 1965 till december 1967 når den observerade stocken 7 892 774, med noll residual för båda könen båda åren. Åldersgruppernas absoluta residualer finns kvar och summeras nedan över 19 grupper per kön och år.

| År | Kön | Residual före register | Residual efter register | Summa absoluta gruppresidualer före → efter |
| --- | --- | ---: | ---: | ---: |
| 1966 | Män | −987 | 0 | 2 459 → 1 540 |
| 1966 | Kvinnor | −585 | 0 | 1 957 → 1 392 |
| 1967 | Män | −1 301 | 0 | 3 765 → 2 850 |
| 1967 | Kvinnor | −594 | 0 | 3 044 → 2 740 |

Den största kvarvarande gruppresidualen finns bland kvinnor 90+ båda åren, +360 år 1966 och −865 år 1967. Den sammanhängande bruttoåterspelningen når december 1999 från båda startåren utan negativa celler. Start 1966 ger ett mindre absolut riksfel och ett större genomsnittligt cellfel än start 1967. Det är två olika mått på överensstämmelse. [SPEC-033](../specs/SPEC-033.md) · [ADR-010](../adrs/ADR-010.md).

Kör från projektroten. JSON innehåller de verifierade räkningarna och gruppresidualerna i `archive_balances`, de två arkivstarterna och den ordinarie körningen från 1968 som kontroll. Räkningarna och de två arkivresultaten återskapades med de frysta indata och implementationen från Git-commit `d74aa3f`.

```powershell
python -m nativity.historical_archive
```

## Nästa steg mot tidigare år

Börja med 1965 års arkivvolym och 1964 års observerade öppningsstock. Kontrollera de fyra bruttoflödena och båda registerflödena mot riks- och könsbalansen före ett nytt ålderssteg. Undersök 1966 års referenstid för migration och jämför stockuppgifterna för äldre åldrar kring 1966–1967 med samtida källor. Fortsätt därefter genom de slutna riksbalanserna ned till 1961. Utred residualerna 1958–1960 innan nästa sammanhängande etapp mot 1950. [Folkmängdens förändringar 1961–1966](https://www.scb.se/hitta-statistik/aldre-statistik/innehall/sveriges-officiella-statistik-sos/befolkningsstatistik-19112001/folkmangdens-forandringar-19611966/).
