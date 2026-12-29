# Kör den syntetiska individmodellen

[Utforska befolkningen och familjerna lokalt](familjeliv.md) med `--explore outputs/Livslopp.html`. Välj `family` som tomt objekt för att aktivera äktenskap, skilsmässor, boende i två hem och solobehandling. Då ska `planned_born`, `default_born`, `ivf_born` och `iui_born` tillsammans motsvara `born`. `unpartnered_born` kan överlappa alla fyra.

[Översikt](../README.md) · [Försökets omfattning](../specs/038-synthetic-flow/spec.md) · [Arkitekturbeslut](../adrs/ADR-015.md) · [Forskningsplan](forskningsplan.md)

Alla 66 rutor och 91 riktade pilar i de fyra forskningsdiagrammen finns som namngivna signaler och länkar. Deras storlek och i flera fall riktning är antaganden. Detta experiment prövar hur mekanismerna fungerar tillsammans. Det återger ingen svensk startbefolkning. De tidigare körlägena för syntetisk fas 1, registeråterspelning och budgetprov finns kvar.

## Kör från projektroten

Python 3.12 och standardbiblioteket räcker. I PowerShell kan du börja med ett litet reproducerbart fall och sedan skapa en redigerbar scenariomall.

```powershell
python -m nativity.flow --population 1000 --start 2024 --cohorts 1992:1,1996:2,2000:1 --years 10 --ticks 12 --seed 71 --output outputs/bas.json
python -m nativity.flow --template | Set-Content -Encoding utf8 outputs/scenario.json
python -m nativity.flow --describe
python -m nativity.flow --config outputs/scenario.json --population 24 --years 2 --ticks 4 --history outputs/personer.jsonl --output outputs/prov.json
```

Ändra ett värde i mallen eller skapa en kort JSON-fil med enbart avvikelser. Kommandoradens värden har företräde. För att prova vad som händer om andra hushålls budutrymme slutar påverka priset, behåll samma startgrupp och sätt bara den aktuella pilen till noll.

```powershell
'{"weights":{"place.K>L":0}}' | Set-Content -Encoding utf8 outputs/utan-bud.json
python -m nativity.flow --config outputs/utan-bud.json --population 1000 --years 10 --ticks 12 --seed 71 --output outputs/utan-bud-resultat.json
```

| Inställning | Betydelse |
| --- | --- |
| population, cohorts | Exakt antal personer och relativa vikter för födelseår. 1, 2, 1 ger 250, 500 och 250 av 1 000 personer. Största decimalrest fördelar återstoden. Alla är initialt ensamstående utan registrerade barn. Ange även kohorter om du flyttar startåret långt bakåt. |
| start, years, ticks | Första kalenderår, antal år och heltal steg per år. Exempelvis 1, 4, 12 eller 52. 52 ger lika långa delar av året. Händelser hamnar på ett numeriskt tidsnät utan kalenderdagar. |
| seed | Slumptalsfrö. Separata sekvenser per steg och fas. Samma inställningar kan spelas om. Om urval eller tidsnät ändras kan även efterföljande slumpdrag skilja sig. |
| norm_first, norm_next | 0–1 per person före och efter första barnet. Båda är 0 som standard. Se [körda motprov](normforsok.md). |
| weights | Exempelvis place.K>L för budutrymme till pris. Styrka −5 till 5. Noll bryter en pil. Alla andra pilar finns kvar. |
| fixed | Exempelvis {"wish.G":0.8} håller motviljan konstant. En låst ruta påverkar fortfarande efterföljande rutor. Noll är ett lågt värde, 0,5 neutralt. |
| motives | D1–D10 väger in var sitt par av stärkande och försvagande bidrag. 1 är grundvikten. 0 tar bort just det bidraget i sammanvägningen. Övriga direkta vägar kan finnas kvar. |
| digital, digital_end | Upplevd räckvidd från 0 till 1, konstant eller linjärt ändrad från första till sista steget. Vid ett enda steg används startvärdet. Det är ett scenario för alternativ till föräldraskap. [Internetstatistiken](stad-land-digitalisering.md) är separat. |
| rates | Årliga basrisker och sannolikheter per enskild händelse. Se ANNUAL och EVENT i [flow_people.py](../nativity/flow_people.py). Vissa basrisker påverkas sedan av ålder, partnermatchning eller upplevelser. |
| split_first, agreement | Separation före matchning eller efter beslut om försök. Båda alternativen bevarar redan påbörjade graviditeter. Välj both för den lägre beredskapen av två eller mean för deras medelvärde. |

