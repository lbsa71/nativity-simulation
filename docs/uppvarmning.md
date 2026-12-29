# När är startgenerationen borta?

[Konvergensprovet](konvergens.md) följer vad som händer med födelsetal, åldersstruktur och folkmängd när alla startpersoner har avlidit.

[Provscenario](../examples/uppvarmning.json) · [Åtta körningar](times54.csv) · [Stoppregler](../nativity/warmup.py) · [SPEC-054](../specs/SPEC-054.md) · [ADR-028](../adrs/ADR-028.md)

En uppvärmningsperson är en individ som finns i befolkningen vid steg noll i en körning med uppvärmning. Även spädbarn ingår. Alla dessa personer har en ofullständig simulerad förhistoria. Flaggan `warmup` följer individen, bevaras i arkivet och ärvs aldrig. Barn som föds under uppvärmningen kan följas från födseln. Invandrare får ett eget urval eftersom tiden före inflyttning saknas.

## Välj villkor innan körningen

| warmup | Villkor |
|---|---|
| none | Vanlig körning med mätning från start. Standard för tidigare scenarier. |
| deaths | Alla startpersoner måste ha avlidit i simuleringen. Om någon har utvandrat går det inte att styrka detta. Använd helst en sluten befolkning i detta prov. |
| residents | Ingen startperson får bo kvar. Dödsfall och utvandring räknas var för sig. Använd för en öppen befolkning. |

Alla personer deltar som vanligt under uppvärmningen. Ett dödsfall eller en utvandring tar bort personen ur den aktiva befolkningen men lämnar kvar livshistoria och släktband. Ingen tas bort på grund av ålder eller för att en tidsgräns nås.

Tiden i `years` avser hela mätperioden efter uppvärmningen. Den sista startpersonens utträde tillhör uppvärmningen. Öppningsstocken för mätningen är läget vid slutet av det steget. Första mätflödena gäller nästa steg. Livslopp sparar gränsen oavsett sparintervall. Klockan fortsätter utan att återställa hushåll, graviditeter, ekonomiska värden eller relationer. En digital förändringsbana börjar vid mätningen. Kalenderstyrda händelser följer fortfarande sina datum.

Välj högst antal uppvärmningsår med `warmup_limit` eller `--warmup-limit`. Det förvalda värdet 140 är en beräkningsgräns, ingen livslängdsparameter. Om inga startpersoner finns kvar och villkoret är uppfyllt blir status `ready`. Om befolkningen töms blir status `extinct`. Med kvarvarande startpersoner vid gränsen blir den `limit`. När den sista startpersonen lämnat landet eller avlidit och tidigare utvandrade inte kan följas blir ett strikt dödsprov `unverified`. Vid dessa tre avbrott är mätperioden tom. Läs alltid status innan nollor i summeringen tolkas.

## Resultat

Med 500 svenska startpersoner enligt 2024 års scenario, ingen migration, kvartalssteg, kontinuerlig graviditetstid och frön 71–78 uppfylldes dödsvillkoret i alla åtta körningar. Det tog **105–116 år**, i genomsnitt **109,75 år**. Vid mätstart fanns 562–764 invånare. Varje steg stämdes av mot födslar och dödsfall.

| Förflutna år i provet med frö 71 | Invånare | Startpersoner kvar |
|---|---:|---:|
| 0 | 500 | 500 |
| 40 | 606 | 300 |
| 60 | 649 | 184 |
| 80 | 683 | 67 |
| 100 | 746 | 11 |
| 110 | 760 | 1 |
| 116 | 764 | 0 |

Under uppvärmningen föddes 1 002 och 738 avled, varav 500 var startpersoner. Under de följande tio mätåren föddes 95 och 90 avled. Slutbefolkningen blev 769. Den sista startpersonen var #497, Oscar Lindström. Vid mätstart hade 60 av de 764 invånarna en mor eller far som var startperson.

Med samma frö och modellens vanliga migration i stället avled 411 startpersoner och 89 utvandrade. Efter 116 år bodde 993 personer i modellen. Bosättningsvillkoret tillät tio mätår. Dödsprovet gav ingen mätperiod. Dessa två körningar använder samma parametrar för migration och skiljer sig bara i vad som krävs för att börja mäta.

**Avgränsning.** Årtalen 2140–2150 i exemplet är modellår. Detta är ett tekniskt prov av generationsväxling och säger inget säkert om framtidens Sverige. Vi har ännu inte validerat dödligheten i de högsta åldrarna. Sista utträdet påverkas starkt av befolkningsstorlek och långlivade individer. En befolkning utan startpersoner kan fortfarande bära effekter av startläget genom släkten, förmögenheter och normer. De åtta körningarna bevisar ingen jämvikt.

För en historisk prövning med ett bestämt mätår behöver modellen börja före detta år med dåtida startvärden. Flytta inte 2024 års startfamiljer bakåt i kalendern för att nå 2012. De befintliga givna migrationsserierna täcker inte en sådan uppvärmning. Körprogrammet avvisar därför kombinationen med given eller pooled migration. Nästa prövning är att variera ursprungliga familjer och åldersstrukturer, jämföra samma kalenderperiod och kontrollera kvarstående skillnader efter sista utträdet.

## Prova i Livslopp

```powershell
python -m nativity.flow --config examples/uppvarmning.json --sqlite outputs/uppvarmning54b.sqlite --output outputs/uppvarmning54b.json --stride 4
python -m nativity.livslopp outputs/uppvarmning54b.sqlite --open
```

Det lokala arkivet finns redan. Använd bara andra raden för att öppna det igen. Välj lediga filnamn för nya arkiv. Byt frö med `--seed`. För den öppna jämförelsen utelämnas objektet `rates` i en kopia av scenariot. Välj därefter `--warmup residents` respektive `--warmup deaths`.

Vyn öppnar vid mätstart. Välj **Visa starten** och sedan **Endast uppvärmningspersoner**. Vid år 2134 återstår en. Välj **Till mätstart** och kombinera urvalet med **Avlidna eller utvandrade** för att söka upp de 500 ursprungliga personerna. Använd **Uteslut uppvärmningspersoner** för övriga, eller **Födda i modellen** för liv som följts från början. Urval ändrar personlistan. Pyramiden visar alltid hela den bosatta befolkningen.

I JSON ligger förloppet före mätning under `warmup.ticks`, ackumulerat utfall under `warmup.totals` och antalet kvarvarande startpersoner per steg under `founders.remaining`. Mätningens `opening`, `ticks` och `totals` är separata. `cohorts` beskriver slutbefolkningens livshistorik, även barn som föddes under uppvärmningen. I SQLite version 3 finns bland annat `people.warmup` och `frames.remaining`. Arkivversionerna 1 och 2 kan fortfarande visa ursprunglig befolkning via inträdessteget.
