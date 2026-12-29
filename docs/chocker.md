# Störningar och ålderspyramid i Livslopp

[Scenario](../examples/chocker.json) · [Exponering](../nativity/disturbance.py) · [SCB-tabell](../nativity/pyramid.csv) · [SPEC-049](../specs/SPEC-049.md) · [ADR-023](../adrs/ADR-023.md)

## Se hur åldersstrukturen förändras

Öppna **Ålderspyramid** ovanför personlistan och välj ett sparat läge i menyn eller spela upp hela förloppet. Välj en rad för att se antal och andelar för kvinnor och män. Staplarna visar alla invånare vid tidpunkten. De orange markeringarna visar Sveriges andelar. Urval, sökning och sida i personlistan ändrar inte pyramiden. SQLite läser åldersgrupperna på begäran. Fristående HTML räknar från sparade individer. Öppna gamla SQLite-filer med den nya versionen av Livslopp för att använda vyn.

Andelarna använder hela populationen som nämnare. Sammanfattningen i vyn beräknar halva summan av absolutskillnaderna mellan andelarna i de 42 grupperna. Noll innebär identisk sammansättning. Två populationer av helt olika storlek kan alltså få noll. Granska även antalet invånare. Ingen godkännandegräns har satts för detta mått.

### Källor och tidpunkt

[SCB 1860–2024](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101A/BefolkningR1860N/) och [SCB 2025](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101A/BefolkningR1860NCKM/) ger rikets åldersfördelning vid årets slut. Kör `python -m nativity.pyramid` för att återskapa filen. Varje rad innehåller år, publicerad folkmängd och par av antal män och kvinnor i grupperna 0–4, 5–9 till 95–99 och 100+. För 2025 kommer rikstotalen från [befolkningsutvecklingen](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101G/BefUtvKon1749/).

Vid början av 2024 jämförs simuleringen med 31 december 2023. Under ett år står senaste årsskiftet kvar med datum och särskild upplysning. Om motsvarande årsskifte saknas visas enbart modellen. Serien omfattar 166 årsskiften. De 18 åren 1861–1869, 1871–1875 och 1956–1959 har avvikelser mellan summan av åldersgrupperna och totalen. För 2025 är skillnaden +3. Andelarna normaliseras med summan av publicerade åldersgrupper. Vi gör ingen omfördelning. Historisk jämförelse i vyn innebär inte att vi har realistiska startfamiljer för alla år.

## Externa händelser

Lägg en lista i `shocks` med namn, start, slut och en eller flera multiplikatorer. Start ingår, slut ingår inte. Tiderna måste ligga på stegens gränser. Vid kvartalssteg representerar 2024.25 början av andra kvartalet. Bannern visar vad som gäller från den valda tidpunkten. Redan inträffade händelser och ändrade hushåll finns kvar när störningen tar slut.

| Fält | Vad som ändras |
|---|---|
| immigrate | Invandring per invånare, utan ålders- eller könsfilter |
| emigrate | Utvandringsrisk för personer som bor i Sverige |
| die | Dödsrisk utöver den ordinarie åldersprofilen |
| attempt | Takt för att inleda nya gemensamma försök, filtrerad på den potentiella modern |
| min_age, max_age, sex | Från och med minimiåldern, under maximiåldern, M eller F. Utelämna för alla |

Samtidiga multiplikatorer multipliceras. Sannolikhet p och faktor k ger 1 − (1 − p) upphöjt till k, där exponenten gäller parentesen. Faktor 1 bevarar risken och faktor 0 stänger vägen. Pågående försök och graviditeter avbryts inte automatiskt. Dödsfall och utflyttning kan fortfarande ta bort personen från modellen. Ingående migranter har ännu modellens vanliga åldersprofil 18–45 år. Barnfamiljer på flykt, smittspridning, mobilisering och krigets förlopp modelleras inte direkt. Använd separata scenarier med källbelagda datum och storlekar för historiska frågor. Lägg inte externa effekter ovanpå redan återspelade flöden för samma händelse.

## Ett konstruerat prov

Båda körningarna har samma start med 10 000 personer, frö 71 och [ursprungliga svenska inställningar](sverigestart.md). Exemplet är fristående från [det frysta kalibreringsprovet](kalibrering.md). Alla händelser och storlekar är påhittade för att prova modellen.

| Kalenderår och utfall | Utan störningar | Med störningar |
|---|---:|---:|
| 2024 invandrade | 57 | 189 |
| 2025 döda | 47 | 74 |
| 2026 utvandrade | 37 | 169 |
| 2026 nya försök | 558 | 324 |
| 2027 nya försök | 596 | 712 |
| 2028 födda | 187 | 189 |
| Befolkning vid ingången av 2029 | 10 520 | 10 452 |

Invandringen får faktor 5 under två kvartal. Dödsrisken från 65 år får faktor 2 i ett halvår. Under 2026 kombineras fyrdubblad utvandringsintensitet, faktor 0,55 för försök och femdubblad dödsintensitet för män 18–49 år. Jämförelsen gäller hela förloppet. Tidigare störningar förändrar den fortsatta riskpopulationen och slumptalens ordning. Ett par körningar räcker som funktionsprov. För slutsatser om en enskild mekanism behövs upprepade prov där den ändras separat.

Avståndet till den svenska ålderspyramiden är 0,11 procent vid start, då åldersstrukturen hämtats från SCB. Vid ingången av 2025 är det 0,56 procent utan störningar och 1,12 procent med störningar. Vid ingången av 2026 är det 1,00 respektive 1,49 procent. Detta är skillnader i sammansättning, inte skattningar av historiska kriseffekter.

## Kör lokalt

```powershell
python -m nativity.flow --config examples/chocker.json --stride 1 --sqlite outputs/chocker49.sqlite --output outputs/chocker49.json
python -m nativity.livslopp outputs/chocker49.sqlite --open
```

Den lokala databasen finns redan. Använd bara andra raden för att öppna den på nytt. För att köra om, välj nya sökvägar. Använd `--config examples/sverige.json --years 5` för kontrollen. Med `--stride 1` sparas varje steg. Tidpunkter som inte sparades i ett äldre arkiv kräver en omkörning.
