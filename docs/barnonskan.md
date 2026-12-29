# Varför vill vi ha ett barn till?

Även det första barnet räknas. Forskningsanteckning 29 december 2026 · [Samhället runt beslutet](aterkopplingar-evidens.md) · [Forskningsplan](forskningsplan.md) · [Körda scenarier](phase-1-counterfactuals.md)

**Arbetsfråga.** Kan samma sätt att värdera förändrade livsvillkor och erfarenheter förklara att både barnönskan och barnafödandet förändras? Pröva också om en särskild bestående motivation över huvud taget behövs. Ett stabilt personlighetsdrag, en stabil regel för hur man värderar erfarenheter och en konstant önskan om nästa barn är tre olika antaganden.

Ett par kan efter första barnet både längta mer efter ett syskon och bli mer rädda för att tiden med det första barnet inte ska räcka. Om båda reaktionerna växer lika mycket kan ett enda nettomått stå still. Vid bättre tillgång till hjälp kan just den familjen reagera starkt. En familj som var likgiltig från början kan reagera svagt. **Skillnaden i reaktion är en förutsägelse att pröva.**

Två fördjupningar gäller [vem som förväntas försvara sitt val](normer.md) och [förlossningsrädsla, kejsarsnitt, bedövning och hemförlossning](forlossning.md). De utvecklar D5 och D7 respektive D1 och D9 nedan.

## Tre fynd som ändrar hur vi bör läsa kartan

