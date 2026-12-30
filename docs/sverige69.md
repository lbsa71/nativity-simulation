# Sveriges befolkning från de första årsserierna till 2025

**Vi kan följa Sveriges befolkning i full skala efter kön och ålder genom 54 år med beräknade födslar och dödsfall.** Den bästa sammanhängande körningen i provet klarar alla fyra arbetsgränser under 44 av 54 år (81,5 %). Den använder föregående års svenska frekvenser och årets observerade bruttoflöden för migration. Den är en historisk jämförelsemodell och bygger på grupper. Individernas hushåll, partner och barnbeslut återstår att koppla till den långa serien.

![Födda i Sverige sedan 1971, SCB jämfört med två modeller](fodda69.svg)

## Hur långt når vi?

| Underlag | Kört prov | Vad saknas? |
|---|---|---|
| [Rikets årsdata](../nativity/annual.csv) från 1749 | 266 ettårsprov för födda och döda 1760–2025. De föregående tio åren har känd öppningsstock. | Båda migrationsriktningarna finns först 1875. Före dess kan vi jämföra folkmängden med föregående års nivå men lämnar den fulla flödesmodellen öppen. |
| [Ålderspyramider](../nativity/pyramid.csv) från 1860 | 156 femårsprov med slutår 1870–2025. Åldersfördelningen är inom en procentenhet 115 gånger mot noll för oförändrade andelar. | Beräknade kohortkvoter blandar överlevnad, registrering och migration. |
| [Årliga flöden efter ålder och kön](historisk-aterspelning.md) från 1966 | Återspelning 1966–2024 och beräknade födda och döda från 1971 efter fem års träning. | Samma detaljerade serie för 2025 ingår inte. Tidigare riksdata ger inget facit per ålder. |
| [Livslopp och hushåll](historisk-kalibrering.md) från 2012 | De tidigare individproven ligger kvar som en separat jämförelse. | Hushåll och anhörighistorik är ofullständiga. Ingen ärftlig vektor används. |

## Vad betyder målet 95 %?

Arbetstolkningen är att minst 95 % av åren ska klara gränserna samtidigt. Med 54 år krävs minst 52 träffar. Vi använder de tidigare [praktiska gränserna](kalibrering.md) för födda (5 %), döda (10 %) och vid egen migrationsprognos in och ut var för sig (15 %). Jag har lagt till provisoriska gränser på 1 % för folkmängd och en procentenhet för ålderspyramidens avstånd. Avståndet är halva summan av de absoluta skillnaderna i befolkningsandel per kön och ålder. Vi använder oavrundade beräkningar.

I åldersmodellen är migrationen given. Den gemensamma träffen omfattar folkmängd, ålderspyramid, födda och döda. Ingen träff tillgodoräknas för ett givet flöde. Åren är beroende av varandra. Träffandelen är ett historiskt mått och säger inget om sannolikheten att modellen är sann. Gränserna är öppna för beslut. För att uttala sig om en liten förändring i födelsetal måste felet vara mindre än förändringen.

### Sammanhängande körningar utan återställning

Alla startar med de 8 081 229 invånarna vid utgången av 1970. Tabellen visar hur många av de 54 åren som klarar varje gräns. Sista kolumnen är beräknad folkmängd minus SCB vid utgången av 2024.

| Uppdatering av frekvenser | Folkmängd | Ålder och kön | Födda | Döda | Alla fyra | Slutfel |
|---|---:|---:|---:|---:|---:|---:|
| Frysta från 1966–1970 | 8 | 7 | 2 | 11 | 2 | +849 660 |
| Tre gånger, bara födda | 13 | 7 | 12 | 11 | 2 | −718 986 |
| Tre gånger, bara döda | 8 | 7 | 2 | 41 | 2 | +1 561 453 |
| Tre gånger, båda | 36 | 7 | 12 | 42 | 2 | −36 802 |
| Varje år, fem föregående år | 54 | 19 | 25 | 54 | 7 | +43 467 |
| Varje år, närmast föregående år | 54 | 54 | 44 | 54 | 44 | −19 160 |

**Tre korrigeringar kan ge ett bra slutvärde trots stora fel bakom totalen.** Åren 1985, 2000 och 2015 uppdateras parametrarna från 1980–1984, 1995–1999 och 2010–2014. Modellen får behålla sina egna invånare. Med båda profilerna uppdaterade vid de tre tillfällena blir det 2024 122 298 födda och 99 080 döda mot 98 451 och 91 268 i Sverige. Åldersavståndet är 4,04 procentenheter. Åren valdes med ungefär femton års mellanrum som mekaniskt motprov. De är inte påstådda historiska brytpunkter.

