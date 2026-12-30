# När vänder Sveriges födelsetal?

[Uppföljning med statistiskt prov och strängare felgränser](slump-och-precision.md) När den årliga tillförseln av svenska födelse- och dödstal upphör missar modellen båda kraven.

**Den bästa efterhandsvarianten klarar nivåkraven under 52 av 54 år (96,3 %), men prickar inget av de 16 exakta vändåren.** Med ett års tolerans fångar den 12 av 16. Den ger också sju extra vändningar. Historiska förändringar tycks ha påverkat första barn och syskon på olika sätt. Det är särskilt tydligt när vi jämför uppgången 1985–1990 med nedgången 2021–2023.

![Födda och årsavvikelse 1971–2024](vandningar70.svg)

I figuren har modellen en direkt reaktion på ändrad föräldrapenning. Det gröna fältet visar ±5 % av SCB:s antal födda. År 1979 får modellen 90 909 barn mot 96 255 och 2011 får den 118 143 mot 111 770. Båda missarna kommer när modellen fortsätter i den tidigare riktningen efter att utvecklingen vänt.

## Vad förändrades?

Vi jämför skillnaden i antalet födda mellan två enskilda år. Kolumnerna för barnets ordningsnummer kommer från HFD. Sista kolumnen behövs för att nå SCB:s riksserie eftersom källorna har olika totaler. Siffrorna är avrundade till hela barn.

| År | Förändring SCB | Första | Andra | Tredje | Fjärde och senare | Källskillnad |
|---|---:|---:|---:|---:|---:|---:|
| 1974–1976 | −11 529 | −5 691 | −2 847 | −2 072 | −1 023 | +104 |
| 1985–1990 | +25 475 | +12 781 | +8 022 | +2 936 | +2 218 | −482 |
| 1990–1997 | −33 436 | −14 959 | −8 943 | −6 952 | −2 944 | +362 |
| 2020–2021 | +1 186 | −572 | +1 182 | +748 | −172 | 0 |
| 2021–2023 | −14 212 | −3 963 | −5 437 | −3 282 | −1 530 | 0 |
| 2023–2024 | −1 600 | −826 | −326 | −110 | −338 | 0 |

### Berodde det på hur många kvinnor som fanns i rätt ålder och med rätt antal barn?

För åldrarna 15–44 använder vi HFD:s kvinnoår med noll, ett, två respektive minst tre tidigare barn. För varje femårig åldersgrupp och barnantal är antalet födda B = E × r, där E är kvinnoår och r är födda per kvinnoår. Ändringen delas exakt i ändrad exponering gånger genomsnittlig frekvens och ändrad frekvens gånger genomsnittlig exponering. Resterande födslar och källskillnader visas separat. [Detaljer per ålder och ordningsnummer](components70.csv).

| År | Ändrat antal kvinnoår i grupperna | Ändrade födelsefrekvenser inom grupperna | Övrigt |
|---|---:|---:|---:|
| 1974–1976 | +175 | −11 813 | +109 |
| 1985–1990 | +1 926 | +24 010 | −461 |
| 1990–1997 | −1 096 | −32 702 | +362 |
| 2020–2021 | +214 | +1 039 | −67 |
| 2021–2023 | +225 | −14 520 | +83 |
| 2023–2024 | −328 | −1 322 | +50 |

Det mesta av förändringen i båda riktningarna ligger i frekvenserna inom grupperna. Ändrad partnerbildning, försök, graviditetsutfall, åldersförskjutningar inom femårsgrupper och tid sedan föregående barn kan alla påverka dessa frekvenser. Uppdelningen mäter inte hur många som vill ha barn eller slutligt barnantal.

## Fyra händelseförlopp och deras motprov

### 1974–1976. Färre tidiga födslar