## Var ändrar man modellen?

```mermaid
flowchart LR
    A["Scenario och startkohorter"] --> B["Personer och hushåll"]
    B --> C["Död och flytt"]
    C --> D["Lokala villkor"]
    D --> E["Partner och ekonomi"]
    E --> F["Önskan och oro"]
    F --> G["Försök och graviditet"]
    G --> H["Utfall och nya personer"]
    H --> I["Rapport"]
    H --> B
```

- [flow_graph.py](../nativity/flow_graph.py) innehåller ordboken NAMES, de fyra tabellerna LINKS och uppdateringsregeln Network.step. [norm](normer.md) har 16 rutor och 22 pilar per ortstyp. [place](aterkopplingar-evidens.md) har 26 rutor och 38 pilar per ortstyp. [wish](barnonskan.md) har 14 och 17 per vuxen i beslutsålder. [birth](forlossning.md) har 10 och 14 per potentiell föderska.
- [flow_people.py](../nativity/flow_people.py) definierar inställningar, tillstånd, lokal återkoppling, försörjning och budget. Ändra hur omvärlden mäts i local_feedback och hur pengar bokförs i economy.
- [flow_events.py](../nativity/flow_events.py) har huvudflödet World.tick överst. Ändra en fas i taget. motivation ger tio par av bedömningar. preferences matar signalerna. readiness och decide omsätter dem i beslut. conceive och resolve sköter graviditeten.
- [flow.py](../nativity/flow.py) läser scenariot och skriver resultat. Anropa run(Config(...)) i Python för upprepade prov. En valfri skrivfunktion tar emot händelser och tillstånd utan att allt måste hållas i minnet.

Varje diagram läser föregående signalvärden i en gemensam ögonblicksbild. Målet är grundvärdet plus varje ingående vikt gånger källans avvikelse från 0,5. Värdet begränsas till intervallet 0–1 och närmar sig målet gradvis med andelen 1−exp(−k × årssteg). k är 1 för normer, vardag och önskan, 4 för förlossning och 1/25 för vuxna syskon. Ambivalens har en separat produkt av längtan och motvilja. En återkoppling kan alltså ta flera steg. Kopplingarna mellan diagrammen och de faktiska händelserna ligger i fasernas kod. De 91 vikterna avser bara diagrammens interna pilar.

## Hur resultaten ska läsas

- JSON innehåller scenario, lösta vikter, namn, totalsummor, tidsserie och slutbefolkning per födelseår. I ticks avser end stegets slut. Antal händelser avser intervallet. eligible och joint_intentions är antal observationer av par per steg. Jämför dem per exponerad tid när steglängden ändras.
- norm visar normkartan per ort och steg. first_attempts och later_attempts delar upp försöksstarter efter kvinnans tidigare barnantal.
- regions visar bland annat födda, försök och genomsnittlig längtan och motvilja bland kvinnor 18–49 på orten. En födsel räknas vid moderns aktuella ort. place är lokala signaler. Ett saknat medelvärde för en tom grupp rapporteras som null.
- cohorts visar kvarvarande invånare och kvinnors fördelning på 0–6+ barn. barnantalet gäller observerad tid. Det är inte fullbordad kohortfruktsamhet. first räknar första barnet, siblings alla ytterligare barn inklusive en eventuell medtvilling. deliveries räknar förlossningar.
- Historiken innehåller händelser med person-id, tid, ort och kohort samt en tillståndsrad per kvarvarande person efter varje steg. En graviditets sluttyp dras i förväg. Använd aldrig den uppgiften som en förklarande variabel före utfallet. Hushållets gemensamma belopp upprepas hos båda vuxna och ska räknas en gång. Sparkapitalet är individuellt. Historik kan bli mycket stor.

