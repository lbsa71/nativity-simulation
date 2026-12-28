# Hushållens sparande och priser på gemensamma marknader

## Omkörning med svenska boendeutgifter

Den tidigare jämförelsen använde SCB:s konsumtionsvikt för disponibel inkomst även för utrymmet efter boendet. För ett par är inkomstvikten 1,51, med 0,52 för första barnet och 0,42 för följande barn. Måttet efter boendet använder 1,92 för paret och 0,56, 0,66 respektive 0,76 för hemmavarande barn i åldrarna 0–3, 4–10 och 11–17 år. Tabellen håller först den gamla hushållsbudgeten fast och ändrar bara måttet. Sista kolumnen använder även de nya boendekostnaderna. [SCB:s kvalitetsdeklaration, avsnitt 1.2.4](https://www.scb.se/contentassets/92b281304cc7491fa8609d4da888243c/he0202_kd_2024_20251119.pdf#page=5) · [SPEC-037](../specs/037-housing-cost-audit/specks.md) · [ADR-014](../adrs/ADR-014.md).

| Barn i hushållet | SCB 2024 | Ursprungligt mått | Rätt mått, samma budget | Rätt mått och nya boendeutgifter |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 357,1 ± 15,8 | 366,3 | 288,1 | 320,7 |
| 1 | 240,0 ± 18,3 | 294,3 | 234,3 | 235,1 |
| 2 | 235,2 ± 14,3 | 260,6 | 201,4 | 198,2 |
| 3+ | 182,4 ± 14,8 | 211,8 | 161,5 | 159,8 |

Beloppen är personviktade medianer i tusental kronor per konsumtionsenhet och år. Vikträttningen förklarar hela den tidigare överskattningen för hushåll med barn i detta prov. Den ändrar inga kassaflöden. Med både rätt mått och nya kostnader ligger modellen 37,0 tkr under SCB för två barn och 22,6 tkr under för 3+. Disponibel inkomst före boendet är 471,5, 377,0, 334,9 och 284,4 tkr i gruppordning, samma som förut. Den separata SCB-tabellen över boendeutgifter visar att modellen samtidigt räknar med låg boendeutgift för särskilt tvåbarnshushåll. SCB skattar hela Sverige. I modellens tre kommuner ingår två upplåtelseformer och en given fördelning av inkomster och barnåldrar. Modellen räknar hemmavarande barn till och med 17 vid årets slut och saknar SCB:s skattekorrigering av boendeutgiften. SCB samlar in hushållssammansättningen löpande under året och har vikter även för äldre hemmavarande. Jämförelsen behöver ta hänsyn till sådana skillnader innan avvikelsen kan fördelas på enskilda orsaker. [SCB TAB4479](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__HE__HE0202/HE0202T09/) · [SCB TAB4608](https://statistikdatabasen2.scb.se/sv/table/TAB4608).

| Barn i hushållet | SCB:s boendeutgift, tkr per hushåll och år | Tidigare kostnader | Nya kostnader |
| ---: | ---: | ---: | ---: |
| 0 | 113,5 ± 6,8 | 150,0 | 95,0 |
| 1 | 139,2 ± 11,1 | 150,0 | 114,2 |
| 2 | 155,4 ± 7,9 | 150,0 | 114,2 |
| 3+ | 150,0 ± 13,4 | 150,0 | 151,4 |

### Indata, antaganden och undanhållna boendeutfall

- **Hyresrätt.** Modellen använder 2020 års årliga medianhyra i Stockholm, Göteborg och Malmö efter rum och räknar om den med KPI. Två vuxna antas bo i två rum utan barn, tre rum med ett eller två barn och den publicerade gruppen 4+ rum med minst tre barn. Storleken väljs med hushållets sammansättning vid årets början. Värme och vatten ingår i hyran, hushållsel och parkering ligger utanför. [SCB TAB4603](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BO__BO0406__BO0406E/BO0406Tab03/).
- **Äganderätt.** Fem nationella medelutgifter för fastighetsavgift, värme, vatten och renhållning, reparation och försäkring summeras efter golvyta. För den undertryckta reparationen i gruppen upp till 100 m² används samma post över alla ytor. Ränta och amortering beräknas ur lånet. Valet av yta vid köp antas följa 0, 1, 2 eller 3+ barn vid årets slut med högst 100, 101–120, 121–140 respektive 141–160 m². Den köpta bostaden behåller sin yta. Regional drift skattas med den regionala medianen för total ägarutgift delad med rikets median år 2020. Faktorn fångar sannolikt också finansiering och urval. Malmö representeras av gruppen övriga kommuner med fler än 75 000 invånare. [SCB TAB4513](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__HE__HE0202/HE0202T14/) · [SCB TAB1176](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__HE__HE0202/HE0202T02N/).
- **Bostadsrätt och gemensam uppdelning.** SCB publicerar regionala upplåtelseformer och nationella rumsgrupper var för sig. JSON-rapporten visar en skattad korsning mellan region, upplåtelseform och rum med den nationella rumsmedianen gånger den regionala faktorn för respektive upplåtelseform. Undertryckta observationer förblir saknade. Korsningen används som diagnostik. Bostadsrättens avgifter och reparationer jämförs separat efter yta. Småhusmarknaden simulerar äganderättsköp, så bostadsrättsköp kräver ett eget underlag. [SCB TAB1177](https://statistikdatabasen2.scb.se/sv/table/TAB1177) · [SCB TAB5130](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__HE__HE0202/HE0202T15/).

Ingen boendeutgift från 2024 matas in i modellen. På de undanhållna uppgifterna är medelabsolut fel per publicerad cell 5 537 kr/år för kommunernas hyror (9 av 9), 9 861 kr för regionala totalutgifter efter upplåtelseform (12 av 12), 10 280 kr för nationella totalutgifter efter rum och upplåtelseform (14 av 15) och 2 837 kr för nationella kostnadsposter för ägande och bostadsrätt (32 av 33). De senare två totalutgiftsjämförelserna omfattar även publicerade totalgrupper. Alla skattningar räknas upp med faktiskt KPI, så provet isolerar hur 2020 års mönster överförs givet prisnivån. [Fryst SCB-uttag](scb-housing-costs-2020-2024.csv) · [Uttagsurval och källversioner](scb-boendeutgifter-uttag.md).

### Sparande, kontantinsats och priser efter omkörningen

Sparbanorna för 0–6+ barn kördes om för Stockholm, Göteborg och Malmö med samma födelsehändelser, inkomster och kreditregler. I det nya endogena Stockholmsexemplet köper det matchade hushållet utan barn 2031. Hushållen med barn gör inget köp till och med 2034. Skillnaden i ackumulerat kassaflöde mellan 6+ och 0 barn blir −2,53 miljoner kronor i 2024 års priser, jämfört med −2,38 miljoner i den tidigare körningen. Köpbarhet och sparbanor är scenarioutfall. SCB:s hushållsbudget och köpeskillingar är oberoende delkontroller. Flerårigt faktiskt likvidt sparande efter barnantal saknas fortfarande.

På samma 18 undanhållna kommunpriser 2020–2025 förändras medelabsolut procentfel från 13,75 till 13,73 %. Fryst nivå från 2019 ger 14,72 % och den frysta tillväxttrenden från 2015–2019 ger 7,38 %. Efterhandsprovet använder kända löner, räntor och KPI. I rapporten finns också separata hushållsbanor med faktiska priser för att isolera köpbarheten. [SCB TAB1169](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BO__BO0501__BO0501B/FastprisSHRegionAr/).

```powershell
New-Item -ItemType Directory -Force outputs/socioeconomic | Out-Null
python -m nativity.housing_cost_audit > outputs/socioeconomic/housing-cost-audit.json
```

[Konsumentverkets daterade referensbudgetar](konsumentverkets-referensbudget.md) kan användas för en separat prövning av konsumtionen som följer efter boendeutgiften.

## Körning 2020–2034

Detta avsnitt beskriver den tidigare körningen med fasta boendekostnader. Kommandoresultatets `budget_diagnostic_2024` använder nu rätt konsumtionsvikter. Tabellen för det tidigare måttet ligger i `legacy_budget_diagnostic_2024`.

Den fleråriga modellen använder individmodellens månadsberäkningar och bokför hushållets likvida medel och finansieringsgap varje år. Den skiljer förlorad lön, föräldrapenning, skatt, barnbidrag, flerbarnstillägg, barnomsorg, övrig konsumtion och boendets kassaflöden. När en hyresgäst köper en bostad dras den faktiskt betalda kontantinsatsen av och bolånet förs in som skuld. Från nästa år betalar hushållet ägarkostnad, ränta och amortering. Bostaden värderas till en gemensam prisnivå inom varje kommun; en värdeförändring tillför inga likvida medel. [SPEC-036](../specs/036-savings-housing/specks.md) · [ADR-013](../adrs/ADR-013.md).

```powershell
New-Item -ItemType Directory -Force outputs | Out-Null
python -m nativity.savings_validation > outputs/savings-market-validation.json
```

### Sparande och kontantinsats

Exemplet nedan visar sju matchade hushåll i Stockholms kommun, genom 2034. De har samma ingångsinkomster, startkapital, vuxna, hyra och marknad. Barnen tillkommer i juli enligt en förutbestämd ordning som innehåller tvillingfödslar. Det ackumulerade kassaflödet är efter konsumtion, boende, ränta och eventuell amortering och före uttag av kontantinsatsen. Skillnaderna anges i **2024 års kronor**. Likvida medel och bostadskapital rapporteras dessutom som separata årsvisa bestånd i JSON.

| Barn i slutet av perioden | Ackumulerat kassaflöde jämfört med 0 barn, tkr i 2024 års priser | Första året med minsta kontantinsats |
| ---: | ---: | ---: |
| 0 | 0 | 2022 |
| 1 | −662 | 2022 |
| 2 | −1 176 | 2023 |
| 3 | −1 563 | 2023 |
| 4 | −1 845 | 2023 |
| 5 | −2 041 | 2023 |
| 6+ (sju födslar) | −2 385 | 2023 |

Med exakt sex födslar blir skillnaden **−2 234 tkr** i samma jämförelse. I Stockholm klarar inget av de matchade hushållen hela finansieringen under de satta kreditvillkoren, trots att de sparar ihop minimiinsatsen. I Göteborg och Malmö köper det matchade hushållet utan barn i den endogena körningen 2033 respektive 2031. Bostadsköpet ger en omedelbar skillnad mellan kontosaldo och bostadskapital. Årtalen i den här körningen är utfall under de angivna scenariovillkoren.

### Priser och utfall utanför anpassningen

Kommunernas faktiska medelköpeskillingar 2020–2025 hölls undan för den endogena körningen. Den fick använda 2019 års medelköpeskilling för att förankra reservpris och öppningskapital tillsammans med observerade löner, KPI och räntor. I en separat körning utgör de faktiska priserna en given prisbana för att pröva köpbarhet. Den banan behåller 2025 års pris efter observationsperioden. Jämförelsemodellerna använder motsvarande kommunserie 2015–2019. Felmåtten nedan avser **kommunerna**, medan det äldre [prisprovet](#första-svenska-prisprovet) avser storstadsregionernas prisindex.

| Prisberäkning | Medelabsolut procentfel på samma 18 observationer |
| --- | ---: |
| Endogena priser med bud och begränsat utbud | 13,75 % |
| Fryst nivå från 2019 | 14,72 % |
| Fryst årlig tillväxttakt från 2015–2019 | 7,38 % |

| Kommun 2025 | Modellerat pris, mkr | Faktisk medelköpeskilling, mkr | Signerat fel |
| --- | ---: | ---: | ---: |
| Stockholm | 7,95 | 8,85 | −10,21 % |
| Göteborg | 7,85 | 7,15 | +9,74 % |
| Malmö | 7,76 | 6,28 | +23,57 % |

I Stockholm 2025 stiger det gemensamma priset från 7,95 till **8,16 mkr** när de övriga, nytillkommande budgivarna alla är barnlösa i jämförelsescenariot. Samma startregler, bostadsutbud och kreditvillkor används. När antalet erbjudna bostäder halveras eller fördubblas blir priset **9,01** respektive **7,36 mkr**. Det här visar att de valda förutsättningarna för utbud och konkurrens är avgörande för prisutfallet. Priskörningen har ännu sämre prognosförmåga än den frysta tillväxttakten.

Budgetkontrollen 2024 jämför disponibel inkomst och konsumtionsutrymme per konsumtionsenhet med SCB. Hushållsvärdet viktas med antal personer. Hushåll med minst tre barn poolas som i den publicerade tabellen. De syntetiska hushållen ligger i tre kommuner och har en antagen fördelning av inkomster och boendeformer. SCB-värdena gäller undersökningens svenska urval. Jämförelsen innehåller därför både modellfel och skillnader i sammansättning.

| Sammanboende efter barnantal | Disponibel inkomst, modell / SCB (tkr) | Kvar efter boende, modell / SCB (tkr) |
| --- | ---: | ---: |
| 0 | 471,5 / 477,9 ± 17,4 | 366,3 / 357,1 ± 15,8 |
| 1 | 377,0 / 360,3 ± 19,7 | 294,3 / 240,0 ± 18,3 |
| 2 | 334,9 / 339,6 ± 14,5 | 260,6 / 235,2 ± 14,3 |
| 3+ | 284,4 / 275,8 ± 21,1 | 211,8 / 182,4 ± 14,8 |

Den äldre budgetrapporten visade för högt utrymme efter boende för alla grupper med barn. [Omkörningen](#omkörning-med-svenska-boendeutgifter) isolerar mätfelet. Som separat kreditkontroll var medianlånet bland de tolv syntetiska förstagångsköpen i körningen med observerade priser **5,65 mkr** och medelbelåningsgraden **79,0 %**. FI:s nationella referens för nya lån vid bostadsköp 2024 var **1,865 mkr** respektive **69,0 %**. De tre kommunerna, småhusurvalet och förstagångsköparna begränsar jämförbarheten. [FI, tabell 1](https://www.fi.se/contentassets/575c373535fd43fda657cd17552488be/svenska-bolan-2025--statistik-tidsserier.pdf#page=1).

### Data, prislistor och antaganden

| Del | Källa eller antagande |
| --- | --- |
| Köpeskilling och antal köp | Faktiska permanenta småhus utan tomträtt i Stockholms (0180), Göteborgs (1480) och Malmös (1280) kommun. TAB1169 version 2026-06-05, `Fastighetstyp=220` och `ContentsCode=BO0501C1,BO0501C2`. Antalen redovisas bredvid modelltransaktionerna. Modellens utbud kommer från scenariot. [SCB TAB1169](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BO__BO0501__BO0501B/FastprisSHRegionAr/). |
| Ränta, löner och prisnivå | TAB5782 version 2026-11-26, hushåll, bostadslån, referenssektor 1, avtal 0300 och 0400. Modellen använder oviktade årsmedel av de tolv månadsräntorna för nya och utestående avtal. Lönerna är observerade heltidsomräknade sektorsövergripande genomsnitt för kvinnor och män. TAB4352 version 2026-01-15 används för KPI. Makrovärden hålls på 2025 års nivå efter dataperioden. [Bolåneräntor](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__FM__FM5001__FM5001C/RantaT03N/) · [Löner](https://www.scb.se/hitta-statistik/statistik-efter-amne/arbetsmarknad/loner-och-arbetskostnader/lonestrukturstatistik-hela-ekonomin/pong/tabell-och-diagram/genomsnittlig-manadslon-efter-sektor/) · [KPI TAB4352](https://statistikdatabasen2.scb.se/sv/table/TAB4352). |
| Daterade taxor och barnkostnader | Förskola **1 688 / 1 125 / 563 / 0 kr**, fritidshem **1 125 / 563 / 563 / 0 kr** per månad vid inkomsttaket 56 250 kr år 2024. Kontrollräkningen täcker båda listornas tak. Modellen antar fasta åldersintervall för inskrivning och 25 % reduktion vid 3–5 år som scenario. Mat utan vardagslunch hämtas från Konsumentverkets 2024-referens från ett års ålder. Mat de första sex månaderna sätts till 500 kr/månad i scenariot. 2024 års nivåer räknas upp eller ned med KPI. [Uppsala 2024](https://www.uppsala.se/avgiftskontroll) · [Arboga 2024](https://arboga.se/nyheter/2023-12-12-hojd-avgift-for-forskola-och-fritidshem.html) · [Konsumentverket 2024](https://stpubshop.blob.core.windows.net/publikationer/kostnadsberakningar-hushallskostnader-2024-konsumentverket_a4c.pdf#page=1). |
| Familj och hushållsekonomi | Två heltidsarbetande vuxna, en förälder med 50 % lönefrånvaro och tolv ersättningsdagar per månad i sex månader per födelsetillfälle. Försäkringsreglerna är 2024 års reala scenario. Skatt antas till 30 % av lön och föräldrapenning, utan ränteavdrag. Ingångskapital 150 000 kr, övrig konsumtion 14 000 kr/mån, hyra 11 500–14 000 kr/mån och ägarens drift 4 500 kr/mån i 2024 års priser. Modellen inkluderar varken avkastning på sparande, andra inflyttande vuxna eller framtida löneeffekt av ledigheten. |
| Kredit och bostadsutbud | Den historiska bolånetaksreferensen är 85 % belåning. Modellen håller 15 % som minsta egna insats under hela experimentet. Utöver det antas en buffert på 50 000 kr i 2024 års priser, högst 4,5 gånger utbetald bruttolön i bolån, minst 6 % i stresstest eller aktuell ränta +2 procentenheter, och 2 % amortering på ursprungligt lånebelopp. Fyra försäljningstillfällen och tolv nya bakgrundshushåll per kommun och år, med antagna kapital- och inkomstprofiler. Reservpris 80 % av 2019 års lokala köpeskilling, KPI-justerat. Säljare, ombildningar och flyttkedjor ingår inte. [FI:s historiska bolånetak](https://www.fi.se/contentassets/64c18672c934453b82c17425cd055fae/fi-lantagarbaserade-atgarder-vid-hog-inflation-och-stigande-rantor.pdf#page=6). |
| Konsumtionsutrymme och sparande | Jämförelsen använder TAB4479-versionen nedan och SCB:s konsumtionsvikter. Ägarens amortering ingår i boendets kassautgift men minskar skulden i balansräkningen. SCB:s boendeutgifter korrigeras för skatteeffekt; den korrigeringen saknas här. Det saknas fortfarande observerade fleråriga spar- och kreditövergångar för exakt 4, 5 och 6+ barn. Inkomstnivåerna räcker inte för att härleda sådana övergångar. [SCB:s definition av ägarens boendeutgifter](https://www.scb.se/hitta-statistik/statistik-efter-amne/hushallens-ekonomi/hushallens-utgifter/hushallens-boendeutgifter/pong/statistiknyhet/hushallens-boendeutgifter-2024/) · [Fryst samlad referensfil](scb-savings-market-reference.csv). |

## Första svenska prisprovet

SCB:s fastighetsprisindex för permanenta småhus bygger på genomförda köp. [Det frysta uttaget](scb-small-house-price-2015-2025.csv) innehåller 33 observationer för Stor-Stockholm, Stor-Göteborg och Stor-Malmö. Anpassningen använder 2015–2019. De 18 observationerna 2020–2025 hålls undan. En referens behåller nivån 2019. Den andra fortsätter i den takt som index växte mellan 2015 och 2019. [Exakt API-uttag, TAB1149 version 2026-06-05](https://statistikdatabasen.scb.se/api/v2/tables/TAB1149/data?lang=sv&valueCodes%5BRegion%5D=0010%2C0020%2C0030&valueCodes%5BContentsCode%5D=BO0501N9&valueCodes%5BTid%5D=2015%2C2016%2C2017%2C2018%2C2019%2C2020%2C2021%2C2022%2C2023%2C2024%2C2025) · [SPEC-035](../specs/035-housing-price-benchmark/specks.md) · [ADR-012](../adrs/ADR-012.md).

```powershell
python -m nativity.housing_price_benchmark
```

| Referens | Medelabsolut fel i indexpunkter | Medelabsolut procentfel |
| --- | ---: | ---: |
| Oförändrad nivå från 2019 | 201,56 | 15,27 % |
| Oförändrad tillväxttakt från träningsfönstret | 129,94 | 9,83 % |

Tillväxtreferensen underskattade Stor-Stockholm med 3,43 % år 2025 och överskattade Stor-Göteborg med 12,25 % och Stor-Malmö med 25,38 %. Förklaringsmodellen behöver prövas på samma celler med oförändrad avgränsning. Resultaten mäter hur svårt det är att förutsäga köppriser före införandet av efterfrågan, utbud, ränta eller kredit i modellen.

## Från årsbudget till sparande

Följ samma individer och hushåll över tid. Skilj barn som bor i hushållet från biologisk paritet och fullbordat barnantal. Redovisa 0, 1, 2, 3, 4, 5 och 6+ barn, särskilt runt varje födsel och när barn flyttar. Tvillingar ändrar barnantalet med två i samma händelse. Matcha syntetiska jämförelser på ingångsålder, vuxnas inkomster och arbetstid, bostadsort och startkapital. Redovisa också observerade grupper separat, med antal hushåll och osäkerhet. Grupper där personer fick fler barn kan ha andra ekonomiska förutsättningar redan före första födseln.

Beräkna disponibel inkomst efter skatt och transfereringar. När konsumtion och boendets löpande utgifter dragits av, skilj återstående utrymme från faktiskt likvidt sparande. Amortering minskar likvida medel och skuld samtidigt. Ett bostadsköp byter kontantinsats mot eget kapital i bostaden. Orealiserad värdeökning ändrar förmögenheten utan att tillföra likvida medel. Bokför finansieringsgap, uppbyggnad av skuld och kapitalavkastning som skilda poster. Låt förlorad lön, föräldrapenning, senare förändringar i arbetstid eller lön, kostnader och bidrag påverka rätt år. Det går då att följa en varaktig förändring av sparutrymmet även efter att ledigheten har tagit slut.

Ett första uttag för 2024 ger följande medianer och publicerade felmarginaler i tusental kronor per konsumtionsenhet. SCB:s konsumtionsutrymme avser inkomsten efter boendeutgiften. Övrig konsumtion har ännu inte dragits av, så observerat sparande behöver en separat källa. Urvalet täcker redovisade upplåtelseformer. Gruppen utan barn här är sammanboende 18–64 år. Barngrupperna följer SCB:s definition av kosthushåll. [Exakt SCB-uttag, TAB4479 version 2025-11-19](https://statistikdatabasen.scb.se/api/v2/tables/TAB4479/data?lang=sv&valueCodes%5BUpplatelseform%5D=123&valueCodes%5BHushallstyp%5D=SBUB64%2CSBMB1%2CSBMB2%2CSBMB3%2B&valueCodes%5BContentsCode%5D=000000T3%2C000000T4%2C000000XK%2C000000XL%2C000000XM%2C000000XN&valueCodes%5BTid%5D=2024) · [Definitioner, urval och felmarginal](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__HE__HE0202/HE0202T09/).

| Sammanboende efter barnantal | Disponibel inkomst, tkr | Konsumtionsutrymme efter boende, tkr |
| --- | ---: | ---: |
| 0, vuxna 18–64 år | 477,9 ± 17,4 | 357,1 ± 15,8 |
| 1 | 360,3 ± 19,7 | 240,0 ± 18,3 |
| 2 | 339,6 ± 14,5 | 235,2 ± 14,3 |
| 3 eller fler | 275,8 ± 21,1 | 182,4 ± 14,8 |

| Storhet | Underlag och oberoende kontroll |
| --- | --- |
| Inkomst och kvarvarande utrymme | Jämför först med SCB:s observerade disponibla inkomster och boendeutgifter i jämförbara hushållstyper. Pröva övergångarna kring födslar med länkade individår eller beställda tabeller. Behandla 0–6+ som efterfrågade grupper och redovisa luckor där de offentliga källorna använder grövre indelningar. [SCB, konsumtionsutrymme och boende](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__HE__HE0202/HE0202T09/) · [Individmodellens länkar till LISA och lönebanor](individmodell.md). |
| Barnutgifter och avgifter | Frys daterade taxor för faktisk avgiftsregel per kommun, verksamhet och ålder. Uppsala publicerar 2024 års förskole- och fritidsavgifter med ordning och avgiftstak. Jämför modellbeloppen med dessa och andra publicerade prislistor för samma år och produkt. Jämför sedan den beräknade utgiften med observerade utgifter i hushåll med motsvarande nyttjande. Konsumentverkets referensbudget kan vara scenariounderlag för konsumtionen. [Uppsala, avgiftsnivåer 2024](https://www.uppsala.se/avgiftskontroll) · [Kostnader i 2024 års modell](individmodell.md#körbar-individ--och-hushållsekonomi-2024). |
| Likvida tillgångar, skuld och sparande | Skatta och pröva på skilda år. SCB:s äldre individ- och hushållsstatistik om tillgångar och skulder täcker 1999–2007. Finansräkenskaper kan ge nationella aggregat. De säger inte hur många barn hushållen har. För nutida sparbanor uppdelade på 0–6+ behövs länkade observationer eller andra dokumenterade datakällor. Redovisa därför intervall för antagna sparbanor där individdata saknas. [SCB, hushållens tillgångar och skulder](https://www.scb.se/HE0104) · [SCB om hushållens sparande](https://www.scb.se/hitta-statistik/statistik-efter-amne/nationalrakenskaper/amnesovergripande-statistik/produktrelaterat/rapporter/sveriges-ekonomi---statistiskt-perspektiv-december-2026/). |
| Bostäder | Mät både prisindex och realiserad köpeskilling per segment och geografi. För prövning av kreditmekanismen behövs också observerad belåningsgrad och lånebelopp och uppgift om vilka hushåll som faktiskt tog lån. Förklara köppris och andel som får råd med en kontantinsats var för sig. [SCB, köpeskilling och antal försålda småhus](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BO__BO0501__BO0501B/FastprisSHRegionAr/) · [FI, bolånemarknaden 2024](https://www.fi.se/sv/publicerat/rapporter/bolanerapport/den-svenska-bolanemarknaden-2024-rapport/). |

## Från köpkraft till pris

För en region och bostadstyp behöver varje hushåll ha en budget för boende och en möjlig kontantinsats. Dess köpgräns påverkas också av ränta, eventuella tidigare bostadstillgångar, kreditvillkor och övriga utgifter. Pröva först en observerad prisbana och därefter en gemensam prisbildning där hushållen konkurrerar om ett avgränsat utbud. Låt det gemensamma priset påverka både hushåll som fått lägre köpkraft och hushåll utan barn. Skilj priset för nya kontrakt och köp från kostnaden i hushåll som bor kvar.

Jämför samma startstock och familjehistorier i båda fallen. Håll utbud och kreditvillkor fasta i den första jämförelsen av köpkraftsförändring. Pröva sedan andra utbudsvillkor och separata segment. Om två grupper söker helt olika bostäder ska deras bud i det separata motprovet inte påverka varandras priser. För en annan knapp resurs behöver pris- eller kömekanismen följa dess egna villkor. En reglerad avgift kan täcka en begränsad plats, och ökad efterfrågan kan då ge kö eller ändrat nyttjande. [Fas 1:s tidigare pristrycksscenario](phase-1-counterfactuals.md#bostadsmarknad-och-hushållets-fasta-åtaganden).

Den implementerade sparbalansen och det första förklarande prissteget är körda. Innan modellen används för långsiktiga slutsatser behöver utbud och köarprofil gemensamma lokala källor. Pröva också kontantinsats, flyttning och senare lönebanor på länkade och oberoende data. Val av marknadsindelning, långsiktiga kredit- och utbudsreaktioner samt tillgång till observationer efter exakt barnantal ligger kvar som forskningsbeslut.
