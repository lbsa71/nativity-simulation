# Årsvis individ- och hushållsmodell

Nativitys förklarande modell ska följa personer, deras hushåll och deras bostadsort över tid. För varje personår sparas utgångsläge, händelser och årets slutläge. Händelser som en flytt, separation eller graviditet kan behöva en tidpunkt inom året för att ge rätt ordning och riskexponering. Hushållet knyter ihop personernas bostad, ekonomi och omsorg. Den demografiska återspelningen är referens för befolkningsbalansen. [Forskningsplan](forskningsplan.md) · [SPEC-032](../specs/SPEC-032.md).

| Dimension | Svenskt underlag att pröva | Oberoende jämförelse |
| --- | --- | --- |
| Utbildning och arbete | Använd högsta avslutade utbildning och pågående studier som skilda tillstånd. LISA kan följa samma person över tid från 1990 och innehåller utbildning, sysselsättning, inkomster och socialförsäkring. BAS ger offentliga fördelningar efter bland annat ålder, region, inkomstnivå och arbetsmarknadsstatus. [LISA](https://www.scb.se/LISA) · [BAS](https://www.scb.se/am0210) · [Studiedeltagande](https://www.scb.se/hitta-statistik/statistik-efter-amne/utbildning-samt-forskning-inom-hogskolan/befolkningens-utbildning-och-studiedeltagande/befolkningens-studiedeltagande/). | Fördelningar för utbildning och arbetsmarknadsstatus samt övergångar mellan studier, förvärvsarbete och arbetslöshet bland dem som kan göra respektive övergång. |
| Inkomst och inkomstbortfall | Håll egen arbetsinkomst, ersättningar under frånvaro och hushållets disponibla inkomst åtskilda. Inkomstbortfall före beslutet kan uttryckas som den förväntade skillnaden mellan att fortsätta arbeta och att vara ledig eller arbeta mindre. Följ lönebanan efter återgång separat. [LISA:s innehåll](https://www.scb.se/contentassets/1bfd261141bc4ddb8e28d4a2e260b690/lisa-am9901_dokstar_20192.pdf#page=9) · [Svensk studie av högutbildades lönebanor kring första barnet](https://www.ifau.se/globalassets/pdf/se/2018/wp2018-09-the-career-dynamics-of-high-skilled-women-and-men-evidence-from-sweden.pdf#page=13). | Följ båda föräldrarnas observerade arbetsinkomst, arbetstid och ersättning före och efter en födsel. Redovisa kön, tidigare lön, kvalificering och paritet så att skillnader i vilka som får barn kan undersökas. |
| Bostad och flyttar | Ge hushållet en bostad, upplåtelseform, bostadsutgift och kommun. Pröva beslut om att flytta och möjlig destination. En inrikes flytt ändrar regionstockar medan en invandring eller utvandring ändrar rikets stock. [SCB:s boendeutgifter](https://www.scb.se/hitta-statistik/statistik-efter-amne/hushallens-ekonomi/hushallens-utgifter/hushallens-boendeutgifter/pong/statistiknyhet/hushallens-boendeutgifter-2024) · [SCB:s inrikes flyttar](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101J/FlyttningarInrk/) · [Historisk migration](historisk-aterspelning.md). | Boendeutgifternas fördelning, flyttar per person och flyttningar mellan regioner efter ålder och hushållstyp. SCB:s antal flyttningar kan omfatta flera flyttar för samma person. |
| Partner och barn | Skilj faktisk möjlighet att träffa någon, upplevda alternativ, bildad relation, samboskap, separation och bådas beredskap att försöka. Följ sedan beslutet om nästa barn från aktuell paritet. [Svenska GGS](https://www.su.se/english/research/research-catalogue/research-groups/2/stockholm-university-demography-unit-suda/gender-and-generations-survey-ggs) · [Partnerhypotesen](forskningssparbarhet.md#urval-och-negativ-kontroll) · [Graviditetsutfall](forskningsplan.md#luckor-i-den-körda-modellen). | Tid till relation bland dem som är singlar från början, tid till försök, omstarter, födelserisk per paritet och fullbordat barnantal. Följ även dem som förblir singlar eller separerar. |

Mikrodata eller särskilt beställda övergångstabeller behövs för att mäta gemensamma individförlopp. Offentliga tabeller kan kontrollera nivåer och fördelningar medan åtkomst och variabeldefinitioner utreds. EU-SILC ger en grund för jämförelser av boende och hushållsinkomst. Internationella händelsestudier kring första barnet ger jämförelser av inkomstbanor under olika institutionella villkor. Överförbarheten bedöms utifrån population, tidsperiod, institutioner och variabeldefinition innan något sätts som svensk parameter. [Eurostat EU-SILC](https://ec.europa.eu/eurostat/web/microdata/collections-research/european-union-statistics-on-income-and-living-conditions) · [Kleven med flera, jämförelse mellan länder](https://www.nber.org/papers/w25524).

## Första källprovet för inkomst och utbildning

Två öppna SCB-uttag jämfördes för 20–29 och 30–39 år efter kön i riket 2019 och 2024. TAB3558 omfattar boende den 31 december. TAB3557 omfattar boende hela året och redovisar dessutom utbildningsnivå. Båda använder sammanräknad förvärvsinkomst, som omfattar flera typer av skattepliktiga inkomster och transfereringar. För modellens arbetsinkomst, disponibla inkomst och inkomstbortfall behövs egna definitioner. [TAB3558](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__HE__HE0110__HE0110A/SamForvInk2/) · [TAB3557](https://statistikdatabasen2.scb.se/sv/table/TAB3557).

| År | Kön | Ålder | Boende 31 december | Boende hela året | Skillnad, hela året minus 31 december |
| --- | --- | --- | ---: | ---: | ---: |
| 2019 | Män | 20–29 | 690 609 | 667 381 | −23 228 |
| 2019 | Män | 30–39 | 701 076 | 680 445 | −20 631 |
| 2019 | Kvinnor | 20–29 | 636 786 | 617 443 | −19 343 |
| 2019 | Kvinnor | 30–39 | 665 413 | 649 413 | −16 000 |
| 2024 | Män | 20–29 | 636 336 | 618 464 | −17 872 |
| 2024 | Män | 30–39 | 770 922 | 752 048 | −18 874 |
| 2024 | Kvinnor | 20–29 | 588 404 | 568 231 | −20 173 |
| 2024 | Kvinnor | 30–39 | 736 143 | 719 868 | −16 275 |

Delgrupperna summerar exakt till publicerade totaler för de undersökta cellerna 2019. År 2024 skiljer sig summan av inkomstklasserna från TAB3558:s total med −7 till +20 personer och summan av utbildningsgrupperna från TAB3557:s total med −1 till +3. Behåll källa och nämnare för båda måtten. Provets två år är källkontroller. Val av träningsår, testår och individuella övergångar återstår.

Kör om med Python 3.12 och SCB:s PxWeb API v2. Båda uttagen använde tabellversionen `2026-01-20T07:00:00Z`. Koden redovisar även delgruppssumma minus total inom respektive tabell.

```python
import json
from itertools import product
from urllib.parse import urlencode
from urllib.request import urlopen

def cells(table, **selection):
    query = {"lang": "sv"} | {f"valueCodes[{key}]": value for key, value in selection.items()}
    url = f"https://statistikdatabasen.scb.se/api/v2/tables/{table}/data?{urlencode(query)}"
    with urlopen(url, timeout=30) as response:
        data = json.load(response)
    if data["updated"] != "2026-01-20T07:00:00Z":
        print(f"{table} has a newer source version: {data['updated']}")
    dimensions = [data["dimension"][key]["category"]["index"] for key in data["id"]]
    return dict(zip(product(*dimensions), data["value"], strict=True))

resident = cells("TAB3558", Region="00", Kon="1,2", Alder="20-24,25-29,30-34,35-39",
                 Inkomstklass="*", ContentsCode="HE0110K3", Tid="2019,2024")
educated = cells("TAB3557", Region="00", Kon="1,2", Alder="20-29,30-39",
                 UtbildningsNiva="*", Inkomstklass="TOT", ContentsCode="HE0110AL",
                 Tid="2019,2024")
ages = {"20-29": ("20-24", "25-29"), "30-39": ("30-34", "35-39")}
bins = {key[3] for key in resident} - {"TOT"}
for year, sex, age in product(("2019", "2024"), ("1", "2"), ages):
    dec31 = sum(resident["00", sex, band, "TOT", "HE0110K3", year] for band in ages[age])
    by_income = sum(resident["00", sex, band, kind, "HE0110K3", year]
                    for band, kind in product(ages[age], bins))
    full_year = educated["00", "11", sex, age, "TOT", "HE0110AL", year]
    by_education = sum(educated["00", kind, sex, age, "TOT", "HE0110AL", year]
                       for kind in ("21", "3+4", "8", "US"))
    print(year, sex, age, dec31, full_year, full_year - dec31,
          by_income - dec31, by_education - full_year)
```