## Genomförda försök

1 000 personer, kohorter enligt kommandot ovan, tio år och frö 71. Försök avser starter. Sista tre raderna har månadssteg med endast angiven ändring.

| Körning | Försök | Första barn | Syskon | Födda | Slutbefolkning |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 steg per år | 1 149 | 427 | 249 | 676 | 1 698 |
| 4 steg | 1 210 | 447 | 277 | 724 | 1 740 |
| 12 steg | 1 205 | 425 | 257 | 682 | 1 688 |
| 52 steg | 1 180 | 436 | 260 | 696 | 1 686 |
| Alla 69 ursprungliga vikter noll | 1 043 | 406 | 181 | 587 | 1 592 |
| place.K>L noll | 1 201 | 419 | 279 | 698 | 1 704 |
| digital 0 till 1 | 1 186 | 439 | 261 | 700 | 1 708 |

I månadsfallet kom 678 barn efter försök och 4 via den andra vägen. 12 tvillingförlossningar ingick. 138 graviditeter slutade med modellerat missfall, 58 avbröts. Befolkningsbalansen blev 1 000 + 682 + 78 − 12 − 60 = 1 688. För alla sju körningar stämdes även befruktningar av mot förlossningar, förluster, avbrytanden, graviditeter vid utträde och kvarvarande graviditeter. Skillnaden mellan två enskilda körningar kan innehålla mycket slumpvariation.

**Känslighet för tidssteg.** En tidig variant gav 940 födda med årssteg. Flera händelser fick var sin hel årsperiod i samma steg. Efter rättning har varje ny relation, försöksstart och befruktning en väntetid som tar i anspråk återstående tid. Årsrisk p ger stegvis sannolikhet 1−(1−p)^(1/ticks) vid konstant risk. Levande födsel sker vid första stegslut minst nio månader efter befruktning, övriga utfall efter tre månader i exemplet. Alla med slutpunkt exakt vid årsskiftet bokförs på det gångna året.

Med 250 startpersoner, sex år och frön 71–75 blev genomsnittet 89,0, 94,6, 93,2 och 91,4 födda för 1, 4, 12 och 52 steg. Provet räcker inte för statistisk likvärdighet. Budget, scheman, åldersgränser, ledighet och separationsordning beror fortfarande på upplösningen. Börja med månadssteg och gör om känsliga prov med kortare intervall.

## Gränser och öppna val

Den här modellen använder två ortstyper och lokala genomsnitt för bland annat nätverk, normer, budkonkurrens och släktstöd. Faktiska vänskapsband, kommunala bostadsbud och detaljerade restider återstår. Matchningen avser kvinna och man i samma ortstyp. Båda har egna tillstånd. Vägen utan föregående försök är begränsad till par. Barn följer i första hand modern. Startpersoner under 18 saknar rekonstruerad familj. Modellen saknar ingående graviditeter och tidigare födslar. Äldre startkohorter behöver därför egna startdata.

Kostnader, flerbarnstillägg och ersättningsnivåer använder delar av [2024 års referenser](../nativity/household_policy.py). Lönebanor, schablonskatt, behörighet, ledighet, försörjning efter pension och boende är förenklade. Mat utan referenspris före sex månader bidrar med noll i försöket. Detaljerad SGI-prövning, bostadslån, instrumentell födsel, oplanerad födsel utanför sjukhus och andra bedövningsmetoder än EDA ingår inte. Frekvenser och diagramvikter är experimentvärden. Varken den svenska nationella skalan, orsakseffekter eller överensstämmelse med svenska utfall är verifierade här.

[Tester av mekanismer](../tests/test_flow.py) · [Kontroll mot de fyra diagrammen](../tests/integration/test_flow_maps.py) · [Öppet beslut om reproduktiva händelser](../specs/SPEC-008.md) · [Öppna val för individuell modell](../specs/SPEC-032.md)