**Den sista raden är en efterhandsprövning.** Vi lade till den när föregående års antal födda slog femårsmodellen. En årlig uppdatering med ett enda års frekvenser följer vändningar med fördröjning. Under 2016–2024 klarar den sju av nio år. Födslarna missar gränsen 1975, 1976, 1988, 1990, 1994–1997, 2022 och 2023. Största felet är 2022 med 114 766 födda mot 104 734. Under hela perioden är största avvikelsen i folkmängd 0,235 % och största åldersavståndet 0,853 procentenheter. År 2024 blir utfallet 10 568 550 invånare, 99 921 födda och 95 468 döda. De tidigare kontrollserierna återgavs oförändrade när varianten lades till.

### Vad ger en ny observerad start?

Med ny öppningsstock inför varje år och föregående fem års frekvenser klarar modellen samtliga gränser 26 av 54 gånger. Med föregående års frekvenser blir det 46 av 54. För födslarna ensamma klarar föregående års oförändrade antal 45 av 54. Den korta modellen har alltså en mycket liten fördel för just födslarna i ettårsprovet. Fem år framåt med frysta femårstal klarar modellen slutårets fyra gränser 11 av 50 gånger. Fönstren överlappar. Vi har testat kronologiskt med tidigare data, men historien var redan känd i projektet.

### Separat prov av 95-procentiga prognosintervall

För varje ettårsmodell och utfall beräknas tidigare absoluta prognosfel i andel av prognosen. Vi använder de senast tillgängliga 40 felen, minst 19. Sortera n fel, välj rang ⌈0,95(n+1)⌉ och använd detta avstånd åt båda håll kring den nya prognosen, med noll som lägsta värde. Årets fel tillförs först efter prövningen. Inga intervall beräknas för kumulativa banor eller pyramidavstånd.

| Årligt prov med föregående års frekvenser och ny öppningsstock | Inom intervallet 1990–2024 | Genomsnittlig full bredd relativt prognosen |
|---|---:|---:|
| Folkmängd | 34/35 (97,1 %) | 0,23 % |
| Födda | 33/35 (94,3 %) | 15,07 % |
| Döda | 32/35 (91,4 %) | 12,82 % |

En hög täckning kan köpas med bredd. I det längre riksprovet med tre års frekvenser täcker födelseintervallen 236 av 247 år trots att bara 164 av 266 punktprognoser är inom 5 %. Vi använder därför båda måtten. Datans tidsberoende och samhällsförändringar gör att en nominell nivå på 95 % inte garanterar samma täckning nästa gång.

## Kriser och teknik som daterade förändringar

Varje ändring har en riktning, en tidsprofil, en berörd parameter och en jämförelse utan ingrepp. Händelsedatumen är dokumenterade. Storlekarna är **antagna känslighetsprov**. I riksprovet fryser vi de fem tidigare årens frekvens och använder föregående observerade folkmängd som exponering. Ett krisår får 10 % högre dödlighet. För teknik prövas en gradvis sänkning med 1, 2, 3, 4 och 5 % under fem år. Tabellen visar summan av de absoluta årsfelen i antal personer. Sista kolumnen upprepar provet tio år tidigare med då tillgänglig historik.

| Händelse och berörd parameter | Utan ingrepp | Med ingrepp | Omvänd riktning | Tio år tidigare, utan → med |
|---|---:|---:|---:|---:|
| 1801, dödlighet efter första smittkoppsvaccinationen | 16 921 | 10 152 | 24 908 | 32 756 → 29 227 |
| 1816, dödlighet efter införande av obligatorisk vaccination | 31 221 | 26 442 | 39 683 | 91 325 → 100 196 |
| 1918, dödlighet under spanska sjukan | 24 139 | 16 094 | 32 184 | 308 → 8 395 |
| 1965–1969, födslar efter p-pillrets introduktion 1964 | 37 705 | 39 473 | 41 269 | 37 170 → 19 999 |
| 2020, dödlighet under pandemin | 4 076 | 5 328 | 13 481 | 2 926 → 12 267 |

