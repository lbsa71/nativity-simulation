# Namn i Livslopp

[Till körningen](livslopp.md) · [Krav](../specs/SPEC-043.md) · [Beslut](../adrs/ADR-018.md) · [Kod](../nativity/naming.py)

Nya körningar från kommandoraden med `--explore` eller `--sqlite` använder nu SCB:s namnfördelningar. Namn läggs till när en person kommer in i arkivet och kan ändras vid vigsel. De dras separat från modellens slumptal. Samma ID kan följas även om namnet byts. Gamla filer fungerar och behåller sina tidigare namn.

## Källor och luckor

| Uppgift | Underlag | Användning |
|---|---|---|
| Tilltalsnamn 1922–1997 | [SCB BE0001T100](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0001__BE0001G/BE0001T100/) | Antal per födelseår och kön bland de vanligaste tilltalsnamnen i den folkbokförda befolkningen vid slutet av 2021. Dödsfall och migration påverkar vilka som finns kvar. |
| Tilltalsnamn 1998–2022 | [SCB BE0001T05AR](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0001__BE0001D/BE0001T05AR/) | Nyfödda efter namngivningsår, använt som approximation för födelseår. Denna serie har företräde vid överlapp. |
| Efternamn 1980–2021 | [SCB BE0001T03Ar](https://www.statistikdatabasen.scb.se/goto/sv/ssd/BE0001T03Ar) | För startpersoner och invandrare används närmaste tillgängliga kalenderår vid inträde. Barn ärver i stället efternamn. |

Urvalet är villkorat på de publicerade listorna. Varje positivt antal delas med summan av tillgängliga antal inom gruppen. De tio vanligaste räknas bara en gång när de också finns i topp 100. Saknade och undertryckta antal lämnas utanför. Ovanliga namn underskattas. Särskilt tidiga år har få representerade namn. Som kontroll gav importen för 2022 bland annat Astrid 603 och William 690, och för 2021 Andersson 221 511 efternamnsbärare.

Före 1922 används 1922 års tilltalsnamn och efter 2022 används 2022 års. Profilen visar referensåret och markerar lånade år. Därmed kommer namnen i framtida generationer att likna dagens. Det finns ingen rekonstruerad namnstatistik för 1800-talet i denna version. Detsamma gäller dåtidens patronymikon. Efternamnsserien använder på motsvarande sätt 1980 respektive 2021 utanför intervallet.

[Lokalt underlag](../nativity/scb-names.json) innehåller 16 356 tilltalsnamnsceller och 4 200 efternamnsceller. F och M betecknar modellens kvinnor och män, S efternamn. Körningen fungerar utan nätverk. För att uppdatera underlaget kan man köra `python -m nativity.naming` från projektroten och granska ändringarna. Då hämtas tabellerna från SCB:s API och filen skrivs om. Källorna och bearbetningen finns i [importfunktionen](../nativity/naming.py).

## Antaganden om familj och ursprung

- Utan särskild inställning får alla samma svenska källunderlag. Inga uppgifter om etnicitet, födelseland eller språk härleds ur namn.
- En valbar scenariolista med egna viktade tilltalsnamn och efternamn kan representera en namntradition. Fälten initial och immigrant anger relativa vikter för startgruppen respektive nytillkomna invandrare. Ett barn får en av sina registrerade föräldrars traditioner med lika chans per förälder. Ursprunget avser bara namn. En tradition ändrar inga ekonomiska eller demografiska villkor.
- En separat lottning väljer vilken förälders aktuella efternamn syskon med samma föräldrar ärver. En ensam registrerad förälder för namnet vidare. Ett namnbyte mellan födslar kan ge olika syskonnamn.
- Vid vigsel med olika efternamn är sannolikheten för gemensamt efternamn i försöket 0,5. I så fall byter en av de två med lika sannolikhet. Fältet change styr andelen. Redan födda barn och tidigare makar byter inte automatiskt. Inget automatiskt återbyte vid separation. Detta är antaganden som går att pröva. De beskriver inga rättsregler eller observerade vigselfrekvenser.

## Exempel och kontroll

```powershell
python -m nativity.flow --config examples/familjeliv.json --explore outputs/Livslopp-SCB.html
python -m nativity.flow --config examples/familjeliv.json --years 90 --population 1000 --naming examples/namn.json --sqlite outputs/Livslopp-namn-43.sqlite
python -m nativity.livslopp outputs/Livslopp-namn-43.sqlite --open
```

[Exempelfilen](../examples/namn.json) låter en fjärdedel av invandrarna i förväntan få namn från en liten, påhittad finsk lista. Detta är ett funktionstest. För svensk standardfördelning utelämnas flaggan. Använd ett nytt filnamn om databasen finns.

I exemplet heter person **#1096** Alva Gustafsson vid ingången till 2046 och Alva Karlsson vid ingången till 2047. Sökningen följer visningstidpunkten. Formuleringen om namngivningsår under profilen gäller tilltalsnamnet. Alla 338 793 sparade personlägen i kvartalsprovet med 1 000 startpersoner matchade den tidigare körningen. Samtliga familjelänkar, in- och utträden och tidigare händelser stämde. Namnmodellen lade till 1 864 namnbyten. De 10 460 individerna omfattade 8 335 med lånat referensår, 903 med exempeltraditionen och 1 222 med SCB-vikter för det egna året.
