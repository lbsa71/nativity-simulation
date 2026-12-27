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
