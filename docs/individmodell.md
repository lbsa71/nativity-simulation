# Årsvis individ- och hushållsmodell

Nativitys förklarande modell ska följa personer, deras hushåll och deras bostadsort över tid. För varje personår sparas utgångsläge, händelser och årets slutläge. Händelser som en flytt, separation eller graviditet kan behöva en tidpunkt inom året för att ge rätt ordning och riskexponering. Hushållet knyter ihop personernas bostad, ekonomi och omsorg. Den demografiska återspelningen är referens för befolkningsbalansen. [Forskningsplan](forskningsplan.md) · [SPEC-032](../specs/SPEC-032.md).

| Dimension | Svenskt underlag att pröva | Oberoende jämförelse |
| --- | --- | --- |
| Utbildning och arbete | Använd högsta avslutade utbildning och pågående studier som skilda tillstånd. LISA kan följa samma person över tid från 1990 och innehåller utbildning, sysselsättning, inkomster och socialförsäkring. BAS ger offentliga fördelningar efter bland annat ålder, region, inkomstnivå och arbetsmarknadsstatus. [LISA](https://www.scb.se/LISA) · [BAS](https://www.scb.se/am0210) · [Studiedeltagande](https://www.scb.se/hitta-statistik/statistik-efter-amne/utbildning-samt-forskning-inom-hogskolan/befolkningens-utbildning-och-studiedeltagande/befolkningens-studiedeltagande/). | Fördelningar för utbildning och arbetsmarknadsstatus samt övergångar mellan studier, förvärvsarbete och arbetslöshet bland dem som kan göra respektive övergång. |
| Inkomst och inkomstbortfall | Håll egen arbetsinkomst, ersättningar under frånvaro och hushållets disponibla inkomst åtskilda. Inkomstbortfall före beslutet kan uttryckas som den förväntade skillnaden mellan att fortsätta arbeta och att vara ledig eller arbeta mindre. Följ lönebanan efter återgång separat. [LISA:s innehåll](https://www.scb.se/contentassets/1bfd261141bc4ddb8e28d4a2e260b690/lisa-am9901_dokstar_20192.pdf#page=9) · [Svensk studie av högutbildades lönebanor kring första barnet](https://www.ifau.se/globalassets/pdf/se/2018/wp2018-09-the-career-dynamics-of-high-skilled-women-and-men-evidence-from-sweden.pdf#page=13). | Följ båda föräldrarnas observerade arbetsinkomst, arbetstid och ersättning före och efter en födsel. Redovisa kön, tidigare lön, kvalificering och paritet så att skillnader i vilka som får barn kan undersökas. |
| Bostad och flyttar | Ge hushållet en bostad, upplåtelseform, bostadsutgift och kommun. Pröva beslut om att flytta och möjlig destination. En inrikes flytt ändrar regionstockar medan en invandring eller utvandring ändrar rikets stock. [SCB:s boendeutgifter](https://www.scb.se/hitta-statistik/statistik-efter-amne/hushallens-ekonomi/hushallens-utgifter/hushallens-boendeutgifter/pong/statistiknyhet/hushallens-boendeutgifter-2024) · [SCB:s inrikes flyttar](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101J/FlyttningarInrk/) · [Historisk migration](historisk-aterspelning.md). | Boendeutgifternas fördelning, flyttar per person och flyttningar mellan regioner efter ålder och hushållstyp. SCB:s antal flyttningar kan omfatta flera flyttar för samma person. |
| Partner och barn | Skilj faktisk möjlighet att träffa någon, upplevda alternativ, bildad relation, samboskap, separation och bådas beredskap att försöka. Följ sedan beslutet om nästa barn från aktuell paritet. [Svenska GGS](https://www.su.se/english/research/research-catalogue/research-groups/2/stockholm-university-demography-unit-suda/gender-and-generations-survey-ggs) · [Partnerhypotesen](forskningssparbarhet.md#urval-och-negativ-kontroll) · [Graviditetsutfall](forskningsplan.md#luckor-i-den-körda-modellen). | Tid till relation bland dem som är singlar från början, tid till försök, omstarter, födelserisk per paritet och fullbordat barnantal. Följ även dem som förblir singlar eller separerar. |

Mikrodata eller särskilt beställda övergångstabeller behövs för att mäta gemensamma individförlopp. Offentliga tabeller kan kontrollera nivåer och fördelningar medan åtkomst och variabeldefinitioner utreds. EU-SILC ger en grund för jämförelser av boende och hushållsinkomst. Internationella händelsestudier kring första barnet ger jämförelser av inkomstbanor under olika institutionella villkor. Överförbarheten bedöms utifrån population, tidsperiod, institutioner och variabeldefinition innan något sätts som svensk parameter. [Eurostat EU-SILC](https://ec.europa.eu/eurostat/web/microdata/collections-research/european-union-statistics-on-income-and-living-conditions) · [Kleven med flera, jämförelse mellan länder](https://www.nber.org/papers/w25524).

## Körbar individ- och hushållsekonomi 2024

Varje vuxen har en ingångsstatus, tolv månadsposter och ett slutläge. Avslutad utbildning, pågående studier, sysselsättning, tjänstgöringsgrad och heltidslön kan ändras var för sig. Föräldraledighet sänker utbetald lön utan att ändra anställningen. Lönebortfallet beror på hur mycket arbete som faller bort. Föräldrapenningen beror på separat angivna uttagsdagar, ersättningsnivå och SGI. Programmet kontrollerar 2024 års maxbelopp 1 218 kr/dag samt dagbeloppen 250 kr på grundnivå och 180 kr på lägstanivå. Skatt och arbetsgivarens tillägg ligger utanför denna beräkning. [Specifikation](../specs/034-socioeconomic-households/specks.md) · [Beslut](../adrs/ADR-011.md) · [Försäkringskassan, tabell 2](https://www.forsakringskassan.se/download/18.21e4089719320208e581b5/1733720949676/vagar-mot-en-mer-jamstalld-foraldraledighet-socialforsakringsrapport-2024-2.pdf#page=25).

Barnets närvaro, ålder och rätt till bidrag anges per månad. Flera barn kan tillkomma samtidigt. Hushållet får 1 250 kr per bidragsberättigat barn och månad. Flerbarnstillägget är separat och beror på antalet berättigade barn. Direkta barnkostnader bygger på Konsumentverkets individuella referens för mat med alla måltider hemma och övriga individuella utgifter. Bostad, barnomsorg och gemensamma utgifter ingår inte i referenssumman. Egna direkta kostnader kan anges separat. När matkostnaden för ett barn under sex månader varken finns i referensen eller anges i scenariot rapporteras budgeten som ofullständig. [Försäkringskassans beloppshistorik](https://www.forsakringskassan.se/privatperson/e-tjanster-blanketter-och-informationsmaterial/aktuella-belopp/aktuella-belopp-historik) · [Konsumentverkets referensvärden 2024](https://stpubshop.blob.core.windows.net/publikationer/kostnadsberakningar-hushallskostnader-2024-konsumentverket_a4c.pdf#page=1).

Kör om jämförelsen och hushållsexemplet med Python 3.12 och den [frysta SCB-filen](scb-socioeconomic-2022-2024.csv).

```powershell
python -m nativity.socioeconomic_validation
```

| Undanhållet utfall 2024 | Jämförelse | Medelabsolut fel |
| --- | --- | ---: |
| Sysselsättningsandel, åtta köns- och utbildningsceller | Föregående december | 0,755 procentenheter |
| Sysselsättningsandel, samma celler | Baklängesberäknat inflöde, 6 % antaget utflöde | 0,771 procentenheter |
| Sysselsättningsandel, samma celler | Baklängesberäknat inflöde, 12 % antaget utflöde | 0,768 procentenheter |
| Utbildningsandel, samma celler | Föregående december | 0,350 procentenheter |
| Heltidsomräknad månadslön, fyra köns- och åldersceller | Föregående års nominella månadslön | 1 550 kr/månad |

Felen är oviktade över cellerna. De signerade felen visar i vilken riktning varje jämförelse missar. Av de två scenarierna som räknar baklänges slog inget den enkla referensen i detta test. Bland män 20–64 år med förgymnasial utbildning motsvarade 246 430 av 366 967 sysselsatta i december 2022 och 236 194 av 356 880 i december 2023 antingen 9,31 % inflöde vid 6 % utflöde eller 21,58 % inflöde vid 12 % utflöde. Båda återskapar andelen 66,18 % för 2023. De är två tänkbara förlopp för en sluten grupp. De publicerade tvärsnitten inbegriper även personer som flyttar, åldras in och ut ur gruppen eller byter utbildningsgrupp. Studieövergångar, sysselsättningsövergångar, arbetstid och löneutveckling efter en födsel behöver egna jämförelseunderlag.

| Källa och version | Urval i PxWeb API v2 |
| --- | --- |
| [SCB BAS TAB6666, version 2026-12-22](https://statistikdatabasen.scb.se/api/v2/tables/TAB6666/data?lang=sv&valueCodes%5BRegion%5D=00&valueCodes%5BKon%5D=1%2C2&valueCodes%5BAlder%5D=20-64&valueCodes%5BUtbildningsNiva%5D=21%2C3%2C4%2C5%2C61%2CUS&valueCodes%5BFodelseregion%5D=tot&valueCodes%5BContentsCode%5D=0000088H%2C0000088I&valueCodes%5BTid%5D=2022M12%2C2023M12%2C2024M12) | Riket, 20–64 år, båda könen var för sig, samtliga födelseregioner. December 2022–2023 för anpassning, 2024 för test. Antal sysselsatta divideras med antal personer i utbildningsgruppen. Förgymnasial utbildning är kod 21, gymnasial 3+4 och eftergymnasial 5+61. Okänd utbildning (US) ingår i nämnaren för utbildningsandel. |
| [SCB lönestruktur TAB5844, version 2026-06-16](https://statistikdatabasen.scb.se/api/v2/tables/TAB5844/data?lang=sv&valueCodes%5BSektor%5D=0&valueCodes%5BYrke2012%5D=0000&valueCodes%5BKon%5D=1%2C2&valueCodes%5BAlder%5D=25-34%2C35-44&valueCodes%5BContentsCode%5D=000007BN&valueCodes%5BTid%5D=2023%2C2024) | Alla sektorer och yrken, båda könen var för sig, 25–34 och 35–44 år. Heltidsomräknad medelmånadslön 2023 för prognos och 2024 för test. |

**Kört hushållsexempel.** Två vuxnas heltidslöner hämtades från 2023 års SCB-medelvärden. Hushållet hade ett äldre barn och fick två barn i juli. Scenariot antar bidragsstart i augusti, matkostnad på 500 kr per nyfött barn och månad under det första halvåret och sex månader med en förälders halva lön och tolv ersättningsdagar per månad. På helåret var lönebortfallet **104 400 kr** före ersättning och **40 464 kr** efter föräldrapenning. Direkta kostnader blev **93 480 kr**, barnbidraget **27 500 kr** och flerbarnstillägget **3 650 kr**. I ett jämförelsescenario med ett barn i juli och samma löner och ledighet kostade det andra nyfödda barnet 20 160 kr i direkta utgifter. Bidragen täckte 9 150 kr, vilket gav 11 010 kr lägre budgetsaldo för året under de prövade villkoren.

### Källprov för tvillingförlossningar

Socialstyrelsens tabell 6.5 kan ge en svensk startnivå för modellerade förlossningar. Den redovisar 1 139 tvillingförlossningar, 93 298 enkelbördsförlossningar och 14 med trillingar eller fler i 2024 års kända grupper. Det ger **1,206 % tvillingförlossningar** av 94 451 med känd bördtyp. Översiktens total är 94 453. Skillnaden på två lämnas öppen, och registerbortfallet 2024 är geografiskt ojämnt. Det här är en andel bland registrerade förlossningar med känd bördtyp.

För 2022–2023 var den poolade andelen 2 613 av 203 324, eller **1,285 %**. Med samma andel och 2024 års observerade antal förlossningar med känd bördtyp blir jämförelsevärdet 1 214 tvillingförlossningar, cirka 75 över det observerade antalet. Jämförelsen villkorar på antalet förlossningar. För villkorade riskscenarier kan en grundnivå justeras så att de ålders- och paritetsviktade riskerna summerar till den observerade andelen. Olika riskprofiler kan ge samma riksandel. En förlossning kan ge flera individuella barnutfall. Vilka som föds levande och kommer in i hushållet måste följas separat. Källprovet används ännu inte för att generera födelsehändelser. [Socialstyrelsens tabeller 6.1 och 6.5, utgåva 2025-12-04](https://www.socialstyrelsen.se/contentassets/4e1b788f29fe419cb8c5ae29cdbc36d9/2025-12-9920-tabeller.xlsx) · [Medicinska födelseregistret och 2024 års bortfall](https://sdb.socialstyrelsen.se/if_mfr_004/).

Om en äldre källa bara anger antal förlossningar och antal födda barn för exakt samma förlossningar går det att räkna baklänges. Varje tvillingförlossning bidrar med ett extra barn, varje trillingförlossning med två, och så vidare. Subtrahera de extra barnen från förlossningar med tre eller fler från skillnaden mellan antal barn och antal förlossningar. Om den posten är okänd, beräkna ett spann under uttryckliga antaganden. Antal levandefödda från en annan population eller med en annan definition kan inte kombineras direkt med förlossningstotalen.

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
