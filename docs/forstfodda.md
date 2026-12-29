# Hur mycket av syskonvågen återstår när första barnet är givet?

[Uppföljning med svenska registerfördelningar och rekonstruerade födelseintervall](starthistorik.md)

**Ungefär en fjärdedel av den simulerade ökningen återstår mellan 2016 och 2024. Med treårsmedel försvinner den.** I grundmodellen minskar ökningen från 25 209 till 5 935 när de första barnen följer Sveriges faktiska antal per år och mammans ålder. Minskningen av själva modellvågen är tydlig. Den kvarvarande förändringen är osäker i tecken.

**Modellen återger fortfarande inte Sveriges nedgång.** I Sverige föddes 11 886 färre kända syskon. Avståndet mellan modellens och Sveriges förändring minskar från 37 095 till 17 821, alltså med 52 procent. Detta handlar om ett fel i vår modell. Det är ingen uppskattning av hur stor andel av den svenska nedgången som orsakats av färre första barn.

[År för år](locked63.csv) · [Förändringar och osäkerhet](residual63.csv) · [Metod](#vad-låste-vi) · [Föregående prov med olika väntetider](syskonintervall.md)

## Huvudprov med sex månaders minsta väntetid

Syskon betyder alla levande födda efter moderns första barn. Skillnad är senare år minus tidigare år. Treårsmedlen jämför 2022–24 med 2016–18. ± är två standardfel. Sista kolumnen är genomsnittligt absolut årsfel mot observerade syskonfödslar.

| Första barnet | Syskon 2016 | Syskon 2024 | Förändring | Förändring i treårsmedel | Årsfel 2020–24 |
|---|---:|---:|---:|---:|---:|
| Sverige | 67 330 | 55 444 | −11 886 | −9 646 | – |
| Fri modell | 49 232 | 74 440 | +25 209 ± 6 893 | +13 460 ± 4 432 | 11 452 |
| Lås bara årssumman | 48 889 | 54 074 | +5 186 ± 5 945 | −1 727 ± 3 239 | 6 129 |
| Lås år och ålder exakt | 48 369 | 54 304 | +5 935 ± 6 535 | −609 ± 3 717 | 5 844 |
| Styr födslar inne i simuleringen | 49 153 | 47 651 | −1 501 ± 4 600 | +211 ± 3 268 | 10 975 |

**Årsantalet betyder mest här.** Att enbart låsa årssumman tar bort 20 023 ± 1 919 av ökningen. När vi också låser moderns ålder tillkommer +750 ± 1 574. För treårsmedlen är motsvarande extra bidrag från åldersfördelningen +1 118 ± 758. Det säger något om just denna simulering med dess antaganden om ålderseffekter.

Den sammanlagda dämpningen i det exakta provet är 19 274 ± 1 953 mellan ändåren. Punktskattningen är 76,5 procent av den fria modellens ökning. Med treårsmedel dämpas vågen med 14 069 ± 1 444 och avståndet till Sverige minskar från 23 106 till 9 037. Det andra provet med levande hushåll ger också en nära platt utveckling i treårsmedel. Där blir dock nivån 2024 för låg med cirka 7 800.

## Var finns felet kvar?

År 2016 fattas 18 961 syskon i det exakta provet. År 2024 fattas bara 1 140. Att modellen nästan träffar slutåret döljer hur långt under den svenska nivån den börjar jämförelsen.

| Ordning | Sverige 2016 | Låst 2016 | Sverige 2024 | Låst 2024 | Skillnad i förändring mot Sverige |
|---|---:|---:|---:|---:|---:|
| Andra | 42 999 | 32 807 | 37 129 | 35 498 | +8 561 |
| Tredje | 16 571 | 12 322 | 12 813 | 15 546 | +6 982 |
| Fjärde och senare | 7 760 | 3 240 | 5 502 | 3 260 | +2 278 |

Ändåren påverkas mycket av det tidiga underskottet på andrabarn. **I treårsmedel står tredje barnet för det största återstående felet.** Antalet tredje barn ökar med 1 912 ± 1 316 i modellen och minskar med 3 131 i Sverige. Differensen är 5 042 av totalt 9 037. Andrabarnen minskar i båda serierna, men modellens minskning är 2 106 för liten.

### Vilka familjer driver vågen?

I den exakta omviktningen kommer 28 686 av 2016 års syskon från mammor med barn redan vid modellinträdet. År 2024 återstår 6 638. Bidraget sjunker alltså med 22 048. För dem som fick sitt första barn i simuleringen växer bidraget från 19 683 till 47 666, en ökning med 27 983. Nettot blir +5 935. Att den första gruppens andel krymper är väntat. Det avgörande är om övergången mellan grupperna sker i rätt takt.

Vi kan också dela upp dämpningen efter när modern fick sitt första barn. För varje års- och ålderscell multipliceras skillnaden mellan svenska och simulerade förstfödda med cellens simulerade förändring av syskon per förstfödd. Första barn födda 2012–14 bidrar med +465, årgångarna 2015–19 med −10 153 och 2020–24 med −9 586. Både de stora tidiga årgångarna och fortsatt för många förstfödda under senare år spelar alltså roll.

## Håller resultatet när parametrarna ändras?

| Tidigaste nya försök i månader | Fri förändring 2016–24 | Låst år och ålder | Låst, treårsmedel | Styrd simulering 2016–24 |
|---|---:|---:|---:|---:|
| 6 | +25 209 | +5 935 | −609 | −1 501 |
| 12 | +24 813 | +6 111 | +4 139 | +474 |
| 12 / 24 / 18 | +24 497 | +7 188 | +3 081 | −632 |
| 6, experimentella hastigheter | +16 990 | −4 004 | −1 304 | −7 586 |
| 12 / 24 / 18, experimentella hastigheter | +18 729 | −1 186 | −1 595 | −5 058 |

Alla fem varianter får en tydligt mindre syskonvåg när första barnet är givet. Att ökningen helt försvinner i treårsmedel gäller inte alla varianter. De längre väntetiderna utan ändrade hastigheter lämnar en ökning på cirka 3 100–4 100. Med de experimentella hastigheterna ligger sexmånadersvarianten nära rätt utgångsnivå, men ger 63 549 syskon 2024 mot observerade 55 444. Det finns ingen grund att byta standardparametrar efter detta prov.

**Omstart 2020.** Sverige fick 11 023 färre syskon mellan 2021 och 2024. Med sex månaders väntan ändras modellen från +5 680 till +1 686 ± 6 245 när första barnet låses exakt. Med olika väntetider ändras +4 131 till +869 ± 5 321. Årsfelen ökar något vid båda omstarterna. Låsningen kan bara ändra de få årgångar av första barn som hunnit födas i simuleringen.

### Slutsats och nästa prov

Den stora uppgången i den fria modellen kommer till stor del från för många simulerade första barn. Det finns dessutom ett fel i hur familjer med barn kommer in i modellen eller går vidare. Vi kan ännu inte avgöra deras relativa betydelse. Nästa prov bör skilja på det tidiga underskottet och den senare utvecklingen.

1. Vid modellstart, kontrollera hur många som har ett respektive två tidigare barn och tiden sedan senaste födseln, uppdelat på moderns ålder. Håll första barnet låst under detta prov.
2. Följ andra och tredje barnet var för sig. Mät försöksstart, tid till födsel och andelen som inte går vidare inom uppföljningen. Pröva om en bättre starthistorik lyfter 2016 utan att skapa ett nytt överskott 2024.
3. Använd både årliga nivåer och treårsmedel. En platt kurva är fortfarande för hög i förändring jämfört med den svenska nedgången.

## Täckning och kontroller

I huvudprovet finns 480 celler med minst en svensk förstfödd. 357 har simulerade mammor i exakt samma publicerade åldersgrupp och år. De täcker 612 253 av 619 074 förstfödda, **98,9 procent**. För 6 821 används en närliggande ålder för att uppskatta syskonutfallet. Svenska förstfödslar saknas inte i summorna. I den styrda simuleringen användes en annan ålder vid 1 av 7 834 simulerade första förlossningar och 81 fick ingen kopplad far. Den höga andelen partner är en konsekvens av urvalsregeln och bör prövas separat.

Alla 3 600 årsbalanser sluter. De fria körningarna reproducerar de 1 800 tidigare årsraderna. En separat summering från de svenska cellerna kontrollerade alla 2 775 tilldelningar över de sju scenarierna, varje års senare födslar efter ordning och osäkerheten för syskonförändringen mellan ändåren.

## Vad låste vi?

[Eurostats svenska tabell](https://ec.europa.eu/eurostat/databrowser/view/demo_fordager/default/table?lang=en) gäller levande födda efter barnets ordning och den ålder modern uppnår under kalenderåret. [Vårt utdrag](eurostat61.csv) har 619 074 förstfödda 2012–2024. Av dem ligger 29 i gruppen 10–14 och 168 i gruppen 50+. Ingen har okänd ålder. Koderna 14 och 50 i [kontrolltabellen](support63.csv) står för de öppna grupperna. Födda med okänd ordning tilldelas ingen position.

Endast första barnet hämtas från statistiken som indata. Barn två, tre och fyra eller senare jämförs med observerade antal efter körningen. Statistiken är tidigare känd. Proven visar hur den givna modellen beter sig med låsta indata, utan ny anpassning. Förstfödda och därmed också totalen kan inte längre räknas som oberoende test på modellens förklaringsförmåga.

### Exakt antal per år och ålder

Vi startar med [de tidigare försöken](syskonintervall.md) och följer varje simulerad mammas barn. För varje års- och åldersgrupp av förstfödda räknar vi hur många senare barn som föds under vart och ett av de återstående åren. Även en mamma som aldrig får fler barn ingår i nämnaren. Ett andra barn vid en första tvillingförlossning räknas som syskon redan under det första året. Vid död eller utvandring tillkommer inga senare födslar i Sverige för den simulerade personen.

1. Ge varje svensk cell exakt sitt observerade antal första barn. Använd cellens simulerade genomsnittliga antal senare barn per förstfödd. Om en cell saknar simulerad mamma används närmaste tillgängliga ålder samma år, med den yngre vid lika avstånd. Antalet förstfödda står kvar på den publicerade åldern. Det är bara det fortsatta utfallet som då behöver skattas från en annan grupp.
2. Multiplicera och summera över första barnets år och ålder. Addera på ursprunglig riksskala alla födslar bland dem som redan hade barn när de kom in i modellen. Dessa födslar är oberoende av omfördelningen i detta räkneprov.
3. Gör även ett prov som bara låser årssumman. Skillnaden mellan den och den fullständiga låsningen visar vad åldersfördelningen bidrar med vid oförändrad simulerad miljö.

Exempelvis väger en svensk cell med 1 000 första barn och 100 simulerade förstföderskor varje kvinnas fortsatta barnafödande med tio. Om 15 av dem får ett andrabarn ett visst år ger det 150 andrabarn under det året. Detta är direkt standardisering. Alla svenska förstfödda representeras, men vi har inte individregister över vilka som faktiskt fick syskon.

### Styrda födslar inne i simuleringen

Det andra provet fördelar första förlossningarna i den levande befolkningen. Det tillåter ändringar i hushåll, partnerhistorik, beslut och senare födslar. Vi använder systematiskt urval ur årets svenska åldersfördelning med olika startpunkter spridda över 24 frön. Samma startår och frö får samma mål i samtliga varianter. Den simulerade populationen har 5 000 personer vid start. Den minsta enheten är därför stor. Vi kontrollerar att felet i årsantalet förstfödda över alla 24 frön ryms inom en simulerad födsel sammanlagt.

Inom året placeras förlossningarna slumpmässigt. Bland barnlösa i rätt ålder prioriteras kvinnor med en partner sedan minst nio månader. Finns ingen sådan väljs en kvinna i åldersgruppen utan att en far tillskrivs. Om hela åldersgruppen saknas används närmaste ålder. De öppna åldersgrupperna representeras av sina gränsåldrar. Denna särskilda körning ersätter första graviditeters förlopp, även dem som redan pågick vid starten. Flerbörd och familjehistorik hanteras vid förlossningen precis som för övriga födslar. Därför ska försöks- och förlusttal för första barnet inte analyseras i detta prov.

Fördelningen av vilka som blir mödrar är ett antagande. Även partnerurval och slumpföljder ändras. Skillnaden mellan den styrda simuleringen och den exakta omviktningen kan därför inte tillskrivas återkopplingar ensamma. Inget av proven ersätter tidigare barn som saknas i den syntetiska historiken för invandrade.

### Osäkerhet och reproduktion

[Specifikation](../specs/SPEC-063.md) · [Förutbestämd metod](../adrs/ADR-037.md) · [Födelsehistorik](../nativity/first_lock.py) · [Körningar](../nativity/first_panel.py) · [Beräkning](../nativity/first_report.py)

Sju scenarier med 24 frön 701–724, fria och styrda förstfödslar, ger 336 körningar. Åldersreglerna DPB, migrationen, de fyra tidsstegen per år samt vänte- och försöksparametrarna är oförändrade från jämförelsekörningarna. Antal räknas upp med respektive startbefolkning. De två varianterna med ändrad försökshastighet använder de [experimentella faktorerna](paritet.md). Dessa har tidigare anpassats till antal efter ordning under 2013–15.

Vi utelämnar ett frö i taget, beräknar om alla vikter och jämför samma frön i varje par. ± anger två standardfel med jackknife. Det är ett mått på känslighet för simuleringens slump, inklusive glesa åldersceller. Det täcker inte osäkerhet i modellval eller register. Vid systematiskt urval är frönas avrundningsfel kopplade, vilket gör felmåttet ungefärligt för den styrda körningen. Skillnader beräknas före avrundning.

Kör från repots rot med Python 3.12 och en ny utdatakatalog.

```powershell
python -m nativity.first_panel outputs/prov63 --workers 6
python -m nativity.first_report outputs/prov63
```

[Årsrader per körning](first63.csv) · [Mödrarnas fortsatta födslar per första år och ålder](cohorts63.csv) · [Underlag per ålderscell](support63.csv) · [Årsresultat](locked63.csv) · [Samtliga jämförelser](residual63.csv)

I årsresultaten skiljer `entry` ut födslar hos kvinnor med barn redan vid inträde och `new` räknar syskon efter första barn i simuleringen. I jämförelserna betyder `change` senare antal minus tidigare, `vs_free` skillnaden i förändring mot fri modell och `gap` skillnaden mot svensk förändring. `mae` är medelvärdet av de absoluta årsfelen 2020–24.
