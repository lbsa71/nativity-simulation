# Stannade fler vid två barn?

**Vi ser ingen snabb återhämtning för tredje barnet.** Med samma antagna störning ger ett eller två års väntan en uppgång som saknas i det svenska utfallet. Tre års väntan och ett permanent stopp ger exakt samma födelsetal i varje jämförd bana till och med 2024. Där slutar våra svenska data efter barnordning. Vi kan därför ännu inte avgöra hur många som slutligen stannar vid två.

![Antalet tredje barn 2024 och simuleringarnas intervall](tredje77.svg)

## Vad hade vi sett om familjerna bara väntade?

Med tidigare antaganden om ekonomi, tidigarelagda andrabarn och återgång till arbetsplatsen får vi 3 553 för många tredje barn 2022–2024. Vi prövar en extra tillfällig störning 2022 och ett mått på hur svårt hushållen har att förutse sin ekonomi. I samtliga alternativ nedan utom referensen påverkas cirka 1 448 tredje födslar 2022. Det antalet kommer från scenariot. Det är ingen uppmätt grupp familjer.

| Tredje barn | 2022 | 2023 | 2024 | Summa fel 2022–24 | Genomsnittligt absolut årsfel |
|---|---:|---:|---:|---:|---:|
| Sverige | 14 380 | 12 923 | 12 813 | – | – |
| [Tidigare modell](pandemi-syskon.md) | 15 885 | 14 053 | 13 731 | +3 553 | 1 184 |
| Alla väntar ett år | 14 437 | 14 243 | 13 891 | +2 454 | 818 |
| Alla väntar två år | 14 437 | 12 796 | 14 073 | +1 190 | 481 |
| Hälften väntar två år, övriga stannar vid två | 14 435 | 12 793 | 13 352 | +465 | 241 |
| Alla väntar tre år | 14 437 | 12 796 | 12 627 | −257 | 123 |
| Alla stannar vid två | 14 437 | 12 796 | 12 627 | −257 | 123 |

”Alla” avser bara de berörda i respektive modellår. [Årsresultat](siblings77.csv) är medel av 1 000 körningar per scenario, avrundade separat. Med två års väntan kommer cirka 1 447 uppskjutna födslar tillbaka 2024. Det ger **1 260 för många**. Även med halv återhämtning blir det 539 för många. Vid tre års väntan står 3 812 kvar i kön vid utgången av 2024. I stoppalternativet har exakt lika många lämnats kvar vid två barn.

**Det går att få en bra träff av andra skäl.** Om bara osäkerhet påverkar och alla väntar två år får modellen fem för många tredje barn 2024, men då också 1 311 för många 2022. Andra kombinationer av störningens storlek, väntetid och ny osäkerhet kan dölja en återhämtning. Åren var kända när proven formulerades. Den goda träffen ger därför ingen skattning av hur många som ändrade sin önskan.

## Vilka kvinnor följer vi?