[Folkhälsomyndigheten om vaccination 1801 och 1816](https://www.folkhalsomyndigheten.se/vara-amnesomraden/smittsamma-sjukdomar/smittsam-sjukdom/sjukdomsinformation-om-smittkoppor/) skiljer första vaccinationen från obligatoriet. Båda scenarierna minskar felen. Även det tidigarelagda provet för 1801 gör det. För en förklaring behövs vaccinationstäckning, dödsorsaker och åldrar. Datum för introduktion säger lite om hur snabbt en teknik används.

[SCB om spanska sjukan](https://www.scb.se/hitta-statistik/redaktionellt/spanska-sjukan-och-doden-for-100-ar-sedan/) beskriver ett förlopp över 1918 och 1919. Ett enda krisår hjälper men lämnar en stor avvikelse. [SCB om pandemiåret 2020](https://www.scb.se/pressmeddelande/invandringen-minskade-med-over-en-fjardedel-2020/) beskriver även ändrad migration. I den sammanhängande åldersmodellen med tre uppdateringar förbättras dödsprognosen för 2020 från 90 439 till 99 483 mot 98 124. Samma procentpåslag försämrar den enklare riksprognosen. Effekten av en korrigering beror alltså på utgångsmodellen.

[Tekniska museet anger 1964 för p-pillret i Sverige](https://www.tekniskamuseet.se/lar-dig-mer/100-innovationer/preventivmedel/). Vi börjar med födslarna året därpå. En enkel nedåtgående kurva försämrar totalfelet och passar bättre tio år tidigare. Vi avstår därför från att göra denna kurva permanent. Ett bättre prov behöver faktisk användning och en särskild väg för oplanerade graviditeter. Inga av prövningarna identifierar orsaker. Det tidigarelagda fönstret kan innehålla andra kriser.

## Hur banorna byggdes

- **Källkontroll.** [Ålderstabellerna till 1999](historisk-aterspelning.md) är sammanfogade med [SCB 1999–2024](swedish69.csv). Överlappet 1999 stämmer i alla 192 celler efter harmonisering till 95+. De fyra bruttoflödena avviker från rikstotalerna i delar av 1968–1997. Alla [skillnader](legacy69.csv) stämmer med det arkiverade provet. Övriga år stämmer exakt. [Registeröverföringarna](scb-register-age-groups-1966-1967.csv) ligger kvar i sina publicerade grupper. Ingen justeringspost har fördelats ut på personer.
- **Återspelning.** Med 1965 som öppning och samtliga observerade flöden blir folkmängden 8 861 936 år 1999 och 10 557 942 år 2024. SCB anger 10 587 710 för 2024. Skillnaden 29 768 personer (0,28 %) omfattar både registerjusteringar och skillnader mellan källor. I [balanserna](bridge69.csv) avser residual rikets egen balans och cumulative avvikelsen mot sammanhängande åldersberäkning.
- **Åldersmodell.** Vi flyttar varje kön ett år framåt med öppen slutgrupp 95+. Antal födda per kön beräknas från antalet kvinnor 15–44 år vid årets ingång. Observerad invandring läggs till och utvandring dras av per kön och uppnådd ålder. Dödsfraktionen per cell skattas från döda delat med samma typ av riskgrupp under tidigare år, inklusive nyfödda. Beräkningen använder förväntade antal och en förenklad ordning inom året. Den saknar åldersspecifik fertilitet hos modern och exakta tider för migration. Samtliga år kontrolleras för negativa celler och balans.
- **Äldre pyramider.** För varje kön flyttas en femårsklass till nästa med föregående femårsövergång som kvot. Öppen slutgrupp 85+ använder hela tidigare gruppen 80+. Barn 0–4 jämförs med tidigare kvinnor 15–44. [Källskillnaderna](bands69.csv) redovisas vid alla tre tidpunkter. Räknar vi bara de 127 prov där ålderssummorna stämmer blir det 96 träffar för åldersfördelningen.
- **Rikets ettårsprov.** Upprepa föregående nivå eller skatta flöden per ingående invånare de senaste tre eller tio åren. Med tre år och given migration klarar folkmängden 151 av 151 år från 1875. Med egen migration klarar den 147 av 148 från 1878, medan invandringen bara klarar 62 av 148. Egen utvandring klarar 70 av 172 från 1854. Rikstotalen ensam är ett svagt prov av förklaringsförmåga.

## Reproduktion och nästa steg

Kör `python -m nativity.historic_panel outputs/replik69` med Python 3.12 och en ny katalog. Alla analysindata finns i repot. [SCB-uttag och fotnoter](scb-befolkningsbalans.md) beskriver ursprunget. För att återskapa den nya indatatabellen används `python -m nativity.historical_bridge outputs outputs/age69.csv` med de lokalt arkiverade JSON-stat-svaren för TAB5890, TAB1264, TAB959 och TAB1212. Legacy69 är år och flow_differences från det tidigare återspelningsprovet.

[Årsbanor](paths69.csv) · [Parametrar vid punktvisa uppdateringar](profiles69.csv) · [Fel per år](errors69.csv) · [Sammanställning](scores69.csv) · [Händelseprov](events69.csv) · [Specifikation](../specs/SPEC-069.md) · [Metodbeslut](../adrs/ADR-043.md)

Fixed fryser frekvenserna. Births, mortality och sparse uppdaterar födslar, dödsfall respektive båda vid tre tillfällen. Crisis lägger 2020 års påslag till sparse. Annual och short uppdaterar varje år från fem respektive ett tidigare år. One och short_one använder dessutom en ny observerad öppning varje år. Five är femte årets utfall. Årtalen för profiler är första användningsår. Working anger 15–64 år oavsett sysselsättning. TV är åldersavståndet i procentenheter. I felserien anges därför noll som målvärde för TV.

**Nästa prioritet är födelsernas vändpunkter.** Ersätt det gemensamma födelsetalet med moderns ålder och tidigare barn, jämför med den korta modellen och håll isär egna och tilldelade förstfödslar. Datera möjliga förändringar från oberoende källor innan en ny körning. De tio missade åren är nu utforskade och kan användas för diagnos. En ny oberoende kontroll kräver andra utfall eller geografier som inte använts i utvecklingen.
