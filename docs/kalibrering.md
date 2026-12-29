# Hur nära är tillräckligt nära?

[Beslut före körning](../adrs/ADR-022.md) · [Parametrar och prov](../nativity/calibration.py) · [84 kalibreringskörningar](train48.csv) · [48 separata körningar](test48.csv)

**Första prövningen ger stöd för nivån på födda och döda under ett år. Helheten klarar inte kraven.** De två äldre grupperna av mödrar avviker åt motsatta håll. Att totalen stämmer räcker därför inte för en slutsats om mekanismerna. Originalscenariot [Sverige 2024](sverigestart.md) är oförändrat.

## Beslutsregel

Vi sätter först en praktisk felgräns. Fem procent för födda motsvarar nästan 4 900 barn i Sverige 2025. Det är en grov kontroll och alldeles för brett för att fastställa förändringen på 960 barn mellan 2024 och 2025. För dödsfall används 10 procent. För mindre åldersgrupper och rörliga migrationsflöden används 15 procent. Dessa arbetsgränser valdes för den första kontrollen av nivåer. En effekt som är mindre än kvarvarande fel kräver skarpare prov.

Beräkna standardavvikelsen s mellan körningarna och standardfelet SE = s / √n. För varje mått jämförs absolutfelet i medelvärdet med gränsen. Om felet plus 2 SE ryms är måttet godkänt. Om felet minus 2 SE överstiger gränsen är det underkänt. Annars är det osäkert. Hög spridning kan alltså aldrig i sig ge godkänt. Detta är en tumregel per mått, utan gemensam konfidensnivå. Den täcker slumpen i körningarna. Den täcker varken osäkra parametrar, källfel, historiska störningar eller fel i modellens konstruktion.

För helheten krävs sju godkända mått. För en prognosförbättring krävs dessutom mindre absolut fel för födda än att upprepa föregående års observerade nivå. För kausala slutsatser krävs ytterligare prövning med oberoende variation och alternativa mekanismer.

## Begränsad anpassning

I samtliga fall används 10 000 personer, kvartal, kontinuerlig graviditetstid och samma individuella beslutsregler. Urvalet använder bara 2024 och tolv frön 101–112. Jämför originalet med sex kombinationer. I de sex räknas moderns ålder vid födelseårets slut som ett år högre än vid starten för beräkning av pågående försök och graviditeter. Basrisken för död höjs från 0,001 till 0,0016. Dessa två ändringar prövas som ett paket. Tre multiplikatorer för antalet pågående försök kombineras med antingen avrundad migration 2023 (lag) eller anpassning till flödena 2024 (fit). Inget separat reglage införs för en enskild åldersgrupp.

| Modell | 0,8 | 1,0 | 1,2 |
|---|---:|---:|---:|
| Ursprunglig | — | 6,553 | — |
| Migration 0,009 in och 0,007 ut | 1,624 | 0,889 | 0,565 |
| Migration 0,011 in och 0,0082 ut | 1,431 | 0,505 | **0,258** |

Förlusten är medelvärdet av de sju kvadrerade felen efter division med respektive tillåtet fel. Födda väger både som total och som tre åldersgrupper. Måtten är beroende. Vinnaren fit-1.2 låstes före prövningen. Den ligger vid kanten av sökområdet. Att söka vidare efter att ha sett testet skulle kräva ett nytt oberoende prov.

## Fryst prövning för 2025

Frön 201–248, två hela år, endast andra årets händelser per 10 000 invånare vid ingången av 2024. [SCB:s riksserie](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101G/BefUtvKon1749/) ger totalerna. Antalet födda 2025 var känt från föregående arbete. [SCB:s fördelning på moderns ålder](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101H/FoddaKCKM/) hämtades först efter låsning. Använd rikets femårsgrupper, båda könen totalt. Summera till under 30, 30–34 och 35+. Sekretesskyddade deltal och okänd ålder kan ge avvikelse från totalen. Vi justerar inte delarna.

| Utfall | Modell | SCB | s | 2 SE | Absolutfel | Gräns | Bedömning |
|---|---:|---:|---:|---:|---:|---:|---|
| Födda | 93,50 | 92,39 | 8,66 | 2,50 | 1,11 | 4,62 | Godkänt |
| Döda | 84,75 | 87,39 | 8,68 | 2,51 | 2,64 | 8,74 | Godkänt |
| Invandrade | 110,46 | 84,76 | 12,36 | 3,57 | 25,70 | 12,71 | Underkänt |
| Utvandrade | 83,60 | 73,43 | 9,70 | 2,80 | 10,17 | 11,01 | Osäkert |
| Födda, under 30 | 26,85 | 25,63 | 4,55 | 1,31 | 1,22 | 3,85 | Godkänt |
| Födda, 30–34 | 32,65 | 38,12 | 5,81 | 1,68 | 5,47 | 5,72 | Osäkert |
| Födda, 35+ | 34,00 | 28,64 | 5,21 | 1,51 | 5,36 | 4,30 | Osäkert |

En upprepning av 2024 ger 0,91 i absolutfel för födda jämfört med modellens 1,11. Skillnaden är mindre än ett standardfel. Modellen visar ingen säker fördel. Fler körningar kan minska osäkerheten men inte ta bort den systematiska överskattningen av invandringen. Försök inte kompensera den med fertilitet. Jämför externt givna migrationsförlopp i särskilda scenarier och reservera nya tidsperioder för nästa utvärdering.

## Upprepa

```powershell
python -m nativity.calibration outputs/train48.csv --workers 10
python -m nativity.calibration outputs/train48.csv --forward outputs/test48.csv --workers 10
python -m nativity.calibration docs/train48.csv --forward docs/test48.csv --observed 97491 92212 89434 77483 27048 40218 30220
```

De två första kommandona kräver lediga sökvägar. Det sista utvärderar de arkiverade körningarna direkt. För egna körningar av vinnaren lägg till `"opening_shift": 1`, `"attempt_scale": 1.2` och `"rates": {"die": 0.0016, "immigrate": 0.011, "emigrate": 0.0082}` i en kopia av [sverige.json](../examples/sverige.json).
