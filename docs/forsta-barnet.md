# Första barnet i Sverige 2016–2024

[Granskning efter år, ålder och barnordning](avvikelser.md)

**Bostädernas pris i förhållande till inkomsten och senare familjebildning minskar modellens överskott av förstfödda. Par- och sysselsättningsmåtten motverkar en del av den minskningen.** Med alla fyra villkor sjunker överskottet över nio år från 69 415 till 15 746 jämfört med oförändrade risker för barnlösa. Förbättringen är 77 % av just det modellfelet. Sverige fick 424 943 förstfödda under perioden. Vi kan inte tillskriva de fyra faktorerna en viss andel av den verkliga nedgången.

![Första barn enligt HFD och två simuleringar](forsta73.svg)

**Vändningen 2023 är det tydligaste motexemplet.** Från 2022 till 2024 ökar modellens antal förstfödda från 46 565 till 53 319. I Sverige minskar antalet från 45 038 till 43 007. Bara 2021 ligger det verkliga utfallet inom huvudmodellens årsvisa 95-procentiga intervall för förstfödda.

## Vad förändrades i Sverige?

[Observerade mått](observed73.csv) använder lika vikt för varje ettårsålder. Förstfödda räknas per 1 000 kvinnoår utan tidigare barn i HFD. Parandelarna gäller föregående år vid samma åldrar. Tabellen jämför upprepade tvärsnitt.

| Ålder | Första barn 2016 → 2024 | Parandel bland kvinnor som bedöms sakna hemmaboende barn 2015 → 2023 | Parandel bland alla kvinnor med känd hushållstyp 2015 → 2023 |
|---|---:|---:|---:|
| 20–24 | 32,2 → 18,9 | 21,1 → 20,4 % | 28,0 → 25,0 % |
| 25–29 | 90,3 → 62,2 | 38,7 → 39,6 % | 55,8 → 52,8 % |
| 30–34 | 126,3 → 102,1 | 38,4 → 41,2 % | 70,1 → 68,5 % |
| 35–39 | 82,6 → 69,0 | 34,3 → 34,4 % | 75,0 → 73,0 % |
| 40–44 | 23,7 → 21,6 | 35,1 → 32,4 % | 74,1 → 72,1 % |

