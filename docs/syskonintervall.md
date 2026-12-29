# Hur länge dröjer det till nästa barn?

[Uppföljning med svenska förstfödslar låsta per år och ålder](forstfodda.md)

**Modellen kan ge både för många syskon totalt och för sena andrabarn.** Med den tidigare regeln får cirka 20 procent ett andra barn inom tre år när nollintervall tas bort. Med längre väntetid för varje barnordning blir det 14 procent. Trots detta är den simulerade syskonökningen från 2016 till 2024 nästan oförändrad. Behåll möjligheten att styra tiderna separat. Låt sex månader ligga kvar som standard tills vi har bättre underlag.

[Ändra väntetider](#så-fungerar-regeln) · [Jämför körningar](changes62.csv) · [Följ födelseintervall](intervals62.csv) · [Tidigare kalibrering](paritet.md)

## Tiden efter första, andra och tredje barnet

[SCB:s Tid mellan barnen, s. 19–21 och 39–43](https://www.scb.se/contentassets/e92aa51b60e044dcae00e919d218ee1a/be0701_2017a01_br_be51br1702.pdf) följer även kvinnor som aldrig får nästa barn. Bland kvinnor födda i Sverige låg tiden tills hälften fått ett andra barn kring 36 månader under början av 2000-talet. För tredje barnet är det mer informativt att fråga när en fjärdedel fått ett till. I SCB:s historiska serier nås en fjärdedel efter 23–31 månader för andra barnet respektive 41–80 månader för tredje. Gränserna gäller olika årgångar och är inga statistiska acceptansintervall.

| Väntan före nya försök, månader | Andra inom tre år¹ | Tid till 25 % andra | Tid till 50 % andra | Tid till 25 % tredje |
|---|---:|---:|---:|---:|
| 6 för alla, tidigare regel | 20,3 ± 1,4 % | 39 mån | 67 mån | 58 mån |
| 12 för alla | 14,0 ± 1,2 % | 44 mån | 72 mån | 62 mån |
| 12 / 24 / 18 | 14,2 ± 1,0 % | 46 mån | 74 mån | 81 mån |
| 6, tidigare experimentella faktorer | 37,2 ± 1,3 % | 29 mån | 44 mån | 58 mån |
| 12 / 24 / 18, samma faktorer | 30,4 ± 1,6 % | 33 mån | 49 mån | 73 mån |

¹ Kolumnen med treårsandel utesluter intervall på noll månader, precis som vid tvillingar. Månadskolumnerna inkluderar alla barn i simuleringen. SCB kräver minst sex månaders intervall och har särskilda ålders- och födelselandsurval. I simuleringen ingår alla ursprung, med förenklad historik för invandrade. Jämförelsen visar storleksordning. Den är inte en exakt registervalidering.

**Andra och tredje barnet bör behandlas olika.** Tidigare regel ger 38,2 procent med nytt registrerat parförsök inom två år efter första barnet. Med 12 / 24 / 18 blir det 30,7 procent. Efter andra barnet går motsvarande andel från 20,1 till 0 procent, vilket följer direkt av tvåårsgränsen och den ytterligare slumpmässiga väntan. Hårda gränser kan alltså utesluta planerade täta födslar.

Som en kontroll närmare SCB:s slutår följer vi också dem som fått andra barnet 2012–2013 till slutet av 2016. I simuleringen får 20,2 procent ett barn till med tidigare regel och 10,3 procent med separata tider. Båda ligger under SCB:s 25-procentsgräns för dessa årgångar. Första barn följs av ytterligare barn i 29,5 respektive 26,1 procent av fallen under samma kalenderuppföljning. Dessa andelar inkluderar flerbörder och uppföljningstiden varierar med födelsedatum.

| Andel som fått nästa barn inom åtta år | 6 månader | 12 / 24 / 18 |
|---|---:|---:|
| Efter första | 64,1 % | 59,7 % |
| Efter andra | 35,6 % | 28,4 % |
| Efter tredje eller senare | 10,9 % | 11,1 % |

Åtta år räcker inte för att avgöra vem som slutligen avstår. För tredje eller senare barn saknas också en jämförbar svensk kontroll i det här underlaget.

## Varifrån kommer överskottet?

Modellen skapar en stor grupp förstföderskor innan syskonen börjar öka. Under 2012–16 föddes [246 548 första barn i Sverige](eurostat61.csv). På riksskala ger grundmodellen 294 759 ± 8 585, omkring 20 procent för många. Med separata väntetider blir det 293 731 ± 9 225. År 2016 ensamt gav grundmodellen 75 942 första barn mot 49 766 observerade, men bara 33 664 andra barn mot 42 999 observerade. År 2024 ger den 50 891 andra barn mot 37 129 observerade. För många förstföderskor och för lång väntan kan tillsammans flytta en våg av syskon framåt i tiden. Hur mycket vardera bidrar är ännu öppet.

| Scenario, start 2012 | Ändring syskon 2016–24 | Alla födda 2024 | Genomsnittligt absolut årsfel för alla födda 2020–24 |
|---|---:|---:|---:|
| Sverige | −11 886 | 98 451 | – |
| 6 månader | +25 209 ± 6 893 | 138 055 | 33 536 |
| 12 månader | +24 813 ± 6 773 | 134 736 | 30 185 |
| 12 / 24 / 18 | +24 497 ± 5 879 | 131 021 | 26 724 |
| 6, experimentella faktorer | +16 990 ± 5 453 | 147 854 | 43 840 |
| 12 / 24 / 18, samma faktorer | +18 729 ± 8 038 | 141 374 | 36 365 |

Efter byte från sex till separata väntetider ändras själva syskonökningen med −711 ± 7 776 i grundmodellen och +1 739 ± 8 866 med experimentella faktorer. I grundmodellen minskar årsfelen för första och tredje barnet men ökar för andra och fjärde eller senare. Förbättringen av totalen döljer därmed kvarstående fel.

**Omstart 2020.** Från 2021 till 2024 sjönk antalet syskon i Sverige med 11 023. Grundmodellen ger +5 680 med tidigare regel och +4 131 med separata tider. Skillnaden är −1 549 ± 5 849. Samtidigt ökar första barn i det senare provet med 37 438 mot observerade −4 705. Den avvikelsen uppträder även om syskonregeln ändras. Den kan påverka första barn indirekt via ändrade hushåll, återkoppling och slumpföljder.

**Nästa test.** Ge modellen samma antal förstagångsfödslar per år och ålder som Sverige i en separat diagnostisk körning. Pröva bara syskonen som oberoende utfall där. Jämför med fria första födslar och undersök sannolikheten för nya försök vid olika tider sedan födseln, inklusive tidiga försök. Håll isär att aldrig gå vidare och att behöva längre tid. Ett sådant prov kan visa hur mycket av vågen som redan skapas före beslutet om andra barnet.

## Så fungerar regeln

```json
{
  "clock": "continuous",
  "sibling_wait_months": {
    "second": 12,
    "third": 24,
    "fourth_plus": 18
  }
}
```

[Inställningarna](../nativity/flow_people.py) kan läggas i ett scenario som [historik.json](../examples/historik.json). Varje värde anger **tidigaste start av ett nytt planerat parförsök** i månader sedan moderns senaste levande födsel. Antalet tidigare barn väljer inställningen. Ett par kan vänta längre. Från den tidigaste möjliga tidpunkten tillkommer den vanliga slumpmässiga väntan på försök, sedan tid till eventuell graviditet och födsel. Därför betyder 12 månader till försök inte ett år mellan födslar.

- Gränserna kan passeras mitt i ett tidssteg. Varje utelämnat värde behåller sex månader. Tillåtet intervall är 6–120 månader. Första barnet har ingen syskonväntan.
- Efter tvillingar vid första förlossningen gäller nästa gång regeln för tredje barnet. Byte av partner och graviditetsförlust nollställer inte klockan. Båda föräldrarnas tidigare barn kan fortfarande påverka övriga beslutsregler.
- Redan inledda försök fortsätter enligt tidigare regler. Pågående graviditeter, behandling, oplanerade graviditeter och beslut om att sluta har inga nya tidsgränser. Nya planerade försök använder samma skyddsregel som tidigare under väntan. Försök som redan pågår vid simuleringens start har syntetisk historik och kan ha inletts tidigare än den nya gränsen.
- Försöksvärdena är scenarier. Det finns ingen ny skattning av hur lång tid svenska par faktiskt väntar med att försöka. Inställningen för fjärde och senare barn är särskilt osäker.

## Vad följs upp?

I [körningarna](spacing62.csv) jämförs 24 matchade frön 701–724 i vardera sex varianter. Samtliga använder åldersmodellen DPB, 5 000 personer vid start, fyra steg per år och svensk migration. Två varianter använder de [tidigare experimentella faktorerna](paritet.md) för försök. Övriga använder ordinarie hastighet. Ingen ny anpassning görs till kontrollåren.

[Uppföljningen](gaps62.csv) utgår från varje barn som föds i modellen 2012–2016 och följer nästa barn i åtta år. Första och andra barnet ger högst en observation vardera per mamma. Från tredje barnet ingår flera möjliga intervall för samma kvinna. Mammans barn före modellstart påverkar barnets ordning men får ingen egen plats som start på ett observerat intervall. Den som dör, flyttar ut eller aldrig får nästa barn ligger kvar i nämnaren utan registrerad fortsättning. Födelse efter utvandring kan inte följas. En omstart 2020 har för kort tid för åttaårsuppföljning och används bara för kalenderjämförelser.

I [sammanställningen](intervals62.csv) är m24 till m96 procent som fått nästa barn inom respektive antal månader. m0 räknar extra barn vid samma förlossning. apart36 utesluter nollintervall ur både täljare och nämnare. try12, try24 och try36 avser ett nytt registrerat parförsök före nästa barn. early_next följer endast födslar 2012–2013 till slutet av 2016. Vi tar medelvärdet av frönas andelar. Osäkerhet anges som två standardfel mellan frön och omfattar inte osäkerhet i modell eller källor.

För 25- och 50-procentsgränsen söker vi i varje körning den första hela månad när andelen nåtts bland samtliga startobservationer. Över körningar visar vi månaden då minst 12 av 24 nått gränsen. Tom cell betyder att gränsen inte nåtts tillräckligt ofta under uppföljningen. Det undviker att begränsa måttet till dem som faktiskt får fler barn.

## Återskapa provet

[Specifikation](../specs/SPEC-062.md) · [Förutbestämt protokoll](../adrs/ADR-036.md) · [Väntetid och uppföljning](../nativity/spacing.py) · [Scenarier](../nativity/spacing_panel.py) · [Kontroller](../nativity/spacing_report.py)

Kör från repots rot med Python 3.12 och en ny utdatakatalog. De incheckade källorna från SPEC-061 behövs.

```powershell
python -m nativity.spacing_panel outputs/prov62 --workers 6
python -m nativity.spacing_report outputs/prov62
```

I [förändringstabellen](changes62.csv) avser change sista året minus första jämförelseåret. paired_change är skillnaden mellan den förändringen och motsvarande sexmånadersregel för samma start och hastighet. mae är genomsnittligt absolut årsfel 2020–2024 mot [Eurostats svenska antal](eurostat61.csv), först medelvärdesbildat över frön. Jämförelseåren var redan kända före detta prov.

Samtliga 1 680 årsbalanser kontrollerades. För de två sexmånadersfallen reproducerades 624 tidigare årsrader med oförändrade utfall. De fem långa varianterna omfattar tillsammans 34 078 startobservationer över alla frön. Samma simulerade person kan återkomma i flera intervall och scenarier.
