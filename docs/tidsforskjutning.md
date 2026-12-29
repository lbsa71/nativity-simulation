# Räcker det att barnafödandet sker senare?

**En jämn förskjutning av hela ålderskurvan räcker inte för att återge nedgången 2016–2024.** I huvudräkningen blev det ungefär 3 300 färre födda än med oförändrade åldersspecifika tal i 2024 års befolkning. Det fanns då fortfarande ett överskott på cirka 24 000 födda jämfört med vad som faktiskt observerades. Beräkningen använder delar av utfallet för att mäta förskjutningen. Den är ett räkneexempel, ingen oberoende prognos eller kausal skattning.

[Individmodellen](aldersprov.md) · [Källuttag efter ålder](scb-cohorts57.csv) · [Medelålder för föräldrar](scb-parent-age60.csv) · [Samtliga jämförelser](tempo60.csv) · [Kod](../nativity/tempo.py) · [Antaganden](../adrs/ADR-034.md)

## Två olika jämförelser

[SCB:s ålderstabell](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101H/FoddaK/) ger 117 425 barn 2016 och 98 451 barn 2024. Det är **18 974 färre födda**. Vid analysen av enskilda åldrar håller vi oss till 15–48 år. Övriga åldrar samt okänd ålder bidrog med 53 respektive 95 födda.

| Mödrar 15–48 år | Antal födda |
|---|---:|
| Faktiskt 2016 | 117 372 |
| 2024 års antal kvinnor, fasta födelsetal från 2016 | 125 658 |
| Fortsatt tidigare förskjutning, beräknad enbart från 2008–2016 och 2024 års antal kvinnor | 126 347 |
| Senarelagt åldersmönster, ingen förändring av takten | 126 743 |
| Senarelagt mönster med snabbare uppskjutande än tidigare | 122 367 |
| Samma mönster med antagandet att inget uppskjutande pågick före 2016 | 115 450 |
| Faktiskt 2024 | 98 356 |

- **Jämfört med oförändrade tal** vid 2024 års befolkning saknas 27 302 födda. Huvudräkningen minskar detta avstånd med 3 292, alltså **12,1 %**. Medelåldern kan dock även stiga om födslar i yngre åldrar uteblir permanent.
- **Jämfört med 2016** ger huvudräkningen i stället en ökning med 4 995 födda i exakt observerade åldrar, då fler kvinnor fanns i åldrar med höga födelsetal. I förhållande till den observerade minskningen är det −26,3 % med tecken. Alternativet utan tidigare uppskjutande ger en minskning med 1 922, motsvarande +10,1 % av den totala nedgången. Dessa är olika antaganden, inte statistiska intervall.

### Kontroll efter moderns ålder

| Ålder vid årets slut | Observerat 2024 | Med snabbare uppskjutande | Med antagen tidigare takt noll |
|---|---:|---:|---:|
| 15–29 | 28 309 | 36 280 | 34 229 |
| 30–34 | 40 656 | 48 009 | 45 296 |
| 35–48 | 29 391 | 38 078 | 35 926 |

Båda alternativen ger för många födda i alla tre grupperna. Ett motprov med skilda förändringar för första barn och syskon skulle kunna ge ett annat resultat. Varken barnlöshet eller förändrade önskningar kan läsas av ur denna tabell.

## Hur räknades förskjutningen?

Vi använder [samma födelseår vid båda årsskiftena](alder-och-aterhamtning.md) och [SCB:s kvinnliga befolkning](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101A/BefolkningR1860N/). För varje ettårsålder dividerar vi födda med genomsnittligt antal kvinnor. Vi tar sedan medelåldern viktad med dessa tal. Då väger en stor årskull inte tyngre bara för att den är stor.

Medelåldern i den standardiserade kurvan var 30,58 år 2008, 31,03 år 2016 och 31,75 år 2024. Förskjutningen var 0,713 år under den andra åttaårsperioden. Den årliga förändringen steg från 0,057 till 0,089 år. Detta är inte samma mått som [SCB:s medelålder för nyblivna föräldrar](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101H/MedelAlder1/) där kvinnor som födde sitt första barn i genomsnitt var 29,15 år 2016 och 30,59 år 2024. De senare uppgifterna används som kontroll för individmodellen.

1. Flytta startårets kurva åt höger med den observerade förändringen i standardiserad medelålder. Interpolera mellan angränsande ettårsåldrar. Utanför intervallet används noll, vilket ger ett litet randfel.
2. Om alla födslar förskjuts likformigt tänker vi oss att en ökning i medelålder med r år per år gör att 1 − r av ett års födslar ryms i kalenderåret. Startåret kan redan vara påverkat. Skala därför kurvan med (1 − ny takt) / (1 − tidigare takt). Multiplicera med antalet kvinnor i slutåret.
3. Detta är en förenklad känslighetsanalys. [Human Fertility Databases metod](https://www.humanfertility.org/File/GetDocumentFree/Docs/methods.pdf#page=41) använder separata förändringar per födelseordning vid tempojustering. Vår totalsumma påverkas även av ändrad blandning av första barn och syskon, olika spridning i ålder och sammansättningsförändringar inom åldrarna. En stigande medelålder är i sig inget bevis för att samma individer väntar.

## Historiska motprov

| Period | Faktisk förändring, 15–48 | Förändring med uppskjutande enligt huvudräkningen |
|---|---:|---:|
| 1983–1990 | +32 152 | +12 593 |
| 1990–1999 | −35 768 | −4 563 |
| 1999–2010 | +27 454 | +1 994 |
| 2012–2024 | −14 770 | +18 433 |
| 2016–2024 | −19 016 | +4 995 |

För varje rad är föregående jämförelseperiod lika lång som den angivna. För 2012–2024 går uppskjutandet enligt detta mått något långsammare än under 2000–2012. Val av startår spelar alltså roll. De likformiga förskjutningarna missar även stora historiska uppgångar. De ska inte användas som fristående förklaring.

## Reproduktion

```powershell
New-Item -ItemType Directory -Force outputs
python -m nativity.tempo outputs/tid60.csv
```

Lägg till `--download-ages outputs/foraldraaldar.csv` för ett nytt separat SCB-uttag. Välj lediga filnamn. De 100 kombinationerna av period, åldersgrupp och scenario kontrollerades också med en separat linjär interpolering. I resultatfilen använder `decline_share` förändringen för 15–48 som täljare och den faktiska totalförändringen som nämnare. `rate_share` jämför i stället mot fasta tal för 15–48. `tail_change` anger förändringen utanför denna grupp.