1. **Höga ideal kan följa med en starkare avsikt.** I [Billingsley, Mollborn och Neyers studie](https://onlinelibrary.wiley.com/doi/10.1111/jomf.70118) av 3 232 personer i svenska GGS 2021 samvarierade intensiva föräldraideal positivt med avsikten att någon gång bli förälder och med avsikten att få ett tredje eller senare barn. Det motsäger en generell negativ tolkning. En person som redan planerar barn kan också börja omfatta idealen. Fråga separat om egna ideal, andras krav och avståndet till vad man själv orkar.
2. **Uttalade planer kan ändras även om många fortfarande vill bli föräldrar någon gång.** [Två svenska GGS-omgångar 2012 och 2021](https://www.comparativepopulationstudies.de/index.php/CPoS/article/view/760) visar svagare avsikter och mer osäkerhet. En [nordisk översikt 1970–2021](https://www.sciencedirect.com/science/article/pii/S1472648325005498) beskriver en stabil hög andel som vill bli föräldrar. Jämför samma ålder, barnantal, ordalydelse, tidshorisont och svarsalternativ innan man drar slutsatser om en trend. Upprepade tvärsnitt visar inte hur samma individer ändrat sig.
3. **Första barnets betydelse för nästa är osäker.** I [en Stockholmskohort](https://pubmed.ncbi.nlm.nih.gov/11950179/) följdes en negativ första förlossningsupplevelse av längre intervall och färre senare barn. [En annan svensk kohort med 547 förstföderskor](https://pubmed.ncbi.nlm.nih.gov/24266603/) fann inget motsvarande samband för negativ upplevelse. [En tysk panelstudie](https://pubmed.ncbi.nlm.nih.gov/26238935/) kopplar försämrat välbefinnande kring första barnet till lägre sannolikhet för ett andra. Förlossningsupplevelse, allmänt välbefinnande och viljan att försöka igen behöver var sitt mått.

## Vad körs i dag?

[Fas 1](../nativity/fertility.py#L55) fördelar förväntade antal kvinnor 15–49 år mellan tillstånd. Med n tidigare barn gäller följande syntetiska beräkning.

| Steg | Beräkning och begränsning |
| --- | --- |
| Motivation | Vid inträdet som 15-åring får 75 % i A–C värdet +0,9 och övriga −0,9. I D sjunker andelen till 57 % mellan inträdesåren 1965 och 2025. En tilldelad grupp följer personen. [Indata](../nativity/inputs.py#L52) |
| Önskan | Sannolikhet = logistisk funktion av (0,75 − 0,67 × n + motivation − alternativvärde). Alternativvärdet ökar till 0,65 i B och D. Samma förändring i summan ger samma sannolikhet oavsett vilken term som ändrats. |
| Gemensam vilja | Antal med partner efter årets relationssteg × sannolikheten för önskan × 0,84. Den andra personens uppfattning mäts inte separat. |
| Avsikt och försök | Gemensam vilja × 0,63 × en ålderskurva. Kurvans topp förskjuts 1,75 år per barn upp till tre. Av dessa avsikter går 82 % vidare till försök i beräkningen. |
| Födsel | Försök multipliceras med två åldersberoende sannolikheter för befruktning och levande födsel. En separat väg bland dem med partner utan modellerad avsikt använder periodens grundrisk och samma två sannolikheter. Där saknas separata förlopp för preventivmedel, graviditetsförlust och avbrytande. |

I [resultatet 2025](phase-1-counterfactuals.md) har A, B och C 58,45, 46,64 respektive 61,07 procent med beräknad barnönskan bland kvinnor 15–49. Summerad fruktsamhet är 1,964, 1,780 respektive 1,430. A och C använder samma önskefunktion i samma tillstånd. Färre födslar utan föregående avsikt ändrar vilka barnantal som finns i befolkningen. **Sammansättningen ensam kan alltså flytta genomsnittet.** Standardisera även på ålder och tidigare barnantal. Resultaten är syntetiska.

## Tio möjliga delar av värderingen

Fråga varje person för sig om nästa barn. Dokumentera både vad som lockar och vad som tar emot. En rapporterad anledning kan påverka beteendet direkt, till exempel genom socialt tryck, utan att personen själv börjar längta. Tabellens sista kolumn anger det närmaste forskningsstödet och vad som återstår.

| Dimension | Vad som kan locka | Vad som kan ta emot | Belägg och avgränsning |
| --- | --- | --- | --- |
| D1 Kropp och känslor | Närhet, spädbarn, omsorg | Rädsla för graviditet, förlossning eller förlust | [Svenska erfarenheter](https://pubmed.ncbi.nlm.nih.gov/11950179/) ger blandade resultat för senare födslar. [Experiment med positiva familjebilder](https://pubmed.ncbi.nlm.nih.gov/34197166/) påverkade rapporterad längtan kortvarigt. Negativa bilder gav ingen symmetrisk minskning. Separera önskan om barn från önskan att vara gravid. |
| D2 Mening | Kontinuitet, tillhörighet över generationer | Andra meningsfulla livsprojekt | [Svenska intervjuer med 124 unga vuxna](https://journals.sagepub.com/doi/10.1177/0743558413502537) visar utrymme för egna projekt före barn. [Studien av ambivalens](https://www.tandfonline.com/doi/abs/10.1080/02646830903295034) mäter föräldraskapets vikt. Eftermäle som separat svensk drivkraft är en lucka. |
| D3 Identitet | Föreställningen om sig själv som förälder | Förlust av självständighet, yrkesroll eller fritid | [Svenska intervjuer med högutbildade barnlösa](https://pmc.ncbi.nlm.nih.gov/articles/PMC3633327/) belyser ansvar och livsordning. [Polsk prövning av motivationsfrågor](https://link.springer.com/article/10.1007/s10826-022-02497-6) ger mätförslag. Testa om identitet tillför något utöver D2. |
| D4 Relation | Ett gemensamt projekt med just denna partner | Osäkerhet om relation, ansvarsfördelning eller separation | [Svenska pars svar 2009 och fem års uppföljning](https://pubmed.ncbi.nlm.nih.gov/36726251/) visar betydelsen av bådas avsikt, med variation efter barnantal. En födsel avslöjar inte hur en oenighet löstes. |
| D5 Social tillhörighet | Familjetradition, vänner med barn | Andra gemenskaper, acceptans för barnfrihet | [Svenska arbetsplatser](https://www.ifau.se/Forskning/Publikationer/Working-papers/2010/Businesses-buddies-and-babies-social-ties-and-fertility-at-work/) visar samband mellan kollegors födslar och egna. [Tre europeiska länder](https://pubmed.ncbi.nlm.nih.gov/21660861/) visar att stöd och socialt tryck varierar med sammanhanget. Mät också frivillig barnfrihet direkt. |
| D6 Ekonomi | Förväntad hjälp, arbete, trygghet senare | Försörjningstid, utebliven inkomst, mindre sparande | [Sandin om skolans förändrade roll](https://liu.diva-portal.org/smash/get/diva2%3A511393/FULLTEXT01.pdf#page=20) och [svenska län 1880–1930](https://www.cambridge.org/core/journals/european-review-of-economic-history/article/abs/demand-and-supply-factors-in-the-fertility-transition-a-countylevel-analysis-of-agespecific-marital-fertility-in-sweden-18801930/BF0379663AB45994DEF13E4935420753) ger historisk kontext. [IFAU](https://www.ifau.se/Press/Meddelanden/Familjeansvar-forklaring-till-inkomstskillnader-mellan-kvinnor-och-man/) mäter inkomstskillnader inom par. Inget av dessa mått skattar vad föräldrar i förväg trodde att barn skulle bidra med. |
| D7 Moraliskt ansvar | Plikt mot familj, tro eller samhälle | Barnets framtid, klimat, ansvar för andra | [Två svenska enkätmaterial](https://link.springer.com/article/10.1007/s11111-025-00503-9) dokumenterar miljöhänsyn. [Normer i svenska intervjuer](https://journals.sagepub.com/doi/10.1177/0743558413502537) kan avse social förväntan. Separat religiös plikt, egen övertygelse och faktisk handling behöver särskiljas. |
| D8 Förmåga | Tilltro, hjälp, erfarenhet | Rädsla att brista, orimliga krav | [Svensk föräldrastress efter 25 månader](https://journals.sagepub.com/doi/10.1177/1367493516679015) och [nederländsk uppföljning](https://journals.sagepub.com/doi/10.1177/0192513X16662100) motiverar mätning. Den senare fann inget stöd för flera föreslagna indirekta effekter via tilltron till förmågan. |
| D9 Lärande | Glädje och ny kunskap efter ett barn | Belastning, sömnbrist, svåra upplevelser | [Tysk panel](https://pubmed.ncbi.nlm.nih.gov/26238935/) och de två svenska kohorterna ovan. Mät förväntan före samt utfall efter. Isolera sömn från hälsa, stöd och barnets behov. |
| D10 Befintlig familj | Syskon till det första barnet, större familj | Skydda tid och resurser för befintliga barn | [Intervjuanalys om andra barnet](https://ubp.uni-bamberg.de/jfr/index.php/jfr/article/view/81) finner flera motiv, bland annat syskon. [Svensk förskolereform](https://www.ifau.se/en/Press/Abstracts/human-capital-effects-of-one-on-one-time-with-parents/) belyser konkurrens om tid. Den visar inte att föräldrar avstår av just det skälet. |

Historiskt kan skolan både skjuta upp förvärvsarbete och avlasta familjen. Håll isär rättslig ställning, faktisk skolnärvaro, arbete hemma, egen lön som tillföll hushållet och föräldrars känslomässiga anknytning. En nedgång i barnarbete visar inte att tidigare föräldrar värderade sina barn mindre känslomässigt. [Historiska mätluckor och källor](forskningssparbarhet.md#barnets-bidrag-och-föräldrarnas-åtaganden).

## Kartan över föräldraideal

Bokstäverna är lokala för detta diagram. Pilar visar föreslagna riktningar, även där det finns motbevis. De två pilarna in i H anger tillsammans en definition. Återkopplingar via andra hushåll tar tid.

```mermaid
flowchart TD
    A["A · Större vikt vid barns välbefinnande"] --> B["B · Högre föräldraideal"]
    B --> C["C · Större emotionell investering"]
    B --> D["D · Högre krav på tid och pengar"]
    B --> E["E · Större rädsla att misslyckas"]
    C --> F["F · Starkare barnlängtan"]
    D --> G["G · Starkare vilja att avstå"]
    E --> G
    F --> H["H · Ambivalens när båda är starka"]
    G --> H
    H --> I["I · Uppskjutande"]
    I --> J["J · Färre barn"]
    J --> K["K · Mer resurser per barn"]
    K --> L["L · Högre upplevd normalstandard"]
    L --> B
    J --> M["M · Mindre erfarenhet av stora familjer"]
    M --> N["N · Lägre upplevd föräldraförmåga"]
    N --> E
```

## De 14 rutorna

| Ruta | Vad vi vill mäta | Vad litteraturen faktiskt ger oss |
| --- | --- | --- |
| A | Vikt vid barnets egna intressen i jämförbara situationer, per födelsekohort | [Svensk historik](https://liu.diva-portal.org/smash/get/diva2%3A511393/FULLTEXT01.pdf#page=20) och [KI:s forskningsöversikt för allmänheten](https://ki.se/forskning/popularvetenskap-och-dialog/popularvetenskapliga-teman/tema-foraldraskap/kramar-och-ramar-foraldraskap-med-forskningsstod) beskriver skiftande institutioner och föräldrastilar. Ingen jämförbar lång serie över känslor. |
| B | Eget ideal, uppfattat krav från andra och vad man tror andra gör, var för sig | [Svenska GGS](https://onlinelibrary.wiley.com/doi/10.1111/jomf.70118) mäter attityder. [Forskning om perfektionstryck](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.02113/full) behandlar upplevd press. |
| C | Förväntad känslomässig närvaro före barn och upplevt engagemang efteråt | [Svenska tidsdagböcker 1990–2010](https://onlinelibrary.wiley.com/doi/abs/10.1111/jomf.12414) visar mer familjetid bland föräldrar i tvåförsörjarpar. Tid tillsammans kan ha olika känslomässigt innehåll. |
| D | Förväntade extra timmar och kr per år för nästa barn, inklusive inkomstbortfall | [Svenska föräldrar om aktiviteter](https://www.tandfonline.com/doi/full/10.1080/14616696.2018.1473622) beskriver både tid och ekonomi. [Referensbudgetar](konsumentverkets-referensbudget.md) kan jämföras med upplevd miniminivå och faktiska inköp. |
| E | Oro för att inte räcka till trots att man vet hur uppgiften utförs | [Svensk kohort](https://journals.sagepub.com/doi/10.1177/1367493516679015) mäter otillräcklighet hos föräldrar 25 månader efter födseln. Förväntad oro före första barnet saknas där. |
| F | Hur starkt vill du få ett barn till inom en viss tid? | [Miller med flera](https://pmc.ncbi.nlm.nih.gov/articles/PMC3570750/) mäter positiv graviditetsönskan. [Experiment](https://pubmed.ncbi.nlm.nih.gov/34197166/) gäller önskan om barn. Skilj horisonterna. |
| G | Hur starkt vill du undvika att få ett barn till inom samma tid? | [Två separata skalor](https://pmc.ncbi.nlm.nih.gov/articles/PMC3570750/) och [motivfrågor](https://link.springer.com/article/10.1007/s10826-022-02497-6). Vilja att vänta nu kan förenas med önskan senare. |
| H | Hög F och hög G. Registrera dessutom upplevd konflikt och osäkerhet | [Michiganstudien](https://pmc.ncbi.nlm.nih.gov/articles/PMC3570750/) skiljer ambivalens från två låga värden. [Beslutsstudien](https://www.tandfonline.com/doi/abs/10.1080/02646830903295034) använder ett eget ambivalensmått. |
| I | Flyttat önskat datum, senare beslut och månader utan försök var för sig | [SCB](https://www.scb.se/hitta-statistik/artiklar/2017/Livspusslet-hinder-for-att-skaffa-barn/) har uppgivna skäl och registeruppföljning. Ett sent första barn avslöjar inte försöksstart. |
| J | Övergång till nästa barn och slutligt barnantal i en definierad kohort | [SCB:s uppföljning](https://www.scb.se/contentassets/4b33880888364c56b258211e8b27f64b/be0701_2017a01_br_be51br1701.pdf#page=29) visar avvikelser mellan svar och födslar. [Simulerad återhämtning](https://pubmed.ncbi.nlm.nih.gov/38785350/) belyser skillnaden mellan tempo och slutantal. |
| K | Betald konsumtion, egen tid och delade resurser per barn, åldersjusterat | [Internationell genomgång](https://link.springer.com/article/10.1007/s12110-010-9080-6) beskriver utspädning av vissa resurser. [Svensk reform](https://www.ifau.se/en/Press/Abstracts/human-capital-effects-of-one-on-one-time-with-parents/) belyser delad tid. |
| L | Vad tror man att jämnåriga minst erbjuder i fråga om t.ex. resor, gåvor och aktiviteter? | [Svenska aktivitetsintervjuer](https://www.tandfonline.com/doi/full/10.1080/14616696.2018.1473622) visar olika ideal. [Sydkoreansk studie](https://pubs.aeaweb.org/doi/10.1257/aer.20220583) rör privat utbildning. Svenska jämförbara normserier saknas här. |
| M | Antal nära familjer efter barnantal, kontaktfrekvens och praktiskt deltagande | [Svenska släktregister](https://www.niussp.org/family-and-households/how-many-relatives-do-the-swedish-have/) kan räkna släkt. Vänner, kontakt och vad man ser behöver enkäter. |
| N | Tilltro till specifika uppgifter vid ett, två respektive flera barn | [Nederländsk studie](https://journals.sagepub.com/doi/10.1177/0192513X16662100) följde 795 kvinnor. Separera förmåga från E och från tillgång till hjälp. |

## De 17 pilarna

**Samband** betyder att närliggande variabler faktiskt jämförts. **Indirekt** betyder att minst ett led, urval eller utfall skiljer sig. **Lucka** betyder att jag inte hittade ett direkt test av den angivna länken. **Definition** kräver kontroll av mätningen. Ingen av beteckningarna godkänner ett orsakssamband eller en modellvikt.

| Pil | Bedömning och forskning | Vad skulle skilja förklaringar åt? |
| --- | --- | --- |
| A → B | Indirekt. [Svensk barndomshistoria](https://liu.diva-portal.org/smash/get/diva2%3A511393/FULLTEXT01.pdf#page=20) beskriver förändrat ansvar. [GGS](https://onlinelibrary.wiley.com/doi/10.1111/jomf.70118) mäter ideal i en tidpunkt. | Jämför samma omsorgssituation i olika kohorter. Offentlig omsorg kan växa när barns välfärd värderas högre och sänka kraven på föräldrar. |
| B → C | Indirekt. [Familjetid](https://onlinelibrary.wiley.com/doi/abs/10.1111/jomf.12414) och [föräldraattityder](https://onlinelibrary.wiley.com/doi/10.1111/jomf.70118) observeras i olika material. | Följ ideal före födseln och samspel efter. Mer närvaro utan mer känslomässigt engagemang räcker inte. |
| B → D | Indirekt. [Svenska aktivitetsval](https://www.tandfonline.com/doi/full/10.1080/14616696.2018.1473622) varierar i hur föräldrar värderar fri lek, pengar och tid. | Ge samma priser och arbetstider. Stiger den uppgivna miniminivån bara för tid eller även för pengar? |
| B → E | Indirekt. [Perfektionstryck](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.02113/full) samvarierar med utmattning. Det gäller upplevda krav, främst hos mödrar. | Skilj egen övertygelse från yttre tryck före första barnet. Högre ideal kan även följa större trygghet. |
| C → F | Lucka. [Experiment med familjebilder](https://pubmed.ncbi.nlm.nih.gov/34197166/) visar en kortvarig effekt via empati. [Svenskt motperspektiv](https://onlinelibrary.wiley.com/doi/10.1111/jomf.70118) är att redan stark längtan kan prägla idealen. | Följ samma person före och efter ökad omsorgserfarenhet. Pröva även F före C. |
| D → G | Indirekt. [Upplevd kostnad](https://www.tandfonline.com/doi/abs/10.1080/02646830903295034) hör ihop med ambivalens. [Svenska avgiftssänkningar](https://www.ifau.se/Forskning/Publikationer/Working-papers/2008/Cheaper-childcare-more-children/) påverkade födslar. | Om bara försöksstart ändras vid lägre kostnad går effekten via möjligheten. Mät G före och efter. |
| E → G | Lucka. [Svenska intervjuer](https://pmc.ncbi.nlm.nih.gov/articles/PMC3633327/) beskriver stort ansvar. [Nederländsk uppföljning](https://journals.sagepub.com/doi/10.1177/0192513X16662100) ger begränsat stöd för förmåga som mellanled. | Samma oro kan leda till förberedelser. Kontrollera om G faktiskt stiger vid given F. |
| F → H | Definition. [Tvåskalemetoden](https://pmc.ncbi.nlm.nih.gov/articles/PMC3570750/) kräver samtidigt stark G för ambivalens. | Vid låg G väntas entusiasm. Validera mot självrapporterad konflikt och behåll råskalorna. |
| G → H | Definition. [Tvåskalemetoden](https://pmc.ncbi.nlm.nih.gov/articles/PMC3570750/) kräver samtidigt stark F. | Vid låg F väntas tydligt avståndstagande. Två låga värden och obesvarade frågor är egna fall. |
| H → I | Samband. [Beslutsstudien](https://www.tandfonline.com/doi/abs/10.1080/02646830903295034) finner oftare uppskjutna beslut vid hög ambivalens. [Michiganstudien](https://pmc.ncbi.nlm.nih.gov/articles/PMC3570750/) studerar graviditetsrisk. | Följ beslut, skydd och faktisk försöksstart separat. En graviditet kan inträffa under tvekan. |
| I → J | Villkorat. [Mikrosimulering för bl.a. Sverige](https://pubmed.ncbi.nlm.nih.gov/38785350/) visar att senare återhämtning kan kompensera ett tidigt fall. | Följ till avslutade reproduktiva åldrar. Full återhämtning motsäger en bestående minskning. |
| J → K | Indirekt. [Resursstudier](https://link.springer.com/article/10.1007/s12110-010-9080-6) och [svensk förskolereform](https://www.ifau.se/en/Press/Abstracts/human-capital-effects-of-one-on-one-time-with-parents/) talar för konkurrens om vissa resurser. | Följ familjebudget före och efter syskon. Lägre totala utgifter, delade saker och ändrad arbetstid kan neutralisera skillnaden. |
| K → L | Indirekt. [Sydkorea](https://pubs.aeaweb.org/doi/10.1257/aer.20220583) ger belägg för att familjers utbildningsutgifter påverkar varandra. Fertilitetseffekten där är modellberäknad. | Mät synliga utgifter i det egna nätverket före den egna normen. Dolda utgifter och nationell prisökning är kontroller. |
| L → B | Lucka. [Sociala jämförelser](https://www.sciencedirect.com/science/article/pii/S0747563216309104) samvarierar med överbelastning och lägre tilltro. [Svenska familjer](https://www.tandfonline.com/doi/full/10.1080/14616696.2018.1473622) kan välja fri lek. | Ändra informationen om faktisk standard. Egna ideal kan stå kvar när uppfattningen om andra ändras. |
| J → M | Indirekt. [Svenska släktnät](https://www.niussp.org/family-and-households/how-many-relatives-do-the-swedish-have/) kan belysa den demografiska delen. | Räkna personers kontakter med stora familjer, inte bara andelen stora hushåll. Stora familjer kan ha fler kontakter. |
| M → N | Lucka. [Svensk syskonstudie med tvillingar](https://www.demographic-research.org/articles/volume/32/51/) finner inget enkelt positivt genomslag av ett extra syskon på eget barnantal. Den mäter inte N. | Jämför faktiskt omsorgsansvar med enbart exponering. Övning och insyn i svårigheter kan ha motsatta effekter. |
| N → E | Indirekt. [Svensk studie](https://journals.sagepub.com/doi/10.1177/1367493516679015) kopplar otillräcklighet till andra belastningar. [Nederländsk studie](https://journals.sagepub.com/doi/10.1177/0192513X16662100) begränsar en enkel förmedlingskedja. | Använd olika frågor för förmåga och rädsla. Mät N före E och pröva om tidigare oro i stället förutsäger lägre N. |

## Hur skiljer vi modellerna åt?

| Hypotes | Vad hålls fast? | Vad skulle tala emot? |
| --- | --- | --- |
| H1 Genomförandehinder | Samma önskan i jämförbara livslägen. Ändra möjligheter, partnerläge och tidpunkt. | En förändring av F eller G inom person före ändrad avsikt, med jämförbara mätningar. |
| H2 Ändrade erfarenheter | Samma sätt att reagera på erfarenheter. Både F och G kan ändras. Kör med och utan bestående individuell motivation. | Samma förändring i villkor förutsäger systematiskt fel reaktion i andra kohorter trots jämförbara frågor och exponeringar. |
| H3 Ändrade värderingar | Tillåt även förändrade vikter för vissa komponenter. Specificera vilka före prövning. | Mer komplexitet förbättrar bara anpassningsperioden eller döljer ändrad frågeformulering. |

**Första särskiljande provet.** Följ en startgrupp före första försök och en före eventuellt syskon. Fråga separat om styrkan i längtan och viljan att undvika nästa barn inom samma horisont, sedan om möjlighet, konflikt, egen avsikt, den andras avsikt och försök. Upprepa före och efter exempelvis en schemaändring eller en första födsel. Behåll även singlar, separerade och dem som avstår. Tillåt osäkerhet och att någon ändrar sig. Saknas en mätning före händelsen är förändringen inom person okänd.

Jämför hög–hög och låg–låg vid liknande nettovärde. Testa om praktisk hjälp får olika följder i grupperna. Mät om separata skalor förbättrar förutsägelser av försöksstart utanför anpassningsmaterialet jämfört med en enda skala, exempelvis med medelkvadratfel för sannolikheter (Brierpoäng) och kalibrering per grupp. Kontrollera om skalorna fungerar likvärdigt för olika kön, barnantal och tidpunkter. Sätt inga gränser för hög och låg från födelsetalen.

**Återkoppling.** För kedjan J–K–L–B behöver förändringen i en familjs utgifter bli synlig för andra innan deras norm ändras. För J–M–N–E kan det ta en generation. Kör varje returlänk både aktiv och fryst efter samma tillfälliga störning. Pröva även en positiv föräldrabild som ökar F, och mer hjälp per barn. [Samspel och motprov](aterkopplingar.md#vad-skulle-visa-en-förstärkning).

**Begränsning.** Riktad litteraturkartläggning av svenska och internationella artiklar, forskningssammanfattningar, myndighetsmaterial och tillgängliga abstract. Sökspår var bland annat barnönskan, föräldraskap, fertility desires, childbearing ambivalence, intensive parenting, perceived competence, sibling exposure, resource dilution och education spillovers. Internationella resultat belyser möjliga mekanismer. Studier med samma GGS-urval är delvis beroende. Ingen systematisk metaanalys eller skattning av svenska effekter har gjorts. Luckor gäller denna genomgång.

[Öppna beslut om motivation](../specs/SPEC-009.md) · [Värdering av alternativ](../specs/SPEC-010.md) · [Gemensam prövning](../specs/SPEC-029.md). H1–H3 är forskningsalternativ. Ingen ny mekanism har aktiverats eller godkänts.
