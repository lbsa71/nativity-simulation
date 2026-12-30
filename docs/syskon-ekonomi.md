# Syskonbeslutet och hushållsekonomin 2022–2024

[Uppföljningen om pandemin](pandemi-syskon.md) prövar tidigarelagda andrabarn och återgång till arbetsplatsen med samma ekonomiska antaganden.

**Den ekonomiska pressen kommer för sent för att förklara merparten av fallet 2022 i det här försöket.** Sverige fick 6 771 färre syskon än 2021. Med första barnet givet efter år och ålder ger referensen en nedgång på 640. När vi lägger till ändrade priser, räntor, boendeutgifter och inkomster ökar nedgången till 1 300. Ekonomin bidrar därmed med ungefär 660 färre syskon i modellen. Det motsvarar knappt en tiondel av den observerade minskningen. Vi har ingen skattning av hur många par som faktiskt ändrade sitt beslut av ekonomiska skäl.

![Svenska syskonfödslar med och utan ekonomisk press](syskon75.svg)

| År | Sverige | Referens med givna förstfödda | Med ekonomi | Kvarvarande fel | Minskning av modellfelet |
|---|---:|---:|---:|---:|---:|
| 2021 | 66 467 | 66 458 | 66 458 | −9 | Före försöket |
| 2022 | 59 696 | 65 818 | 65 159 | +5 463 | 10,8 % |
| 2023 | 56 218 | 64 939 | 58 069 | +1 851 | 78,8 % |
| 2024 | 55 444 | 62 994 | 56 243 | +799 | 89,4 % |

Över 2022–2024 minskar överskottet från 22 393 till 8 113 syskon, eller 63,8 %. Med fritt simulerade förstfödda minskar motsvarande fel från 24 989 till 10 488. Alla åren har redan granskats. Försöket gäller en förklaring i efterhand och ger inget oberoende mått på prognosförmåga.

## Vilket barn?

I [den föregående granskningen](avvikelser.md) låg syskonantalet 6 672 för högt 2022. Genom att ge modellen rätt förstfödda från 2016 sjunker felet bara till 6 122. Huvuddelen finns alltså kvar hos dem som redan fått barn.

| Modellfel med ekonomisk press | 2022 | 2023 | 2024 |
|---|---:|---:|---:|
| 1→2 | +2 917 | −393 | −1 087 |
| 2→3 | +1 720 | +1 299 | +855 |
| 3→4 och senare | +826 | +945 | +1 032 |
| Alla syskon | +5 463 | +1 851 | +799 |

Den till synes goda träffen 2024 beror delvis på att för få andrabarn uppvägs av för många senare barn. Det gäller även 2023. [Årstalen per scenario och barnordning](siblings75.csv) visar alla nio åren. Talen är avrundade var för sig.

## Hände det verkligen redan 2022?

