# Svensk befolkningsbalans · körd källkontroll

Den nationella årsbalansen kan återspelas exakt för 2013–2024 från den observerade stocken i december 2012, publicerade födslar, dödsfall, invandringar och utvandringar samt SCB:s separat publicerade justeringsposter. Det prövar källornas bokföring och enheter. I en förklarande modell ska födslar och andra modellerade flöden vara prediktioner i valda testår.

## Källor och reproducerbart urval

- Uttaget från TAB4365 använder rikets redovisade total `Kon=1+2` för stock vid årets slut och de fyra bruttoflödena. Råsvarets källversion är `2026-02-24T07:00:00Z` och dess SHA-256 är `d9f9ca8f988c03deb9970181a1f6bede180cf6275060fc3a486cc0e940616d43`. Bland alla år i svaret hade 1875–2025 kompletta balansrader. Tidigare rader med saknade flöden lämnades öppna. [SCB TAB4365 och fotnoter](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101G/BefUtvKon1749/) · [Exakt API-uttag](https://statistikdatabasen.scb.se/api/v2/tables/TAB4365/data?lang=sv&valueCodes%5BKon%5D=1%2B2&valueCodes%5BContentsCode%5D=000000LV%2C0000001H%2C0000001F%2C000000LX%2C0000001G&valueCodes%5BTid%5D=%2A).
- Justeringsposten för varje år 2013–2024 kommer från tabellen i SCB:s kvalitetsdeklaration §5.4. Den omfattar i huvudsak föregående års händelser som hunnit påverka den nya stocken, och inkluderar rättningar. För 2021 beskrev SCB en ovanligt stor effekt av sent registrerad invandring. [SCB:s kvalitetsdeklaration, s. 22](https://www.scb.se/contentassets/9299bfcd87ba4c828a8d46b4db49d67a/be0101_-kd_2025.pdf#page=22) · [SCB:s årsresultat 2021](https://www.scb.se/hitta-statistik/statistik-efter-amne/befolkning-och-levnadsforhallanden/befolkningens-sammansattning-och-utveckling/befolkningsstatistik/pong/statistiknyhet/befolkningsstatistik-helaret-2021/).
- [Det frysta urvalet](scb-riket-2012-2024.csv) innehåller öppningsstocken 2012 och de tolv teståren. Referensår från 2025 har ett nytt röjandeskydd. Den årsbalansen behöver ett separat avstämningsförfarande. [TAB4365, fotnoter](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101G/BefUtvKon1749/).

## Resultat

Med de fyra flödena och föregående observerade stock som start är det absoluta medelfelet **2 801,67 personer** per år 2013–2024. Samtliga tolv residualer matchar den separat publicerade justeringsposten. Utan justering ackumuleras ett underskott på **31 764 personer** vid slutet av 2024. Med justering och en enda observerad startstock återspelar beräkningen varje år exakt, inklusive **10 587 710 invånare** 2024. Justeringsposten ska därför ligga som en egen rad i en villkorad återspelning.

Som avstämning av ålders- och könsindelningen summerades TAB5890 för 1920, 2012 och 2024 till samma riksstock som TAB4365. Åldrarna 0–99 summerades separat och de äldre åldrarna samlades till 100+. För 1920 använder SCB redan 100-årsraden som öppen grupp. För 2012 och 2024 summerades 100 och högre exakta åldrar samt den högsta öppna gruppen.

| År | Sammanlagd ålders- och könsstock | Ålder 100+ |
| --- | ---: | ---: |
| 1920 | 5 904 489 | 31 |
| 2012 | 9 555 893 | 1 836 |
| 2024 | 10 587 710 | 2 961 |

Råsvaret för ålderskontrollen har versionen `2025-02-21T07:00:00Z` och SHA-256 `296c345eac90feb39eb138351a72e71d5a04779faeca17fc54f2b08728d3efcf`. Träff på dessa stockar kontrollerar källor och åldersgrupper. En återspelning av övergångar efter ålder och kön kräver därutöver harmoniserade händelseflöden och en känd referenstid för ålder. [SCB TAB5890 och fotnoter](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101A/BefolkningR1860N/) · [Exakt API-uttag](https://statistikdatabasen.scb.se/api/v2/tables/TAB5890/data?lang=sv&valueCodes%5BAlder%5D=%2A&valueCodes%5BKon%5D=1%2C2&valueCodes%5BContentsCode%5D=0000053A&valueCodes%5BTid%5D=1920%2C2012%2C2024).

## Kör om den nationella balansen

Kör från projektroten i PowerShell med Python 3.12. Endast det frysta publika urvalet behövs.

```powershell
@'
import csv
from statistics import mean

with open("docs/scb-riket-2012-2024.csv", newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

opening = previous = int(rows[0]["population"])
unadjusted = adjusted = opening
errors = []
for row in rows[1:]:
    stock = int(row["population"])
    flow = int(row["births"]) - int(row["deaths"]) + int(row["immigration"]) - int(row["emigration"])
    adjustment = int(row["scb_adjustment"])
    error = stock - previous - flow
    assert error == adjustment, row["year"]
    unadjusted += flow
    adjusted += flow + adjustment
    assert adjusted == stock, row["year"]
    errors.append(abs(error))
    previous = stock

print(f"{len(errors)}/{len(rows) - 1} exact adjustment checks")
print(f"Unadjusted one-year MAE: {mean(errors):.2f}")
print(f"Unadjusted final stock shortfall: {adjusted - unadjusted}")
print(f"Adjusted replay closing stock: {adjusted}")
'@ | python -
```

[Populationens separata flöden](../specs/SPEC-018.md) ligger till grund för bokföringen. [Beslutet om första empiriska fönster, datakällor och omfattning](../specs/SPEC-017.md) ligger kvar öppet.

## Återspelning per ålder och kön för 2024

Den öppna källkontrollen kan även göras för 2024 med den observerade 2023-stocken efter ålder och kön. Räkna upp föregående stock ett år, lägg födslar efter barnets kön i ålder noll och använd döds- och migrationsflöden klassade efter den ålder som uppnås under året enligt födelseår. Öppna gruppen 100+ innehåller 99-åringarna och samtliga i föregående års 100+-grupp. [SCB:s åldersdefinitioner för dödsfall](https://www.statistikdatabasen.scb.se/pxweb/en/ssd/START__BE__BE0101__BE0101I/DodaFodelsearK/) · [SCB:s definitioner för flyttningar](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101J/Flyttningar97/).

I [de frysta 202 cellerna](scb-riket-2024-age-sex.csv) återfinns rikstotalerna för öppningsstock, födslar, dödsfall, invandring, utvandring och stängningsstock. Utan justering stämmer 19 av 202 celler exakt. Medelabsolut residual är **5,47 personer per cell**, och residualerna summerar till **−928 personer**, som i den nationella balanskontrollen. Den största absoluta cellresidualen är **−27** för kvinnor som når 23 år under 2024. Summan är **−503 för män** och **−425 för kvinnor**. SCB publicerar dessa två justeringsposter i TAB4869 under månadskod `90` (okänt). Tabellen har ingen åldersdimension. För en justerad historik efter ålder behövs åldersuppgifter för justeringshändelserna eller ett uttryckligt val att redovisa residualerna. [SCB:s slutliga befolkningsstatistik efter kön](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101G/ManadBefStat/).

Samma återspelning för 2000–2024 gav **50 av 50** exakta avstämningar per år och kön mot publicerade justeringsposter. Varje års bruttoflöden och stängningsstock summerade till den nationella serien. Ålderscellernas medelabsoluta residual före justering varierade mellan 3,25 och 45,42 personer per kön och år. För att återskapa ålderscellerna från API:t använder du årskoderna 2000–2024 i flödestabellerna nedan och 1999–2024 i stocktabellen. [Fryst kontrolltabell](scb-riket-2000-2024-adjustment-by-sex.csv) · [TAB4869, justeringspost 2000–2024](https://statistikdatabasen.scb.se/api/v2/tables/TAB4869/data?lang=sv&valueCodes%5BKon%5D=1%2C2&valueCodes%5BManad%5D=90&valueCodes%5BContentsCode%5D=000001SB&valueCodes%5BTid%5D=2000%2C2001%2C2002%2C2003%2C2004%2C2005%2C2006%2C2007%2C2008%2C2009%2C2010%2C2011%2C2012%2C2013%2C2014%2C2015%2C2016%2C2017%2C2018%2C2019%2C2020%2C2021%2C2022%2C2023%2C2024).

En provkörning för 1997–1999 visar var metoden behöver annat underlag. TAB4869 börjar 2000, så de tidigare könsbalanserna kan inte stämmas av på samma sätt. För 1997 redovisar ålderstabellen 44 872 invandringar och 39 074 utvandringar, jämfört med 44 818 och 38 543 i riksserien. Källornas täckning och skillnaden mellan uttagen behöver utredas innan serierna kombineras. [SCB:s åldersuppdelade migrationsserie](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101J/Flyttningar97/) · [SCB:s riksserie](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101G/BefUtvKon1749/).

Alla fyra uttag nedan anger källversionen `2025-02-21T07:00:00Z`. Inrikes migration ingår inte i rikets bruttomigration i detta prov.

| Underlag | Urval |
| --- | --- |
| Folkmängd | Ålder och kön vid utgången av 2023 och 2024. [TAB5890](https://statistikdatabasen.scb.se/api/v2/tables/TAB5890/data?lang=sv&valueCodes%5BAlder%5D=%2A&valueCodes%5BKon%5D=1%2C2&valueCodes%5BContentsCode%5D=0000053A&valueCodes%5BTid%5D=2023%2C2024). |
| Födslar | Riket, efter barnets kön och alla modersåldrar. [TAB1264](https://statistikdatabasen.scb.se/api/v2/tables/TAB1264/data?lang=sv&valueCodes%5BRegion%5D=00&valueCodes%5BKon%5D=1%2C2&valueCodes%5BTid%5D=2024&valueCodes%5BAlderModer%5D=tot&valueCodes%5BContentsCode%5D=BE0101E2). |
| Dödsfall | Riket, efter födelseårskodad ålder och kön. [TAB959](https://statistikdatabasen.scb.se/api/v2/tables/TAB959/data?lang=sv&valueCodes%5BRegion%5D=00&valueCodes%5BKon%5D=1%2C2&valueCodes%5BTid%5D=2024&valueCodes%5BAlder%5D=%2A&valueCodes%5BContentsCode%5D=BE0101D8). |
| Invandring och utvandring | Riket, efter ålder, kön och de två utrikes bruttoflödena. [TAB1212](https://statistikdatabasen.scb.se/api/v2/tables/TAB1212/data?lang=sv&valueCodes%5BRegion%5D=00&valueCodes%5BKon%5D=1%2C2&valueCodes%5BTid%5D=2024&valueCodes%5BAlder%5D=%2A&valueCodes%5BContentsCode%5D=BE0101AX%2CBE0101AY). |

Kör om de frysta raderna från projektroten.

```powershell
@'
import csv
from statistics import mean

with open("docs/scb-riket-2024-age-sex.csv", newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

with open("docs/scb-riket-2012-2024.csv", newline="", encoding="utf-8") as file:
    national = {int(row["year"]): row for row in csv.DictReader(file)}

with open("docs/scb-riket-2000-2024-adjustment-by-sex.csv", newline="", encoding="utf-8") as file:
    by_sex = {(int(row["year"]), row["sex"]): row for row in csv.DictReader(file)}

assert len(by_sex) == 50
for year in range(2000, 2025):
    pair = [by_sex[year, sex] for sex in ("1", "2")]
    if year >= 2013:
        assert sum(int(row["published_adjustment"]) for row in pair) == int(national[year]["scb_adjustment"])
    for row in pair:
        assert int(row["replay_residual"]) == int(row["published_adjustment"])
        assert int(row["remaining_residual"]) == 0

expected_totals = {
    "previous_cohort_stock": national[2023]["population"],
    "births": national[2024]["births"],
    "deaths": national[2024]["deaths"],
    "immigration": national[2024]["immigration"],
    "emigration": national[2024]["emigration"],
    "observed": national[2024]["population"],
    "residual": national[2024]["scb_adjustment"],
}
for key, expected_total in expected_totals.items():
    assert sum(int(row[key]) for row in rows) == int(expected_total), key

ages = {str(age) for age in range(100)} | {"100+"}
cell_keys = {(row["sex"], row["closing_age"]) for row in rows}
assert cell_keys == {(sex, age) for sex in ("1", "2") for age in ages}

residuals = []
for row in rows:
    n = {key: int(value) for key, value in row.items() if key not in {"sex", "closing_age"}}
    expected = n["previous_cohort_stock"] + n["births"] - n["deaths"] + n["immigration"] - n["emigration"]
    assert expected == n["expected_without_adjustment"]
    residual = n["observed"] - expected
    assert residual == n["residual"]
    residuals.append(residual)

assert len(residuals) == 202 and sum(residuals) == -928
for sex in ("1", "2"):
    assert sum(int(row["residual"]) for row in rows if row["sex"] == sex) == int(
        by_sex[2024, sex]["published_adjustment"]
    )
print(f"{len(residuals)} cells, {sum(x == 0 for x in residuals)} exact without adjustment")
print(f"MAE {mean(map(abs, residuals)):.2f}, residual sum {sum(residuals)}")
print(f"{len(by_sex)}/{len(by_sex)} exact year-sex balances")
'@ | python -
```
