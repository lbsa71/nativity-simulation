# Livslopp med SQLite

[Följ startpersonerna och filtrera på inträde](uppvarmning.md).

[Individmodellen](flodesmodell.md) · [Familjer och fristående HTML](familjeliv.md) · [Krav](../specs/SPEC-042.md) · [Arkitektur](../adrs/ADR-017.md)

## Kör och öppna

Kör kommandona i projektroten med Python 3.12. Allt ingår i standardbiblioteket.

```powershell
python -m nativity.flow --config examples/familjeliv.json --population 1000 --years 90 --ticks 4 --sqlite outputs/Livslopp-1000-4-90.sqlite
python -m nativity.livslopp outputs/Livslopp-1000-4-90.sqlite --open
```

**Om filen redan finns räcker andra raden.** Välj ett nytt filnamn för en ny simulering. Lägg till `--port 8842` för en fast port. Normalt väljer operativsystemet en ledig port. Adressen skrivs i terminalen och fungerar medan läsaren körs. Avsluta med Ctrl+C. Endast lokala anslutningar till 127.0.0.1 används. Öppna egna genererade arkiv.

[Nya körningar använder svenska namnvikter och ärvda efternamn](namn.md). Namnen i exemplen nedan kommer från det äldre kapacitetsprovet. ID och släktlänkar är oförändrade.

Sök efter **#6710** vid slutläget i kvartalskörningen ovan. Klicka på far, far, mor och mor. Du kan följa fem generationer i samma släktlinje.

| ID | Syntetiskt namn | Årskull |
|---:|---|---:|
| 6710 | Liv Lund | 2092 |
| 4459 | Anton Ek | 2072 |
| 2505 | Max Persson | 2049 |
| 1047 | Moa Rosén | 2025 |
| 822 | Moa Berg | 2000 |

Välj ett årtal i händelselistan för att återvända till det första sparade läget efter händelsen. Tidslinjen börjar vid ingången till 2024 och slutar vid ingången till 2114. Ett namn kan återkomma. I arkivversion 1 valdes illustrationernas namn från korta fasta listor. Släktskap fastställs av föräldra-ID.

## Vad SQLite förändrar

- Simuleringen körs en gång och skriver i turordning till [SQLite](../nativity/storage.py). Världen med nu levande invånare ligger fortfarande i Python. Gamla personlägen ligger på disk. Ingen återstart från mitten stöds.
- `--ticks` styr simuleringens beräkningar. `--stride` anger hur många steg det går mellan sparade lägen. Standard är årsvis med 91 lägen för 90 år, även med månadssteg. För månadsvisa detaljer använd `--ticks 12 --stride 1`. Händelser lagras på varje steg oavsett stride. Ändrad stride påverkar inte modellen.
- Tabellen people innehåller identiteter och familjelänkar. states har primärnyckel på steg och person samt omvänt index för ett liv. events bevarar ordningsföljden inom ett steg. En gemensam händelse kan förekomma hos flera personer. Använd körningens `--output` för antalet faktiska händelser. frames summerar befolkningen och metadata innehåller scenario, fältordning och version. En avbruten körning utan slutmarkering kan inte öppnas som färdig.
- [Den lokala läsaren](../nativity/livslopp.py) öppnar en fil skrivskyddat. Webbläsaren får summeringar, 50 personer per sida, den valda personens historik fram till aktuell tid samt uppgifter för familjelänkar. Tunga urval kan fortfarande kräva en genomgång av många händelser. Den fristående HTML-versionen finns kvar med `--explore` i stället för `--sqlite`.
- Stegens personbelopp avrundas till kronor för visning i båda lägen. De fullständiga råa personraderna finns vid behov via `--history` och kan ta mycket mer plats.

## Kapacitetsprov

Windows, Intel Core i9-14900HX, 24 kärnor, 32 logiska processorer, cirka 32 GB RAM, Python 3.12.10. Familjescenariot ovan med frö 71 och oförändrad kohortfördelning. Varje körning arbetar huvudsakligen på en kärna. Flera prov kördes samtidigt och tiderna varierar med datorns belastning. Toppminne avser Python-processens högsta observerade arbetsmängd i RAM, inte operativsystemets filcache eller webbläsaren.