[SCB rapporterade](https://www.scb.se/hitta-statistik/statistik-efter-amne/befolkning-och-levnadsforhallanden/befolkningens-sammansattning-och-utveckling/befolkningsstatistik/pong/statistiknyhet/befolkningsstatistik-forsta-halvaret-2022/) 3 906 färre födda redan första halvåret 2022 än samma månader 2021. Nedgången syntes under var och en av de sex månaderna. Den statistiken omfattar alla födda. [Riksbanken beslutade den 28 april 2022](https://www.riksbank.se/sv/press-och-publicerat/nyheter-och-pressmeddelanden/pressmeddelanden/2022/reporantan-hojs-till-025-procent/) att höja reporäntan från noll.

Vi räknar nio månader bakåt från varje födelsemånad. Då motsvarar födslar 2022 ungefär april 2021 till mars 2022. Det är en förenklad tidpunkt för befruktning. Beslutet att börja försöka kan ligga ännu tidigare. Under denna period var snitträntan på befintliga bolån 1,50 % mot 1,63 % under motsvarande period ett år tidigare. Snittet steg till 2,17 % respektive 3,67 % i de två följande perioderna. Förväntningar om kommande räntor mäts inte.

**Ett avsiktligt felaktigt motprov** använder i stället ekonomin samma månad som barnet föds. Då krymper syskonfelet 2022 till +694 och 2023 till +175. År 2024 blir det +8 231. En beräkning på samma kalenderårs kostnader kan alltså ge en övertygande men tidsmässigt orimlig förklaring av beslutet före graviditeten.

### Svensk frekvens vid jämförbara åldrar

[HFD:s registerbaserade frekvenser](frequency75.csv) per 1 000 kvinnoår med rätt antal tidigare barn, med lika vikt för varje ålder 25–39. Vi har använt respektive riskgrupp, exempelvis ettbarnsmödrar för andra barnet.

| Ordning | 2020 | 2021 | 2022 | 2023 | 2024 | Ändring 2021–22 |
|---|---:|---:|---:|---:|---:|---:|
| Första | 90,4 | 89,6 | 82,5 | 79,6 | 77,8 | −7,9 % |
| Andra | 186,6 | 193,0 | 175,5 | 170,4 | 171,4 | −9,1 % |
| Tredje | 59,5 | 62,6 | 56,5 | 51,2 | 51,6 | −9,8 % |

**Uppgången 2021 spelar roll.** Jämfört med 2020 är frekvenserna 2022 för andra och tredje barnet 6,0 respektive 5,1 % lägre. Att några födslar tidigarelades till 2021 är en möjlig delförklaring. Det räcker inte att hänvisa till ett högt jämförelseår. En annan kontroll är [SCB:s analys av sammanboende, sidan 14](https://www.scb.se/contentassets/7f824bd27e9e40798e5bc576964a31af/be0401_2024i70_br_be51br2402.pdf#page=14). Över den längre perioden 2012–2022 syns där störst nedgång före första barnet och ingen tydlig nedgång för tredje och fjärde. Vårt korta årsfall bland alla i riskgruppen säger något annat än en längre trend bland dem som bor med partner.

## Hur samverkar kostnaderna?

Vi körde samtliga 16 kombinationer med låsta förstfödslar. Varje rad nedan jämför med samma referens. Negativa tal betyder färre syskon.

| Förändring i simuleringen | 2022 | 2023 | 2024 | 2022–24 |
|---|---:|---:|---:|---:|
| R · enbart räntor | 0 | −1 298 | −4 531 | −5 829 |
| I · enbart prisökningar utanför boendet | −569 | −7 246 | −10 880 | −18 695 |
| H · enbart hyra och el | −1 110 | −2 757 | −642 | −4 510 |
| M · enbart inkomstutveckling | 0 | 0 | 0 | 0 |
| RIHM · alla fyra | **−660** | **−6 869** | **−6 751** | **−14 279** |
| Skillnad mot summan av enskilda förändringar | +1 020 | +4 432 | +9 303 | +14 754 |

Det finns viss förstärkning. Ränta och inflation utanför boendet tillsammans ger ytterligare 1 396 färre syskon under tre år än summan av deras isolerade förändringar. Men inkomstutvecklingen bromsar nedgången kraftigt. Lägger vi till inkomster sist i körningen blir det 17 107 fler syskon än när vi bara ändrar kostnaderna. Under 2022 mildrar även de låga låneräntorna trycket med 233 syskon när räntan läggs till sist.

Detta beror delvis på konstruktionen. Modellen tillåter högre inkomster att återställa den vanliga födelsefrekvensen när kostnader pressar ned den. En förbättring över referensen ger inget extra påslag. Därför blir inkomstens isolerade effekt noll. Senare års födslar påverkas också av hur många som gick vidare året före. [Alla samspelsmått](effects75.csv) innehåller parade Monte Carlo-standardfel. För den samlade förändringen 2022 är standardfelet 7 barn och för treårssumman 11. Det mäter bara simuleringens slumpvariation. Val av budget, skulder och hur hushållen reagerar är betydligt osäkrare.

### Vem pressas mest?

Modellens beräknade förändring av marginalen för ett sammanboende hushåll med ett barn i kronor per månad jämfört med en jämn utveckling. Årtalet avser födelseåret. Beloppen är medel över de tolv tidigare beslutsmånaderna.

| Boende | 2022 | 2023 | 2024 |
|---|---:|---:|---:|
| Hyresrätt | +20 | −896 | −474 |
| Bostadsrätt | +127 | −1 711 | −2 462 |
| Ägt småhus | −184 | −2 750 | −3 043 |

Här ligger elpriset bakom en tidig skillnad mellan boendeformer. Lånekostnaden får betydligt större betydelse senare. Detta är räkneexempel. Vi saknar hushållens faktiska lånebelopp, bindningstider och möjlighet att ändra konsumtion. Ett positivt årsmedel kan dölja enskilda månader med press.

## Hur beroende är resultatet av antagandena?

| Alternativ, givna förstfödslar | Fel 2022 | Fel 2023 | Fel 2024 | Absolut årsfel i snitt 2022–24 |
|---|---:|---:|---:|---:|
| Utan tillägg | +6 122 | +8 721 | +7 550 | 7 464 |
| Huvudprov, 20 % marginal | +5 463 | +1 851 | +799 | 2 704 |
| 10 % marginal | +4 640 | −10 438 | −13 509 | 9 529 |
| 30 % marginal | +5 718 | +5 055 | +4 266 | 5 013 |
| Utan bolån | +5 230 | +3 296 | +4 701 | 4 409 |
| Dubbelt så stor skuld | +5 617 | +336 | −4 790 | 3 581 |
| Nya och omförhandlade räntor | +5 341 | −997 | −1 844 | 2 727 |
| Elpris jämfört med 2019 | +5 831 | +2 903 | +1 465 | 3 400 |
| Tolv månaders förskjutning | +5 550 | +3 445 | −694 | 3 230 |
| Halverat genomslag | +5 803 | +5 285 | +4 199 | 5 096 |
| Samma månad som födseln, tidskontroll | +694 | +175 | +8 231 | 3 033 |

Den mycket känsliga marginalen på 10 % ger färre födslar än vad Sverige faktiskt hade 2023–2024. Vår modell kan ännu inte avgöra hur många hushåll som hade små respektive stora marginaler. Ingen parameter har optimerats på de här födelseutfallen.

## Klarar modellen målen?

**Nej.** Alla 27 scenarier underkänns i det gemensamma rangprovet och i den separata årsvisa syskonjämförelsen över hela perioden, p = 1/1 001 i båda. Inga av de 27 000 jämförelsebanorna klarar alla praktiska mål. I huvudprovets 200 syntetiska kontroller förkastades 10 av det gemensamma provet. Det avser slumpen i modellen. Källornas mätfel och okända ekonomiska beteenden ingår inte i intervallet.

| Största fel vid något årsslut 2016–2024 | Gräns | Givet första barn, utan ekonomi | Givet första barn, med ekonomi | Fritt första barn, med ekonomi |
|---|---:|---:|---:|---:|
| Födda, år | 2 % | 8,72 % | 5,22 % | 12,54 % |
| Födda, ackumulerat netto | 1 % | 2,55 % | 1,48 % | 3,83 % |
| Födda, ackumulerat absolut | 1,5 % | 2,91 % | 1,55 % | 4,10 % |
| Döda, år | 2 % | 3,79 % | 3,80 % | 3,78 % |
| Döda, ackumulerat netto | 1 % | 1,44 % | 1,44 % | 1,44 % |
| Döda, ackumulerat absolut | 1,5 % | 2,06 % | 2,06 % | 2,06 % |
| Folkmängd | 0,25 % | 0,139 % | 0,139 % | 0,181 % |
| Ålderspyramid, procentenheter | 0,25 | 0,344 | **0,241** | 0,400 |

Ålderspyramiden klarar målet i huvudprovet först när vi också ger modellen första barnet. I den fria jämförelsen minskar största årsfelet i alla födda från 19,57 % till 12,54 %. Det ackumulerade överskottet i födda minskar från 40 678 till 26 177 på nio år. Det största ackumulerade nettofelet med givna förstfödslar uppstår redan 2016. Inget tillägg från 2022 kan reparera den missen. Dödlighetsregler och bruttoflytt har hållits oförändrade. Registerdifferenserna redovisas efter poängsättning och har inte använts för att styra modellen.

[Årsfel](annual75.csv) · [Gränser och träffar](accuracy75.csv) · [Rangtest](ranks75.csv) · [Intervall](bands75.csv) · [Befolkningsbalans](ledger75.csv)

## Inkomst, boende och antaganden

- [Svenska månadsserier](monthly75.csv) för 2019–2024. [SCB TAB5782](https://statistikdatabasen.scb.se/api/v2/tables/TAB5782/metadata?lang=sv) ger MFI:s bostadslån till hushåll. Årsmedlen 2019–2023 reproducerar den tidigare ränteserien. [TAB5160](https://statistikdatabasen.scb.se/api/v2/tables/TAB5160/metadata?lang=sv) ger hyra 4103 och el 4502 och 4703. [TAB6597](https://statistikdatabasen.scb.se/api/v2/tables/TAB6597/metadata?lang=sv) ger KPI. Vår egen varukorg utanför boende använder avdelningar 01–13 utom 04 och fasta vikter från januari 2020. Vissa historiska serier är tillbakaräknade. Totalt KPI används enbart vid omräkning av fasta inkomster.
- [SCB TAB1123](https://statistikdatabasen.scb.se/api/v2/tables/TAB1123/metadata?lang=sv) ger medianen för ekonomisk standard exklusive kapitalvinster hos 30–49-åriga sammanboende med barn. Föregående avslutade års nivå gånger årsmedel för KPI används i förhållande till 2020. Det är en gemensam uppskattning av nominell inkomstutveckling. Alla serier avser reviderade historiska utfall och hushållen antas inte känna till framtida ekonomiska utfall. SCB anger ett mindre tidsseriebrott 2022 för växelvis boende.
- [Hushållsunderlag](households75.csv) från [TAB4377](https://statistikdatabasen.scb.se/api/v2/tables/TAB4377/metadata?lang=sv) och [TAB4479](https://statistikdatabasen.scb.se/api/v2/tables/TAB4479/metadata?lang=sv). Vi använder 2020 års median för disponibel hushållsinkomst och medianandel till boende var för sig. Vi viktar efter antal personer per boendeform hos sammanboende med ett respektive två hemmaboende barn. För minst tre används den samlade fördelningen för sammanboende med barn på grund av saknade celler. Hemmaboende barn, biologiskt barnantal och antalet barn en kvinna har fött kan skilja sig. Ensamstående har inte en egen budget här.
- **Kontroll mot boendeutfall.** [Separat jämförelse](burden75.csv) av beräknad boendeandel med SCB:s senare medianer. Åtta av nio ligger inom respektive publicerad felmarginal både 2021 och 2024. Det genomsnittliga absoluta felet är 0,98 respektive 0,65 procentenheter. Grupperna överlappar och undersökningens marginal gäller skattningen av medianen. Den prövar inte modellens antaganden om barnafödande. TAB4377 har inga observationer för 2022–2023.
- **Budget.** Vi räknar mot samma månad 2020 med 2 % nominell årlig utveckling och oförändrad ränta som referens. Marginalen är inkomsten efter antagna utgifter. I huvudprovet antas 20 % kvar. Annan konsumtion utanför boendet tar återstoden efter boende och marginal. El antas ta 2 % av inkomsten i lägenhet och 4 % i småhus. Hyresgästens övriga boendeutgift följer hyran. För ägt boende antas lån på två gånger startårets disponibla årsinkomst och förändring i bruttoränta utan skattejustering. Övriga ägarkostnader inklusive avgifter följer referensutvecklingen. Kalkylen saknar bland annat individuella räntebindningar, elstöd och förändrade amorteringar.
- **Koppling till födelse.** [Månadsberäkningar](margins75.csv) visar komponenterna som andel av den beräknade referensinkomsten. Summera bara de komponenter som ingår i scenariot. Dela återstående marginal med startmarginalen, begränsa kvoten till 0–1 och ta kvadratroten. Medelvärdet över månader och boendeformer multiplicerar den tidigare syskonrisken efter ålder, barnantal och tid sedan födsel. [Årsfaktorer](factors75.csv). Utfallen räknas vidare i varje bana. Detta är ett prov av reducerad födelsefrekvens. Vi observerar varken faktisk försöksstart, beslut att vänta, medicinska hinder eller hur många som får barn senare.
- **Kontroller.** [HFD Sverige](https://www.humanfertility.org/Country/Country?cntr=SWE&lastUpdate=20250724), version 24 juli 2025, Max Planck Institute for Demographic Research och Vienna Institute of Demography, registerkälla SCB, bearbetningar enligt [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). SWEbirthsVVbo fördelas på heltal efter uppnådd ålder med största rest och avrundad årssumma. SWEmic används endast för uppföljning. De 25 villkorade varianterna poängsätter aldrig förstfödda som prognos. De två fria använder tidigare PEHD. Den fria referensen återskapar tidigare resultat exakt. Samtliga följer [samma prov](slump-och-precision.md) med 200 pilotbanor, 1 000 jämförelsebanor och 200 syntetiska kontroller per scenario.

## Nästa avgörande motprov

Följ ettbarnsmödrar och tvåbarnsmödrar efter **vilket år och vilken månad det senaste barnet föddes**. Pröva om en kortare väntan under 2021 ger en tillfällig brist på hushåll som är redo 2022. Jämför samma avstånd till föregående barn i flera årskullar. Ett kvarstående fall inom samma intervall talar emot en ren förskjutning. Jämför också hushåll med olika låneexponering och elprisområden. Om nedgången också föregår prisökningen hos lågt exponerade familjer behöver vi söka andra tidiga mekanismer.

## Reproduktion

[Specifikation](../specs/SPEC-075.md) · [Metodbeslut](../adrs/ADR-049.md). Kör i projektets Pythonmiljö. Välj nya utdatakataloger. Första kommandot med Python hämtar nya SCB-kopior för jämförelse. Körningen använder frysta filer i docs. Råarkivet stannar lokalt.

```powershell
$archive = "$env:USERPROFILE/Downloads/SWE (1).zip"
python -m nativity.pressure_data outputs/kallor75
python -m nativity.pressure_observed $archive outputs/kontroll75
python -m nativity.pressure_panel $archive outputs/replik75 --workers 8
```
