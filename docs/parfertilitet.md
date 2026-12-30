# Kan just två personer ha svårt att få barn tillsammans?

**Ja, det finns belägg för att biologiska processer kan bero på kombinationen av två personer.** Forskningen ger däremot ingen tillförlitlig procentsats för hur många svenska par som skulle få barn lättare med andra partner. Det finns heller ingen allmän genetisk regel som gör att vi kan avgöra om två bestämda personer kan få barn tillsammans.

## Tre förklaringar till samma iakttagelse

Anta att A och B under lång tid försöker utan att få barn. Senare får både A och B snabbt barn med varsin ny partner.

1. **Individuella förutsättningar kan samverka.** Två måttliga begränsningar kan tillsammans ge liten chans per cykel. Med andra partner kan båda ha högre chans, även om ingen har en egenskap som är specifik för det ursprungliga paret. [1177 beskriver faktorer hos båda parter och oförklarade fall](https://www.1177.se/barn--gravid/barnloshet/ofrivillig-barnloshet/).
2. **Kombinationen kan spela en egen roll.** Ett exempel är att samma spermieprov beter sig olika i olika personers sekret, och att rangordningen av spermieprov kan bero på vems sekret som används. En del av variationen kan ha genetisk bakgrund. Sådana effekter behöver skiljas från de två individernas genomsnittliga förutsättningar.
3. **Tid, beteende och slump kan ge samma mönster.** Ålder, hälsa, behandling, försökslängd, samlagsfrekvens och tid i cykeln kan förändras. Par som försöker länge utan resultat är också en utvald grupp. Även vid oförändrad sannolikhet behöver en lång väntan inte upprepas. En [europeisk undersökning av 6 630 kvinnor](https://pubmed.ncbi.nlm.nih.gov/9262276/) fann både återkommande lång väntan och korta väntetider efter tidigare svårigheter.

Att båda senare får barn är alltså relevant information. Utan uppgifter om hela försöksperioden, tidiga graviditeter och behandling går det inte att särskilja förklaringarna för ett enskilt par.

## Vad har mätts?

| Studie | Fynd | Vad det kan säga oss |
|---|---|---|
| [Fitzpatrick med flera, Stockholm och Manchester, 2020](https://pubmed.ncbi.nlm.nih.gov/32517615/) | Spermiernas ansamling i vätska från äggblåsor varierade mellan kombinationer av provgivare. | Stöd för en biologisk effekt av kombinationen före befruktning. Försöket identifierar ingen särskild gen och mäter inte naturligt födda barn. |
| [Finsk studie, 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7482290/) | Prover från åtta män och nio kvinnor kombinerades på 72 sätt. Spermiernas överlevnad var kopplad till skillnader i HLA, en grupp gener som påverkar immunförsvaret. Alla mått på rörlighet följde inte samma mönster. | Experimentet jämför samma prov med flera andra. Det lilla antalet deltagare och laboratoriemåtten begränsar överförbarheten. |
| [Prospektiv studie av 104 hutteritpar](https://pubmed.ncbi.nlm.nih.gov/1729895/) | I undergruppen som slutat amma före första menstruationen var mediantiden till positivt graviditetstest 5,1 månader vid delat HLA-DR mot 2,0 månader annars. En annan HLA-markör var kopplad till graviditetsförlust. | Intressant för syskonintervall, men en äldre studie i en avgränsad befolkning och en specifik undergrupp. Ingen svensk parameter. |
| [Studie av 609 par inför IVF eller ICSI, 2025](https://pubmed.ncbi.nlm.nih.gov/40010160/) | Vid flera HLA-regioner var de undersökta paren genetiskt mer lika än vid slumpmässig omparning i materialet. | Jämförelse med simulerade par bland vårdsökande. Den kan inte avgöra vad som hade hänt efter verkliga partnerbyten. |
| [Nederländsk uppföljning av 4 445 par med fertilitetsproblem](https://pubmed.ncbi.nlm.nih.gov/17980877/) | En tidigare levande födsel med nuvarande partner var förknippad med högre chans till spontan fortgående graviditet. En graviditet hos kvinnan med en tidigare partner gav inte samma information. | Gemensam historia kan bidra till prognosen. Orsaken behöver inte vara genetisk. |
| [Svensk klinisk kohort, 2005–08](https://pubmed.ncbi.nlm.nih.gov/24591683/) | 30 % hade redan blivit gravida i den aktuella relationen. I denna grupp var tidigare graviditet eller födsel ingen tydlig prediktor för ny graviditet. | Viktigt motexempel. Patienturval, behandlingar och uppföljning skiljer sig från den nederländska studien. |

En [översikt om partnerspecifik reproduktionsbiologi](https://www.frontiersin.org/journals/cell-and-developmental-biology/articles/10.3389/fcell.2026.1974757/full) skiljer processer före befruktning från samspelet mellan moderns immunförsvar och fostrets genetiska egenskaper under placentabildningen. Exempelvis kan moderns KIR-receptorer samverka med fostrets HLA-C. Det senare beror också på vad just det fostret har ärvt. Forskningsläget ger inget validerat allmänt kompatibilitetstest som förutsäger levande födsel.

## Hur vi kan pröva hypotesen i Nativity

I den [nuvarande modellen](../nativity/age_model.py) påverkar bådas ålder sannolikheten för befruktning. Kvinnans simulerade menopaus begränsar tiden och åldern påverkar förlustrisken. [Beslutsflödet](../nativity/flow_events.py) skiljer på att börja försöka, bli gravid och föda. [Provet om partnerbyte](partnerbyte.md) inför valfri bestående variation mellan individer och unika parkombinationer. Det finns ännu ingen väg från en tidigare infertilitetsutredning till att ett par avstår från nya försök.

Den ursprungliga planen nedan omfattar även fortsatta prov. Separata pareffekter på graviditetsförlust och uppdelning efter donation återstår.

- **Nollmodell.** Behåll ålder och slump. Följ hela gruppen som börjar försöka, inklusive par som slutar försöka, separerar, aldrig hittar nya partner eller aldrig får barn.
- **Individmodell.** Låt en bestående del av sannolikheten att bli gravid följa vardera personen vid partnerbyte. Jämför samma individer med olika partner.
- **Parmodell.** Lägg till en separat effekt för just A och B. Återanvänd samma parvärde vid återförening. Håll den genomsnittliga sannolikheten vid försöksstart lika mellan scenarier inom åldersgrupper. Mät hur de som fortfarande försöker efter 6, 12 och 24 månader skiljer sig. Pröva graviditetsförluster separat.
- **Motprov.** Räkna hur ofta båda i det tidigare paret får barn med andra inom en given tid från nya försök. Jämför också par som fortsätter tillsammans och motsvarande antal som aldrig försöker igen. Behåll försöksbeteendet oförändrat i första jämförelsen. Redovisa behandling, donerade könsceller och ej observerade tidiga förluster separat. Tiden från ny relation till barn innehåller också väntan före försöksstart.
- **Krav på underlag.** HFD:s födelsetal efter moderns ålder och tidigare barn kan inte ensamma identifiera en pareffekt. Vi behöver båda parternas relations- och försökshistorik, även för barnlösa perioder. En [svensk och internationell registerjämförelse](https://pmc.ncbi.nlm.nih.gov/articles/PMC5513161/) belyser födslar med olika partner. Den täcker inte alla misslyckade försök. En [metodstudie om tid till graviditet](https://pubmed.ncbi.nlm.nih.gov/11034969/) visar varför det spelar roll hur länge olika par fortsätter försöka.

I [provet om väntande par](beslutstid.md) är gruppen vald för att den ännu inte börjat försöka och inte heller blivit gravid. Lägre chans till graviditet kan påverka vem som hamnar i gruppen genom graviditeter utan planerade försök. Den förklarar inte direkt varför ett planerat försök uteblir i den nuvarande modellen. För att studera effekten på första barnet måste vi dessutom släppa låsningen av förstfödslarna i ett separat prov.
