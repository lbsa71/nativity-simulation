# Hushållens sparande och priser på gemensamma marknader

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

För nästa implementation krävs en avstämd sparbalans och en dokumenterad regional pris- och utbudsserie. Jämför det förklarande prissteget mot båda körda referenserna ovan. Pröva dessutom kontantinsats och flyttning på oberoende data. Val av marknadsindelning, långsiktiga kredit- och utbudsreaktioner samt åtkomst till länkade observationer ligger kvar som forskningsbeslut.