**Parbildning.** Runt 30 års ålder ger de två nämnarna olika riktning. Om fler par väntar på första barnet finns fler par kvar i gruppen utan barn. Då kan deras andel stiga även om färre flyttar ihop. [Cantalini, Ohlsson-Wijk och Andersson](https://jenni.uchicago.edu/Fertility/Cantalini_Ohlsson-Wijk_Andersson_2024_EuroJPop_v40_n15.pdf) studerade nya sammanboenden i svenska register. Bland unga fann de en viss tidig nedgång och ganska stabila nivåer efter 2016 till 2022. Våra årliga hushållstal mäter ett bestånd. De ger ingen direkt uppgift om nya par, relationens längd eller när båda vill försöka.

**Arbetsmarknad.** För 25–34-åringar ökar vårt sysselsättningsmått från 80,6 till 82,9 % mellan 2015 och 2023. En enkel förklaring med sjunkande sysselsättning passar därför dåligt. Fast anställning, kontraktslängd, avslutade studier och bådas inkomsttrygghet saknas. [Ohlsson-Wijk och Andersson](https://www.demographic-research.org/volumes/vol47/12/47-12.pdf) fann en nedgång i flera arbetsmarknadsgrupper bland svenskfödda, med en större relativ nedgång i svagare positioner.

**Bostad.** Bland 25–29-åringar faller medianinkomst i förhållande till småhusprisindex från 100 år 2015 till 80,4 år 2021 och återhämtar sig till 94,7 år 2023. Förstfödslarna fortsätter ned. Ett huspris ger varken kostnaden för en hyresrätt eller utrymmet efter ränta och amortering. Befintliga ägare kan också vinna på stigande priser. [Svensk forskning om bostad och födslar](https://www.tandfonline.com/doi/full/10.1080/02673037.2018.1458288) visar att flytt och första födsel ofta ligger nära varandra. Väntat föräldraskap kan påverka flytten.

**Uppskjutande.** De observerade frekvenserna faller även vid 30–39 år. Vi ser ingen full återhämtning i dessa åldersgrupper under observationsperioden. För årskullarna 1985–1989 är den simulerade andelen utan barn 23,07 % vid slutet av 2024 mot 23,03 % i HFD:s årliga exponering. Med fasta risker blir den 19,94 %. Träffen är ungefärlig eftersom årsslut, årsgenomsnitt och migration skiljer sig. Modellen överskattar samma kohorters förstfödslar 2024 med 1 092. Senare födslar är möjliga. Slutlig barnlöshet är ännu okänd.

## Samverkan i simuleringen

Vi ändrade bara risken för första barnet bland barnlösa. När färre får ett första barn blir också färre aktuella för syskon under perioden. Modellen fortsätter med sin egen ålders- och barnantalsfördelning. Varje scenario använder samma syskonregler, migration och dödlighetsmodell med tillfällig kris 2020.

| Ändring från fasta risker | Förstfödda | Alla födda | Förstfödda om faktorn läggs till sist |
|---|---:|---:|---:|
| P · parandel | +2 072 | +2 754 | +2 043 |
| E · sysselsättning | +5 169 | +8 392 | +4 767 |
| H · köpkraft för småhus | −30 366 | −47 456 | −29 746 |
| D · uppskjutande | −30 922 | −53 773 | −30 371 |
| Alla tillsammans | **−53 669** | **−89 254** | |

[Samtliga kontraster](effects73.csv) över 2016–2024 visar hur faktorerna påverkar varandra i modellen. Summan av de fyra enskilda förändringarna är ungefär −54 046 förstfödda. När alla verkar samtidigt blir det **378 fler** än den summan, med ett Monte Carlo-standardfel på 31. Bostad och uppskjutande tillsammans ger 811 fler än väntat vid ren addition. Sammantaget dämpar alltså faktorerna varandra något. Resultatet beror på hur vi kombinerar risker och på att samma person bara kan få sitt första barn en gång. Den begränsade samverkan här utesluter inte starka effekter inom vissa hushåll.

En större följdeffekt syns över tid. Minskningen på 53 669 förstfödda följs i simuleringen av **35 585 färre syskon**, varav 30 792 andrabarn. Siffrorna gäller födslar inom nioårsperioden. De säger inte hur många barn som uteblir för alltid. Standardfelen mäter variation mellan simuleringar med gemensamma frön. De omfattar inte osäkerhet i källor eller antaganden.

## Motprov

| Scenario | Nettofel förstfödda, nio år | Genomsnittligt absolut årsfel | Fel 2024 |
|---|---:|---:|---:|
| Fasta risker bland barnlösa | +69 415 | 7 713 | +12 127 |
| Fortsatt ålderstrend från 2006–2015 | +32 004 | 3 562 | +6 844 |
| Bara bostad och uppskjutande | +8 937 | 2 446 | +7 814 |
| Huvudmodell PEHD | +15 746 | 2 859 | +10 312 |
| Yttre villkor adderade | +16 419 | 2 908 | +10 443 |
| Parandel bland alla med känd hushållstyp | +2 299 | 2 181 | +7 102 |
| Dubbel känslighet för köpkraft | −12 432 | 3 312 | +8 609 |
| Bara flytt av ålderskurvan inom PEHD | +34 667 | 3 852 | +11 907 |
| Dubbelt så snabb förskjutning | −14 893 | 3 687 | +7 064 |
| Nya och omförhandlade bolån | +36 645 | 4 072 | +4 169 |
| Utestående bolån | +43 941 | 4 882 | +7 498 |

Räntorna lades till efter att vi sett vändningen. I [SCB:s finansmarknadsstatistik](https://statistikdatabasen.scb.se/api/v2/tables/TAB5782/metadata?lang=sv) steg årsmedel av månadsräntorna för nya avtal från 1,53 % 2021 till 2,58 % 2022 och 4,53 % 2023. För lånestocken var motsvarande tal 1,52, 1,85 och 3,35 %. Vi räknar på en tänkt 30-årig annuitet med konstant belåningsgrad. För nya avtal vänder modellen nedåt från 49 813 förstfödda 2022 till 47 176 år 2024. Det fångar riktningen men ökar felet över nio år. [Ränteserier](mortgage73.csv).

## När den gamla bostaden måste säljas först

Ett prisfall kan hjälpa den som går från hyresrätt till ägt boende. Samma prisfall kan låsa den som redan köpt dyrt. En förlust minskar eget kapital till nästa kontantinsats. Även den som har råd att flytta kan vilja vänta på att få tillbaka inköpspriset. [Riksbanken](https://www.riksbank.se/en-gb/press-and-published/publications/economic-commentaries/monetary-policy-and-behavioural-economics/behavioural-economics-perspectives-on-the-rise-in-inflation-in-2021-2022/falling-prices-and-low-turnover-in-the-housing-market/) beskriver förlustaversion som en möjlig förklaring till låg omsättning. Om många väntar med att sälja kan nästa hushåll få svårare att hitta en passande bostad. Den sista återkopplingen via utbudet återstår att simulera.

| År | Sålda bostadsrätter | Sålda permanenta småhus | Dagar till försäljning, bostadsrätt / villa |
|---|---:|---:|---:|
| 2021 | 127 340 | 60 284 | 16 / 19 |
| 2022 | 108 353 | 56 053 | 21 / 25 |
| 2023 | 90 063 | 46 641 | 30 / 37 |

Antal från SCB för [begagnade bostadsrätter](https://statistikdatabasen.scb.se/api/v2/tables/TAB1151/metadata?lang=sv) och [permanenta småhus](https://statistikdatabasen.scb.se/api/v2/tables/TAB1166/metadata?lang=sv). Medianer ur [Svensk Mäklarstatistik, tabell 1](https://www.maklarsamfundet.se/sites/default/files/Media%20Opinion/pdf/N%C3%A4r%20marknaden%20sv%C3%A4nger%20fort.pdf#page=4). Källorna avgränsar marknaden olika. **Andelen utannonserade bostäder som blev sålda är okänd här.** För den behövs unika annonser, återpubliceringar, återtaganden och en gemensam uppföljningstid. Säljtiden bland sålda objekt missar dem som aldrig lade ut bostaden eller drog tillbaka den.

### Sex ytterligare motprov

Vi ändrar villkoren 2022 och 2023 för första födsel året efter. Hela perioden fram till och med 2022 ger exakt samma utfall som respektive referens. Varje rad prövar ett alternativ till referensen. Försäljningstid och volym kan spegla samma hinder och läggs därför inte ihop.

| Scenario | Förstfödda 2023 | Förstfödda 2024 | Fel 2024 | Absolut årsfel i snitt 2016–24 |
|---|---:|---:|---:|---:|
| Sverige | 43 833 | 43 007 | | |
| Referens med nya bolån | 48 750 | 47 176 | +4 169 | 4 072 |
| Längre säljtid | 48 349 | 46 477 | +3 470 | 3 949 |
| Lägre volym, en fjärdedel beroende av försäljning | 48 721 | 46 101 | +3 094 | 3 949 |
| Lägre volym, bara risk för förlust efter köp 1–3 år tidigare | 48 711 | 44 302 | +1 295 | 3 748 |
| Samma regel vid köp 5–7 år tidigare | 48 750 | 47 176 | +4 169 | 4 072 |
| Lägre volym, fullt genomslag | 48 637 | 42 872 | −135 | 3 611 |
| Lägre volym, fullt genomslag utan räntemåttet | 48 920 | 48 411 | +5 404 | 2 301 |

**Säljtiden ensam gör ganska liten skillnad.** Vid jämnt flöde förenklar vi köeffekten till förändringen i medianantal dagar från året före, delad med 365. En kö som ligger still skjuter inte ett nytt års hela väntetid framför sig varje år. Räkneexemplet ger 699 färre förstfödda 2024. Individuell väntetid och senare återhämtning är okända.

**Omsättningen kan spela större roll om många behöver sälja.** Vi mäter den positiva bristen på affärer mot medelantalet 2018–2020 för varje boendeform. År 2023 var den 17,6 % för bostadsrätter och 16,5 % för småhus. Vid fullt genomslag antar vi att risken för första barn faller proportionellt för samtliga i berörd boendeform. Vi viktar med [andelen kvinnor per ålder som bor så](https://statistikdatabasen.scb.se/api/v2/tables/TAB1268/metadata?lang=sv) året före födseln. Bland 30-åringar 2023 bodde 29,3 % i bostadsrätt och 28,6 % i småhus med äganderätt. Det inkluderar föräldrar och personer som själva saknar ägarandel. En fjärdedel och fullt genomslag är antaganden. Räntan kan också ha orsakat en del av volymfallet.

**Förlustprovet** ger lika vikt åt tre tänkbara köpår per boendeform och använder bara volymfallet för köpår med högre nationellt medelpris än försäljningsåret. För båda boendeformerna 2023 gäller det två av tre nyare år och inget äldre år. Nollresultatet för äldre köp följer därför direkt av indata. Samma bostad följs aldrig, och sammansättningen av sålda bostäder ändras. Provet skiljer inte faktisk kapitalbrist från ovilja att realisera en förlust.

**Den bästa enskilda träffen är missvisande.** Fullt genomslag med ränta ger 42 872 förstfödda 2024, med simulerat intervall 42 492–43 276. Året före ligger modellen 4 804 för högt. Den ger totalt 32 228 för många förstfödda och 79 737 för många födda under nio år. Alla sex motproven missar de gemensamma målen.

[Indata](sales73.csv) · [Risker och multiplikatorer](market_factors73.csv) · [Åldrar](market_ages73.csv) · [Intervall](market_bands73.csv) · [Årsfel](market_annual73.csv) · [Precision](market_accuracy73.csv) · [Rangtest](market_ranks73.csv) · [Register](market_ledger73.csv)

## Våra mål

[Det tidigare protokollet](slump-och-precision.md) gäller oförändrat. För varje modell används 200 banor för skalning, 1 000 för jämförelsen och 200 syntetiska kontroller. **Samtliga 30 scenarier förkastas** vid femprocentsnivån, med p = 1/1 001 i det gemensamma testet. Avvikelserna är större än vad slumpen i dessa modeller brukar ge. Det är ingen sannolikhet för att en viss förklaring är sann. I huvudmodellens egna kontroller förkastades 8 av 200. Ingen av de 30 000 jämförelsebanorna klarade alla praktiska gränser samtidigt. Flera scenarier delar frön och en kontroll upprepar sin referens exakt.

| Största fel vid något årsslut, PEHD | Krav | Utfall |
|---|---:|---:|
| Födda, år / ackumulerat netto / ackumulerat absolut | 2 / 1 / 1,5 % | 19,57 / 4,09 / 5,56 % |
| Döda, samma mått | 2 / 1 / 1,5 % | 3,78 / 1,44 / 2,06 % |
| Folkmängd | 0,25 % | 0,181 % |
| Ålderspyramid, totalt variationsavstånd | 0,25 procentenheter | 0,510 procentenheter |

Folkmängden ligger nära av delvis fel skäl. Till 2024 har vi 40 678 för många födda och 6 048 för få döda. SCB:s samlade registerdifferens är +28 994. Med givna flyttströmmar blir överskottet därmed 17 732 personer. Registerposten används först i efterkontrollen. [Årsfel](annual73.csv) · [Register](ledger73.csv) · [Rangtest](ranks73.csv) · [Gränser](accuracy73.csv) · [Simulerade intervall](bands73.csv) · [Åldrar](ages73.csv).

## Hur försöket kan upprepas

Det här är ett nationellt kohortprov. Samma åldersgrupp får samma omvärldsvillkor. Vi observerar varken partnerbyten, försök att få barn eller vilka individer som faktiskt behöver sälja. Starten och syskonreglerna följer [det tidigare försöket](syskon-och-dodlighet.md), alternativet conditional. Den körningen återskapas exakt. Födelsetalen för 2016–2024 används endast vid utvärderingen. Åren är redan granskade och de nya ränte- och säljhypoteserna formulerades i efterhand. Det behövs en ny oberoende prövning.

- [Hushåll](https://statistikdatabasen.scb.se/api/v2/tables/TAB1535/metadata?lang=sv) ger kvinnor som är gifta eller sammanboende i parhushåll utan hemmaboende barn. Nämnaren omfattar kvinnor i hushåll utan barn samt dem som själva klassas som barn i hushållet. Okänd hushållstyp lämnas utanför. Alla 325 summor inklusive okända stämmer mot SCB:s ålderstal.
- [Sysselsättning enligt AKU](https://statistikdatabasen.scb.se/api/v2/tables/TAB6514/metadata?lang=sv) är geometriskt medel av kvinnors och mäns sysselsättningsgrad i tre åldersgrupper. Bostadsmåttet är [medianinkomst för båda könen](https://statistikdatabasen.scb.se/api/v2/tables/TAB3556/metadata?lang=sv) per ålder delad med [prisindex för permanenta småhus](https://statistikdatabasen.scb.se/api/v2/tables/TAB1149/metadata?lang=sv). Det är ett antagande att köpkraften får genomslag med kvadratroten av kvoten.
- [Human Fertility Database, Sverige](https://www.humanfertility.org/Country/Country?cntr=SWE&lastUpdate=20250724), version 24 juli 2025, Max Planck Institute for Demographic Research och Vienna Institute of Demography, registerkälla SCB. Bearbetade ålders- och barnantalsuppgifter enligt [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). SWEmabRRbo ger förändringen av åldern vid första barn från 28,66 till 29,23 år 2005–2015. Vi förlänger trenden med 0,057 år per år. Det är en förenkling av uppskjutande.
- I [huvudmodellen](../adrs/ADR-047.md) används risken vid ålder a − 0,057 × (år − 2013) ur 2011–2015 års kurva med linjär interpolation, sammanförda ytteråldrar och faktor 0,943 för långsammare förlopp. Multiplicera med P × E × √H, där varje kvot avser föregående ålder och år delat med samma ålders medel 2011–2014. Utanför 20–44 års föregående ålder är dessa tre kvoter ett. [Indata](conditions73.csv) och [risker per år och ålder](factors73.csv).

Kör från projektroten i projektets Pythonmiljö. Arkivet ligger lokalt. Välj nya utdatakataloger. De tre hämtningarna nedan ger jämförelsekopior av SCB-underlagen. Beräkningen använder de versionshanterade filerna i docs.

```powershell
$archive = "$env:USERPROFILE/Downloads/SWE (1).zip"
python -m nativity.entry_context outputs/conditions73.csv
python -m nativity.entry_finance outputs/mortgage73.csv
python -m nativity.entry_sales outputs/sales73.csv
python -m nativity.entry_observed $archive outputs/observed73.csv
python -m nativity.entry_panel $archive outputs/replik73 --workers 8
python -m nativity.entry_panel $archive outputs/replik73b --sales --workers 6
```

## Nästa prövning

1. Följ barnlösa före första gemensamma boendet och från inflyttning till första födsel. Dela efter bådas tid i arbete och jämför med kvarvarande singlar och separerade. Pröva om samma inkomst ger olika utfall med tillfällig respektive varaktig anställning.
2. Jämför hushåll i samma lokala marknad med liknande boende och skulder men olika inköpsår. Följ även dem som väntar med att annonsera. Mät försäljning inom 90 och 180 dagar, flytt till större bostad och därefter första barn. Om ekonomiskt fria hushåll precis under inköpspriset väntar längre än dem precis över stöder det en särskild roll för inköpspriset. Om sambandet försvinner vid kontroll för eget kapital och låneutrymme talar det för en kreditbegränsning.
3. Använd hyresgäster, äldre köp och hushåll som redan har plats som jämförelser. Kontrollera om födslarna kommer ikapp när marknaden lossnar och om effekten syns före försäljningshindret. Lås reglerna innan nästa tidsperiod eller region öppnas. Behåll de tidigare målen och öppna besluten.
