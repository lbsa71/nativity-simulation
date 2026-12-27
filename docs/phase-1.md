# Fas 1 · Tillståndsmodell för fertilitet och befolkning

Fas 1 kör en deterministisk modell av **förväntade antal**. Varje tillstånd för åldrarna 15–49 innehåller ålder, paritet, en av två nivåer av latent motivation och partnerstatus. Årliga övergångssannolikheter delar upp det förväntade antalet kvinnor mellan tillstånden. En graviditetskedja kan ge högst en levande födsel per kvinna och år. Partnervilja representeras av en villkorad sannolikhet och graviditetsutfallet räknas inom samma år. Alla ingångsvärden, inklusive invandrarnas fördelning av paritet och partnerstatus, är syntetiska.

## Årssteg

1. Dela kvinnorna efter partnerbildning och separation. Beräkna barnönskan givet latent motivation, värdet av föräldraskap, värdet av ett barnfritt liv och paritet.
2. Beräkna gemensam vilja, avsedd tidpunkt, försök, konception och levande födsel. Bland de partnerbundna utan intention finns en separat väg till konception och födsel. Höj pariteten vid födsel.
3. Dra av förväntade dödsfall och därefter utvandring bland överlevande. Åldra återstående befolkning ett år. Lägg till nyfödda och invandrare i årets slutbefolkning. Den högsta åldersgruppen är 100 år och äldre.
4. Summera periodfertilitet, födslar efter ordning, fullbordad kohortfertilitet, barnlöshet, migration och befolkningens ålderssammansättning.

## Scenarier

Samtliga scenarier använder samma tidsbanor för partnerbildning, separation, timing, dödlighet och migration. Tidsbanorna når sina slutvärden 2025. Motivation tilldelas efter det år varje födelsekohort fyller 15 och ligger sedan fast inom kohorten. Syntetiska scenarioantaganden ligger i [`inputs.py`](../nativity/inputs.py).

| Scenario | Antagande |
| --- | --- |
| A | Konstant fördelning av motivation, konstant barnfritt alternativvärde och konstant sannolikhet för konceptionsexponering bland partnerbundna utan intention. |
| B | A med ett ökande värde av ett barnfritt liv. |
| C | A med lägre sannolikhet för konceptionsexponering bland partnerbundna utan intention. |
| D | Förändringarna i B och C samt en högre andel med låg motivation i senare födelsekohorter. |

## Resultatfiler

| CSV-fil | Innehåll |
| --- | --- |
| `annual.csv` | Födslar via båda vägar, dödsfall, in- och utvandring, befolkning vid årets början och slut, TFR, medelålder vid första födsel samt försörjningskvot `(0–14 + 65+) / 15–64`. |
| `fertility_by_age.csv` | Befolkning vid årets början och förväntade antal längs reproduktionskedjan, inklusive första och andra födslar. `conceptions` gäller konception efter försök. ASFR är födslar per kvinna vid årets början för respektive ålder och TFR är summan över åldrarna 15–49. |
| `completed_cohorts.csv` | Förväntad paritet och barnlöshet för kvinnor som når 50 under året och finns kvar efter dödsfall och utvandring. Kohorten redovisas före årets invandring. Initialt tilldelad paritet och invandrarnas tilldelade paritet ingår. |
| `population_by_age.csv` | Förväntad befolkning vid årets slut per scenario, ålder och kön. |

## Datakatalog för kommande kalibrering

Källorna nedan beskriver vilka observationer som kan informera respektive övergång. Fas 1 använder syntetiska indata. För kalibrering behöver modellens åldersdefinitioner och riskpopulationer harmoniseras med varje källa.

Kompletterande nationella källor från HMD, HFD och SCB samt föreslagna roller för indata och oberoende utfall finns i [forskningsinventeringen](forskningssparbarhet.md#källor-för-en-modell-av-hela-sveriges-befolkning).

| Modellkomponent | Observerat mått och avgränsning | Källa |
| --- | --- | --- |
| Latent motivation och barnönskan | Önskat antal barn och långsiktig barnönskan som indirekta mått. Motivationsfördelningen kräver en mätmodell. | [GGS 2012](https://www.ggp-i.org/dataset/ggs1-se-wave1/), [GGS 2021](https://www.ggp-i.org/dataset/ggs2-se-wave1/) |
| Partnerbildning och separation | Partnerskapshistorik för övergångar till och från relationer, uppdelad efter ålder. | [GGS datakatalog](https://www.ggp-i.org/data-catalog/) |
| Gemensam vilja | Respondentens uppgifter om partner och intention. Direkta uppgifter från båda parter behöver identifieras innan en veto- eller förhandlingsmodell kan kalibreras. | [Svenska GGS](https://www.su.se/english/research/research-catalogue/research-projects/2/the-swedish-generations-and-gender-survey-ggs) |
| Intention och timing | Svarsfördelning för treårsintention och senare intention efter ålder, kön, paritet, partnerskap och utbildning. Årsövergången i modellen behöver kopplas till enkätens treårshorisont. | [Lai, Neyer & Andersson](https://comparativepopulationstudies.de/index.php/CPoS/article/view/760) |
| Ekonomisk osäkerhet | Villkorade samband mellan ekonomisk motståndskraft och kortsiktig intention. | [Lindström](https://www.demographic-research.org/articles/volume/53/31) |
| Försök, konception och graviditetsutfall | Harmoniserade uppgifter om tid till graviditet och prospektivt observerade graviditetsutfall behövs för separata övergångar. | Särskilt underlag återstår att välja. |
| Födsel utan stark intention | Retrospektiv graviditetsintention och historiska uppgifter om exempelvis preventivmedel och abort. | Underlag och jämförbarhet över perioder återstår att verifiera. |
| Periodfertilitet och födelseordning | TFR, födslar per moderns ålder och medelålder efter födelseordning. Paritetsspecifika riskpopulationer och tid sedan föregående barn behövs för ordningsspecifika övergångar. | [SCB TFR](https://www.statistikdatabasen.scb.se/pxweb/en/ssd/START__BE__BE0101__BE0101H/FruktsamhetSum/), [SCB födslar efter ålder](https://www.statistikdatabasen.scb.se/pxweb/en/ssd/START__BE__BE0101__BE0101H/FoddaK/), [SCB födelseordning](https://www.statistikdatabasen.scb.se/pxweb/en/ssd/START__BE__BE0101__BE0101H/MedelAlder1/) |
| Kohortfertilitet och barnlöshet | Fullbordad kohortfertilitet och andel utan barn i historiska kohorter. | [Oláh & Bernhardt](https://www.demographic-research.org/volumes/vol19/28/19-28.pdf) |
| Dödlighet | Dödsfall efter ålder och kön, samordnade med motsvarande riskpopulation. | [SCB dödsfall](https://www.statistikdatabasen.scb.se/pxweb/en/ssd/START__BE__BE0101__BE0101I/DodaFodelsearK/) |
| Migration | Bruttoflöden för in- och utvandring efter ålder och kön. | [SCB migration](https://www.statistikdatabasen.scb.se/pxweb/en/ssd/START__BE__BE0101__BE0101J/) |
| Startpopulation och åldersstruktur | Befolkning per ålder och kön samt befolkningsbas för demografisk försörjningskvot. Hantera växlande övre åldersgrupp i historiska tabeller. | [SCB historisk befolkning](https://www.statistikdatabasen.scb.se/pxweb/en/ssd/START__BE__BE0101__BE0101A/BefolkningR1860N/) |