Antalet förstfödda bland 15–24-åringar föll med 5 036. För hela gruppen 25–29 år föll antalet barn också, med 4 807. En [studie om tonårsfödslar i Sverige](https://pubmed.ncbi.nlm.nih.gov/10546309/) beskriver förändringar i rådgivning, sexualundervisning och aborttillgång 1975. Nedgången hade redan börjat.

Vi prövade en sänkning med 10 % under 20 och 3 % vid 20–24, i båda åren 1975–1976. Medelabsolut årsavvikelse sjönk från 5 380 till 3 605 barn jämfört med enbart åldersprofilen. Ett rent tonårsscenario har för liten målgrupp för att ensamt förklara nedgången. Förändringen vid 20–24 är en antagen utvidgning av hypotesen.

### 1985–1990. Både första barn och snabbare syskon

[Hoem om snabbhetspremien](https://journals.sagepub.com/doi/10.1177/000169939303600102) beskriver tvåårsregeln 1980 och utvidgningen till 30 månader 1986. Föräldrar kunde behålla det tidigare ersättningsunderlaget vid korta intervall. Det ger en konkret hypotes om tidigarelagda syskon.

Vi höjde frekvensen för andra och senare barn med 4 % under tre år efter vardera reformen. Under 1986–1990 minskar årsfelet från 4 615 till 3 126. Om vi dessutom lägger på en symmetrisk rekyl de tre följande åren blir det 4 134. När föregående trend redan ingår förbättrar snabbhetspremien en enskild träff i långprovet men ökar medelfelet för uppgången från 2 687 till 2 802. En del av förändringen kan fångas två gånger.

Förstfödda stod för ungefär hälften av ökningen. En regel som bara gäller korta syskonintervall lämnar den delen öppen. HFD:s uppdelning visar dessutom att fler kvinnoår utan tidigare barn bidrog med cirka 4 181 förstfödda, medan högre frekvenser bidrog med cirka 8 591 i åldrarna 15–44.

### 1990–1997. Arbetsmarknad, etablering och inkomstbortfall

I gruppen 20–29 år minskade antalet födda med 27 816. Första barn blev mer sällsynta, även när gruppen utan tidigare barn växte. En [svensk registerstudie av inträdet i moderskap 1986–1997](https://www.demographic-research.org/articles/volume/2/4) finner ett samband med lokal sysselsättning och egen arbetsinkomst, särskilt i yngre åldrar. [SCB diskuterar krisperioder och barnafödande](https://www.scb.se/hitta-statistik/redaktionellt/kvinnor-foder-farre-barn-efter-ekonomiska-kriser/).

Att lägga till föregående års förändring i nationell arbetslöshet minskade årsfelet 1991–1997 från 5 201 till 4 098. En tvåårig förskjutning av hela paketet med samhällshändelser och ekonomi gav 3 416. En längre väg från arbetsmarknad till familjebildning är värd att pröva. Nationell arbetslöshet ger ingen direkt uppgift om en enskild kvinnas anställning eller inkomster.

**Ett efterhandsprov gäller föräldrapenningen.** [Försäkringskassan, s. 79](https://www.forsakringskassan.se/download/18.2cd4bda718b78628931475/1707233524964/socialforsakringen-i-siffror-2014.pdf#page=79) redovisar för vanliga inkomstrelaterade dagar en sänkning från 90 till 80 % 1995 och till 75 % 1996, sedan en höjning till 80 % 1998. De reserverade dagarna hade delvis egna regler. [Propositionen från februari 1994](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/jamstalldhetspolitiken-delad-makt-delat-ansvar_gh03147/html/) gör en reaktion före 1995 tänkbar. När människor faktiskt fick kännedom om förändringen vet vi inte.

Vi antog symmetriskt 0,3 % ändrad födelsefrekvens per procentenhet ändrad ersättningsnivå. För 1995 sjönk prognosen från 110 484 till 107 095 mot 103 422 i Sverige. År 1998 höjdes den från 87 876 till 89 225 mot 89 028. Över 1991–1997 minskar årsfelet från 4 052 till 3 346 med direkt svar. Ett års fördröjning ger 3 591, omvänd riktning 4 757. Alla sju åren överskattas fortfarande med direkt svar. Detta prov gjordes efter att vi sett missen 1995. Samma års respons är en känslighetsanalys utan särskild modell för vem som kvalificerade sig för ersättning.

### 2020–2024. Ett tillfälligt lyft bland syskon och sedan ett brett fall

Från 2020 till 2021 ökade antalet andra och tredje barn tillsammans med 1 930 medan förstfödda minskade. Från 2021 till 2023 stod andra och senare barn för 10 249 av nedgången på 14 212. För andra barnet bidrog lägre frekvenser i åldrarna 15–44 med ungefär −4 439 och ändrad exponering med −1 030. Nedgången började [redan i början av 2022](https://pubmed.ncbi.nlm.nih.gov/38252183/). Hela 2022 års prisökningar kan därför inte användas som förklaring till de första födslarna som uteblev det året.

En [registerstudie om pandemin i Sverige](https://pubmed.ncbi.nlm.nih.gov/40691363/) finner ett mönster förenligt med tidigareläggning bland vissa grupper av Sverigefödda kvinnor. Vår serie gäller hela landet. En antagen reaktion på +3, −6 och +3 % under 2021–2023 sänker årsfelet 2022–2023 från 7 228 till 5 371. Enbart −6 % år 2022 ger 3 798. Inflationsförändringen ensam ger 5 249 och arbetslösheten ensam 7 347. Den starka träffen för ett antaget fall under ett känt nedgångsår är svag evidens för orsaken.

## Hur nära kommer vi 95 %?

Vi upprepar [föregående prov](sverige69.md) från december 1970. Inga återställningar av befolkningsstocken görs i huvudbanorna. Ålders- och könsfördelad migration är observerad. Dödligheten uppdateras från föregående års frekvenser. Varje år ska folkmängden ligga inom 1 %, pyramidavståndet inom en procentenhet, döda inom 10 % och födda inom 5 %. Minst 52 av 54 år måste klara alla fyra. Förändringar i antalet födda bedöms också mot föregående simulerade år. Rätt riktning betyder att förändringen har samma tecken som i SCB.

| Sammanhängande modell | Alla krav | Medelabsolut fel för födda | Rätt riktning av 53 |
|---|---:|---:|---:|
| Tidigare jämförelse | 44/54 | 2 988 | 36 |
| Ålder och födelseordning | 47/54 | 2 970 | 36 |
| Ålder och fortsatt halv trend | 48/54 | 2 566 | 34 |
| Daterade händelser och ekonomi | 45/54 | 2 996 | 32 |
| Samma paket med halv effekt | 48/54 | 2 799 | 36 |
| Trend och direkta händelser utan rekyl | 50/54 | 2 484 | 34 |
| Därtill föräldrapenning med ett års fördröjning | 51/54 | 2 435 | 34 |
| Därtill föräldrapenning samma år i stället | **52/54** | **2 367** | **35** |

De första 20 varianterna nådde som bäst 48/54. Efter granskning av rekylerna tillkom sju prov. Där kombineras den tidiga förändringen 1975–1976, snabbare syskon utan automatisk rekyl och enbart pandemiårets negativa impuls 2022. Att vända tecknen på de tre impulserna i trendmodellen ger fortfarande 49/54, men felet stiger till 2 898. Två års förskjutning ger 44/54. De tre sista varianterna prövar ersättningsnivåerna. Vi behåller alla 30 varianter och lika många ettårsprov.

### Varför 52 träffar är skört

- Den direkta ersättningsvarianten klarar alla tio tidigare missade år och tappar två andra, 1979 och 2011. För 2016–2024 klarar den nio av nio år men bara fyra av nio riktningar. År 2024 ger den 10 545 230 invånare, 96 922 födda, 95 447 döda och 0,68 procentenheters pyramidavstånd. Befolkningsfelet är större än i föregående modell.
- Skillnaden mellan 50 och 52 träffar kommer från 1995 och 2017. När små födelsekullar från 1990-talet själva når barnafödande ålder ändras 2017 års prognos från 121 212 till 121 142. Dessa 70 barn flyttar felet från 5,02 till 4,96 %. Ingen separat korrigering gjordes för 2017. År 2006 ligger felet på 4,994 %. Med 4,9 % som gräns blir det bara 50 träffar.
- Vid ny observerad öppning varje år klarar samma variant 51/54 år. Dess nominella 95-procentiga födelseintervall täcker 34/35 år med en genomsnittlig full bredd på 11,36 % av prognosen. Detta är ett annat mått än att träffa inom 5 %. [År 2025 separat](check70.csv) blir det 96 801 födda mot 97 491 (0,71 % fel). Den enklare åldersprofilen kommer närmare med 97 868. Utfallet var redan känt. År 2025 ingår inte i 54-årsprovet.

### Träffar vi vändpunkterna?

En topp ligger strikt över båda grannåren, en botten strikt under dem. Vi matchar samma sorts vändning i första hand exakt, därefter högst ett år ifrån, tidigast först vid lika avstånd. Varje vändning räknas en gång. Ändå ligger den nya modellen ofta efter eftersom föregående års observerade födslar är utgångspunkten.

| Serie | Exakt | Ett år tidigt | Ett år sent | Uteblivna | Extra |
|---|---:|---:|---:|---:|---:|
| Tidigare modell | 0 | 0 | 16 | 0 | 1 |
| Direkt ersättningsvariant | 0 | 1 | 11 | 4 | 7 |
| Tidigare modell, treårsmedel | 1 | 0 | 7 | 0 | 0 |
| Direkt ersättningsvariant, treårsmedel | 3 | 1 | 4 | 0 | 2 |

År 1990 blir en lokal botten i modellen mellan två närliggande toppår trots att Sverige då har en topp. Med centrerade treårsmedel träffar vi bottnarna 1978, 1983 och 1999. Samtliga fyra utjämnade toppar hamnar ett år fel. Utjämningen görs bara vid utvärderingen. Ingen av de 30 banorna träffar fler än tre av de 16 exakta årsvisa vändningarna. [Enskilda vändningar](dates70.csv) · [Samtliga tidstester](timing70.csv).

**Slutsats.** Vi har en användbar jämförelse för årliga nivåer. Den visar varken att mekanismerna är identifierade eller att vändpunkterna kan förutsägas. Nästa prövning bör använda information från tiden före födseln, med månadsvisa födslar, tid sedan föregående barn och sysselsättning i relevanta åldrar. Förhandslås datum och effekter på riksdata och pröva sedan mot nya grupper eller regioner. Behåll årsmodellens tio tidigare missar som diagnos, utan fler årsspecifika undantag.

## Reproduktion och avgränsningar

[Beräknade signaler](signals70.csv) · [Fönster och förlorade träffar](windows70.csv) · [Alla årsfel](errors70.csv) · [Poäng och intervall](scores70.csv) · [Specks](../specs/SPEC-070.md) · [Beslut](../adrs/ADR-044.md).

[Prognosen](../nativity/turning_panel.py) delar föregående års födda i SCB:s ålderstabeller efter HFD:s dåvarande andelar per modersålder och ordning. Varje cell skalas med förhållandet mellan simulerad och föregående observerad exponering, uppskattad från kvinnor i åldrarna a−1 och a vid årets ingång. Yttergrupperna representeras av 12 och 55. För ordning används förra årets andelar. Vi simulerar ännu inte årliga övergångar i kvinnornas barnantal i denna riksmodell. Årets HFD-exponeringar används enbart i efteranalysen. Utfallen jämförs med SCB:s nationella totalsiffror. Skillnader mellan SCB-tabellerna ligger kvar enligt [källkontrollen](sverige69.md).

[Antagna samband](../nativity/turning_signals.py) är tillägg till förra årets nivå. Trend betyder halva föregående relativa förändringen i födda per kvinna 15–44, begränsad till ±4 %. Arbetslöshetens ökning med en procentenhet ger −2 % för första barn före 30 och −1 % i övrigt. BNP-tillväxt per invånare över 2 % ger +0,5 % per överskjutande procentenhet, med samma lutning nedåt. En procentenhets inflationsökning ger −0,5 %. Varje kanal begränsas till ±4 %, de ekonomiska tillsammans till ±6 %. Årets ekonomiska signal använder högst föregående år. Vid saknad arbetslöshetsförändring sätts bidraget till noll, vilket gäller 1978–1983 och 1989–1990. Årliga uppdateringar innebär att ett tillfälligt påslag inte garanterar oförändrat slutligt barnantal.

[Ekonomiska indata](macro70.csv) kommer från Världsbankens svenska årsserier för [arbetslöshet, nationell skattning](https://data.worldbank.org/indicator/SL.UEM.TOTL.NE.ZS?locations=SE), [real BNP per invånare, tillväxt](https://data.worldbank.org/indicator/NY.GDP.PCAP.KD.ZG?locations=SE) och [KPI-inflation](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG?locations=SE). WDI-version 16 december 2026, urval 1967–2024. Historiska definitioner och revideringar kan påverka resultaten. Vi har ingen garanti för att varje års slutliga statistik var känd vid beslutstillfället.

[HFD. Human Fertility Database](https://www.humanfertility.org/Country/Country?cntr=SWE&lastUpdate=20250724), Max Planck Institute for Demographic Research (Germany) and Vienna Institute of Demography (Austria), Sverigeversion 24 juli 2025. Registerkälla SCB. Vi bearbetade SWEbirthsRRbo och SWEexposRRpa enligt [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). I komponentfilen står 0 och 45 i ålderskolumnen för under 15 respektive minst 45. Order 4 samlar fjärde och senare barn. Små differenser uppstår vid avrundning.

Med Python 3.12 och det lokala HFD-arkivet körs följande till en ny katalog.

```powershell
python -m nativity.turning_panel "$env:USERPROFILE/Downloads/SWE (1).zip" outputs/replik70
```

Short återger föregående modell, age lägger till åldersprofil, trend lägger till halv trend. Economy kombinerar jobs, growth och prices. Events kombinerar prevention, spacing och pandemic med rekyl. All kombinerar events med economy. Direct använder de direkta impulserna utan rekyl. Omit tar bort angiven komponent från trend_direct. Benefit_now, benefit_lag och benefit_reverse utgår från trend_direct. Suffixet _one anger ny observerad öppning varje år. Fönstret start till end bedömer åren efter start till och med end. Hela föregående referensbanan samt ettårsproven kontrolleras exakt före export.
