# Tid inom ett beräkningssteg

[Första jämförelsen](tillvaxt-tidssteg.md) · [48 nya körningar](klocka-45.csv) · [Klockan](../nativity/flow_events.py) · [Motproven](../nativity/diagnostics.py)

Välj `--clock continuous` eller sätt clock till continuous i scenariot. Tidigare körningar använder fortfarande step. I båda fallen styr ticks hur ofta befolkningen och hushållen uppdateras och stride hur ofta Livslopp sparar en bild. Test med samma månadsmodell och stride 1 respektive 12 gav identiska sammanställningar. För exakta tidpunkter, läs at i händelserna från `--history`. Livslopp visar fortfarande lägen vid steggränserna.

Modellen lagrar exakt befruktning och schemalägger utfallet 0,25 eller 0,75 modellår senare enligt befintliga antaganden. En kö hanterar avsluten i tidsordning. Vid födsel används den faktiska tidpunkten för barnets ålder, föräldrarnas historik och den sex månader långa pausen. Ett nytt försök kan börja under resten av steget. Efter missfall eller avbrytande finns ingen ytterligare påtvingad paus. Detta är ett modellval. Vid utträde tas den pågående graviditeten ur populationen.

## Samma scenarier med den nya klockan

```powershell
python -m nativity.diagnostics outputs/clock45.csv --workers 7 --clock continuous
```

Varje rad är medelvärdet för 160 startpersoner under 90 år, frö 71–76. Det tidigare utfallet är hämtat från [ursprungsfilen](tidssteg-44.csv). Antagandena om startgrupp och familjebildning är oförändrade.

| Uppdatering och scenario | Slut tidigare | Slut nu | Födda nu | Därav tredje eller senare |
|---|---:|---:|---:|---:|
| År | 940,5 | 1 081,5 | 1 056,3 | 357,2 |
| Kvartal | 1 143,2 | 1 190,3 | 1 163,7 | 402,2 |
| Månad | 1 205,2 | 1 220,3 | 1 187,7 | 415,2 |
| Kvartal, avsiktlig årsavrundning | 930,0 | 930,0 | 904,7 | 277,3 |
| Månad, avsiktlig årsavrundning | 943,3 | 955,2 | 933,0 | 287,2 |
| Kvartal, sluten | 990,3 | 1 015,8 | 1 088,7 | 429,0 |
| Kvartal, sluten, jämn ålder | 436,0 | 440,8 | 452,5 | 177,3 |
| Kvartal, sluten, spärr efter två | 350,2 | 350,8 | 396,5 | 3,0 |

Avrundningsförseningen är nu noll i huvudfallen. I den negativa kontrollen tvingas utfallen till årsskiftet och förseningen blir åter cirka sex månader. Skillnaden månad minus år minskade från 264,7 till 138,8 personer. Med nya klockan varierade den mellan −115 och +394. Skillnaden månad minus kvartal var i medel +30 och varierade från −177 till +229. Sex frön visar inte att upplösningarna är likvärdiga.

Rörlighet och utträde behandlas vid stegets början. Parbildning, uppbrott, behandlingstillfällen, arbete, ekonomi och förändrade preferenser ligger kvar på modellens uppdateringsintervall. Utfallsordning och slumpföljd påverkas också. Använd därför tätare interna steg för känsliga frågor och välj sparintervall separat. Att minska förseningen ökade antalet födda. Den höga benägenheten att fortsätta efter tidigare barn behöver undersökas separat.