| Start | Steg per år | Invånare vid slutet | Unika personer | Längsta släktlinje | Tid | Toppminne | SQLite |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 000 | 1 | 6 527 | 9 187 | 5 | 51 s | 40 MiB | 36,4 MiB |
| 1 000 | 4 | 7 555 | 10 460 | 5 | 127 s | 45 MiB | 40,5 MiB |
| 1 000 | 12 | 7 815 | 10 702 | 5 | 242 s | 54 MiB | 40,9 MiB |
| 10 000 | 1 | 67 880 | 94 728 | 6 | 449 s | 206 MiB | 377,2 MiB |

Sista läget var även det största sparade läget i varje prov. Unika personer inkluderar alla som fötts, invandrat eller lämnat under perioden. Längsta släktlinje räknar startperson eller invandrare som generation 1 och väljer sedan den längsta föräldragrenen. En enskild linje omfattar sex generationer även om den yngsta fortfarande är barn.

I det stora provet kan du söka efter **#92428** i slutläget. Följ mor, far, far, far och mor. Kedjan går från Leo Jansson (2112) via Elin Karlsson (2091), Elias Ahl (2067), Sam Persson (2046) och Nils Persson (2026) till Maja Berg (1996). Båda exempelkedjorna har kontrollerats i webbläsaren.

Databasen för det stora provet innehöll 3 189 616 personlägen och 1 018 443 personhändelser. Medianen för att slå upp ett ID och skapa svaret med historik var 3,1 ms. En sida med 50 invånare och ett valt liv tog 5,9 ms. En namnsökning på Ellen tog 14 ms och urvalet av personer som upplevt skilsmässa tog 556 ms. Mätningarna använder read_page inklusive JSON-kodning vid slutläget, 20 anrop för ID respektive sida och 6 för vardera filtret. Webbläsarens rendering och nätverkstid tillkommer. Cache och annan belastning påverkar tiderna.

[Tillväxten och effekten av tidssteg har nu undersökts i 48 motprov](tillvaxt-tidssteg.md).

## Praktiskt val av storlek

För många omkörningar är 1 000 startpersoner en användbar utgångspunkt. För släktstudier har 10 000 startpersoner med årsvisa steg provats. Större körningar är möjliga att pröva. I det stora provet ligger 100 000 startpersoner vid enkel linjär uppräkning runt 75 minuter, 2 GiB processminne och 3,7 GiB på disk om förloppet är likartat. Detta är en planeringsuppskattning. Den är inte uppmätt eller en övre gräns. Fler samtidiga personer, ändrad tillväxt, större index och minnestryck kan ändra den avsevärt. Sveriges skala är inte testad.

De kraftiga ökningarna är syntetiska stresstest av programmet. Starten domineras av unga vuxna utan rekonstruerade tidigare familjer. Att samma frö gav olika utfall med olika steglängder visar att valet påverkar mer än hastigheten. Ålder, graviditeter och matchning hanteras på diskreta steg och slumptalen fördelas olika. Använd flera frön innan skillnader tolkas. Åldersspecifik överlevnad, startfamiljer, pension och inkomster i hög ålder behöver särskild kontroll. Den nuvarande budgeten kan ge långvariga negativa saldon när arbete upphör.

## Upprepa mätningen

Ändra population och ticks i körkommandot och ge varje prov en ny sökväg. Tiden gäller processen från start till avslutad skrivning. Toppminnet lästes av ungefär var 0,15–0,25 sekund under körningen via Windows PeakWorkingSet för den faktiska Python-processen. Den virtuella miljöns startprogram har ett eget, mycket mindre minnesvärde. Första årskörningen med 1 000 startpersoner upprepades direkt med Python 3.12 för minnesmätning, med samma befolkningsutfall och tidsåtgång inom en sekund. Databasstorleken är filstorlek efter stängning.

Följande Python-kod summerar ett eget arkiv. Föräldrar skapas före barn och har lägre ID.

```python
from contextlib import closing
from pathlib import Path
from nativity.livslopp import connect, manifest

path = Path("outputs/Livslopp-1000-4-90.sqlite")
with closing(connect(path)) as db:
    frames = manifest(db)["frames"]
    depth = {0: 0}
    for pid, m, f in db.execute("SELECT id, mother, father FROM people ORDER BY id"):
        depth[pid] = 1 + max(depth[m], depth[f])
    print("Personer", len(depth) - 1, "Generationer", max(depth.values()))
    print("Personlägen", sum(frame["population"] for frame in frames))
    print("Största sparade population", max(frame["population"] for frame in frames))
    print("MiB", path.stat().st_size / 2**20)
```