[Human Fertility Database för Sverige](https://www.humanfertility.org/Country/Country?cntr=SWE&lastUpdate=20250724) ger svenska ålders- och barnordningstal till och med 2024. Vi använder kvinnans tidigare födslar som mått på barnantal. Ett tredje barn i hennes födelsehistoria kan vara det första med en ny partner. Uppgifterna visar varken gemensamt beslut, avsikt eller hur många barn som bor kvar i hushållet.

| År | Tredje barn i Sverige, alla åldrar | Kvinnoår med två barn, 25–44 år | Tredje barn, 25–44 år | Vid 2019 års frekvenser, 25–44 år |
|---|---:|---:|---:|---:|
| 2019 | 15 885 | 402 280 | 15 284 | 15 284 |
| 2020 | 15 457 | 401 831 | 14 972 | 15 327 |
| 2021 | 16 205 | 402 468 | 15 730 | 15 326 |
| 2022 | 14 380 | 403 036 | 13 997 | 15 238 |
| 2023 | 12 923 | 402 289 | 12 589 | 15 010 |
| 2024 | 12 813 | 400 793 | 12 521 | 14 721 |

[Kontrollen för ålder och antal tvåbarnsmödrar](age77.csv) multiplicerar varje ålders svenska födelsetal 2019 med respektive års faktiska antal kvinnoår med två barn. Av minskningen på 2 763 födslar mellan 2019 och 2024 i åldrarna 25–44 återstår cirka **2 200** efter den justeringen. Vi saknar fortfarande kontroll för tiden sedan andra barnet. År 2019 är ett jämförelseår. Frekvensen föll redan innan pandemin, från 51,6 till 47,9 per tusen 2016–2019 med lika vikt för varje ålder.

### Har äldre årskullar hunnit ikapp?

I [HFD:s kohorttabeller](cohorts77.csv) delar vi antalet som nått minst tre barn med antalet som nått minst två vid exakt samma ålder. Varje rad jämför kvinnor vid samma ålder. Sista kolumnen visar hur mycket kvoten i genomsnitt ökade fram till 50 år för kvinnor födda 1970–1974.

| Ålder | Fyllde åldern 2019 | 2021 | 2024 | Senare ökning i äldre årskullar |
|---|---:|---:|---:|---:|
| 35 | 30,04 % | 30,16 % | 28,70 % | +7,04 procentenheter |
| 38 | 32,73 % | 33,62 % | 33,40 % | +2,89 |
| 40 | 33,92 % | 34,37 % | 35,15 % | +1,18 |
| 42 | 35,19 % | 34,76 % | 35,76 % | +0,39 |
| 45 | 35,54 % | 35,46 % | 35,09 % | +0,05 |

**Det starkaste motargumentet mot ett allmänt permanent stopp är att kvoten vid 40 år fortfarande är hög.** Vid 45 år låg 2024 års kvot något lägre än 2019 men nästan exakt på 2020 års 35,10 %. De som fyllde 45 år 2024 var redan över 40 när pandemin kom. De säger lite om de yngre familjer som stod inför beslutet 2022.

Följer vi i stället samma årskull ser vi att kvoten för kvinnor födda 1986 ökade från 30,16 % vid 35 år till 33,40 % vid 38 år, alltså 3,24 procentenheter. För de tio årskullar som fyllde 38 år 2010–2019 var ökningen i genomsnitt 4,34. Även nämnaren ändras när fler får sitt andra barn. Jämförelsen mäter därför inte sannolikheten för ett tredje barn inom tre år efter det andra. För 1989 års kvinnor finns bara observationer till 35 års ålder.

## Hur prövades pandemin och osäkerheten?

[Förra provet](pandemi-syskon.md) innehåller tidigarelagda andrabarn, ändrat hemarbete och faktiska kostnadsförändringar. Det är referensen `both`. Huvudjämförelsen ger modellen förstfödda efter år och ålder som indata. Vi prövar fyra ytterligare mekanismer.

1. **Tillfällig störning.** Vi låter 8 % av annars realiserade tredje födslar 2022 påverkas. Detta är ett valt storleksprov. Året kan fånga många samtidiga händelser och ger ingen separat skattning av pandemin. Som kontroller flyttas störningen till 2018 eller ersätts med en tidigareläggning av tredje barnet på samma sätt som för andra barnet i förra provet.
2. **Osäker ekonomi.** [Konjunkturinstitutets hushållsbarometer](https://statistik.konj.se/PxWeb/pxweb/sv/KonjBar/KonjBar__hushall/hushall.px/) frågar hur lätt eller svårt det är att förutse hushållets ekonomi. Vi använder [Q140, ursprungliga nettotal](uncertainty77.csv), där högre värden betyder större förutsägbarhet. Riksgenomsnittet maj–september 2021 var 44,4. I september och oktober 2022 var det 14. Vi saknar en nivå före pandemin för denna fråga. Referensen kan därför själv vara påverkad av pandemin.
3. **Fördröjning och kombination.** För varje födelsemånad ser vi nio månader bakåt. Vi tar enbart underskott mot 44,4 och låter varje månad väga 1/12. Före mätstart i maj 2021 läggs inget påslag in. Vi antar att tio enheters gap under ett år påverkar 4 % av annars realiserade tredje födslar. Det ger 1,22 %, 8,96 % och 8,06 % under 2022–2024. När störningen kombineras med osäkerheten tillämpas den andra andelen på återstoden. [Alla antaganden per år](shocks77.csv). Vi varierar styrkan, fördröjningen och respondenternas ålder. KI mäter alla hushåll i respektive grupp. Samma kostnadsökning kan påverka både budget och oro.
4. **Vad händer sedan?** En separat slumpdragning väljer bland tredje födslar som annars hade ägt rum. De berörda grupperna följs efter moderns ålder och år sedan andra barnet, med sju år eller mer samlat. De hålls utanför vanliga försök till en tredje födsel. Vid uppskjutande får hela den kvarvarande gruppen barnet efter ett, två eller tre år. Det är ett optimistiskt antagande som bortser från svårare befruktning och förändrade relationer under väntan. Vid stopp lämnar de aldrig tvåbarnsgruppen för en tredje födsel. Vid blandning återkommer hälften efter två år. Därmed kan vi pröva skillnaden mellan utfall, men vi observerar aldrig en enskild familjs avsikt.

[Flöden och kvarvarande grupper](queue77.csv) är medelvärden. Vid ändrade gruppstorlekar bevaras reserverade antal så långt de ryms, med förtur för närmast förestående födslar. Överskjutande personer och utträde efter 55 års ålder redovisas som utgångar. Det förenklar flyttningar och dödlighet. Förändrade tredje födslar kan även påverka fjärde och senare födslar.

## Vad tillför de olika förklaringarna?

Med stopp under observationsperioden ger den tillfälliga störningen ensam ett kvarvarande fel på +233 tredje barn 2022 men över 900 för många både 2023 och 2024. **Osäkerheten kommer senare.** Med enbart KI-tillägget blir felen +1 311, −125 och −189. Kombinationen ger +57, −127 och −186. KI-serien ensam förklarar alltså inte inledningen i det här försöket.

- En flytt av tredje födslar till 2021 ökar det årets överskott från 247 till 759. Tillsammans med KI-ändringen blir överskottet 2022 ändå 772. En alternativ störning 2018 ger 1 502 för många 2022. Utan den tidigare modellens kostnadstryck lämnar de två nya tilläggen sammanlagt 3 557 för många tredje barn 2022–2024.
- Halverad respektive fördubblad känslighet för KI ger +1 019 respektive −2 804 tredje födslar över tre år. Med gruppen 25–34 år som källa blir felet −151 och med 35–49 år −990. Med tolv månaders förskjutning blir nettofelet bara +8, samtidigt som de enskilda åren avviker med i snitt 199. Storleken är osäker.
- Med fria förstfödda blir tredje barnets treårsfel −334 vid stopp och +1 105 vid två års väntan. Hela födelsetalet missar då årsgränsen med ett största fel på 11,61 % vid stopp. Med givna förstfödda återstår över tre år ett överskott på 1 508 syskon vid stopp, varav fjärde och senare barn bidrar med +2 481. Fel åt olika håll tar ut varandra.
- [Svenska undersökningar av avsikter 2012 och 2021](https://www.comparativepopulationstudies.de/index.php/CPoS/article/view/760) visar mer tvekan, särskilt bland unga och barnlösa. De föregår 2022 års ekonomiska försämring. [Registerstudien av pandemin](https://link.springer.com/article/10.1007/s10680-025-09744-8) ger tydligt stöd för att vissa andrabarn kom tidigare. Ingen av studierna avgör vad de svenska tvåbarnsmödrarna 2022 slutligen gjorde.

## Motprov mot målen

[Ordinarie prov](slump-och-precision.md) omfattar 2016–2024, 200 pilotbanor, 1 000 jämförelser och 200 syntetiska kontroller per scenario. 27 scenarier ger 37 800 banor. De fyra referenserna återskapar föregående körning. De givna förstfödda poängsätts inte separat i de villkorade proven.

| Största avvikelse | Mål | Tidigare modell | Tre år eller stopp |
|---|---:|---:|---:|
| Födda, år | 2 % | 2,95 % | 2,39 % |
| Födda, löpande netto | 1 % | 1,48 % | 1,48 % |
| Födda, löpande absolutfel | 1,5 % | 1,48 % | 1,48 % |
| Döda, år | 2 % | 3,80 % | 3,80 % |
| Döda, löpande netto | 1 % | 1,44 % | 1,44 % |
| Döda, löpande absolutfel | 1,5 % | 2,06 % | 2,06 % |
| Folkmängd | 0,25 % | 0,132 % | 0,161 % |
| Ålderspyramid | 0,25 procentenheter | 0,226 | 0,207 |

För 2022, 2023 och 2024 är de totala födelsefelen 1,57 %, 0,005 % och 0,145 % vid tre års väntan eller stopp. Vid slutet av 2024 är födelsenettot 0,59 % för högt. Största årsfelet inträffar nu 2020 och nettogränsen överskrids redan 2016. Alla 27 scenarier förkastas i det gemensamma provet (p = 1/1 001, gräns 0,05). Ingen körning klarar alla praktiska mål. Stoppmodellen förkastar 10 av 200 syntetiska kontroller. Vändpunkterna för samtliga födda ger p = 0,372.

Det svenska antalet tredje barn ryms inom varje års simulerade 95-procentsintervall 2022–2024 vid stopp och tre års väntan. Två års väntan ger 13 839–14 308 år 2024, över utfallet 12 813. Tredje barnet för hela 2016–2024 missar ändå rangprovet (p ≈ 0,001), bland annat med ett överskott på 1 137 redan 2020. Den parade skillnaden mot tidigare modell är −3 810 tredje barn 2022–2024 vid stopp, med ett simuleringsstandardfel på 5. Det omfattar inte osäkerhet i antagandena.

[Parade ändringar](paired77.csv) · [Årsfel](annual77.csv) · [Gränser](accuracy77.csv) · [Rangprov](ranks77.csv) · [Intervall](bands77.csv) · [Befolkningsbalans](ledger77.csv)

## Nästa skiljande observation

Behåll båda hypoteserna. Med tre års väntan ska den första gruppen från 2022 komma tillbaka 2025, omkring 1 447 möjliga återkomster före ytterligare utträden. Enligt stoppmodellen återkommer ingen av dem. Detta gäller bidraget från den berörda gruppen, inte hela förändringen 2025. Nya bortfall kan motverka det. Pröva utan omjustering när svenska utfall efter barnordning finns för 2025–2027. Följ dessutom tvåbarnsmödrar efter andra barnets födelsemånad under 24, 36, 48 och 60 månader, med ålder, utvandring och tid kvar i observationen. För att skilja ändrad avsikt från ofrivilligt uteblivna födslar behövs upprepade svar om försök och avsikter i samma familjer.

## Replikation

[Specifikation](../specs/SPEC-077.md) · [Beslut](../adrs/ADR-051.md) · [Scenarier](../nativity/third_panel.py). HFD Sverige, version 24 juli 2025, Max Planck Institute for Demographic Research och Vienna Institute of Demography, registerkälla SCB, bearbetningar enligt [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). SWEmic, SWEexposRRpac och SWEbirthsRRbo avser uppnådd ålder vid observation i hela år. SWEcft använder kumulerade Sb2x och Sb3x per 10 000 vid exakt ålder enligt [HFD:s metod](https://www.humanfertility.org/File/GetDocumentFree/Docs/methods.pdf). Dessa kontroller används inte för att välja modellparametrarna.

Första kommandot kontrollerar källorna och hämtar en ny KI-kopia. Andra kommandot använder frysta filer i docs och det lokala HFD-arkivet. Använd nya utmappar.

```powershell
$archive = "$env:USERPROFILE/Downloads/SWE (1).zip"
python -m nativity.third_data $archive outputs/kallkontroll77
python -m nativity.third_panel $archive outputs/replik77 --workers 8
```
