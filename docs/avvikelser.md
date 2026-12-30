# Var avviker Nativity från Sverige?

[Uppföljning av syskonfelet 2022 och ekonomiska villkor](syskon-ekonomi.md)

[Öppna den sökbara jämförelsen](avvikelser.html) · [Forskningsplan](forskningsplan.md) · [Specifikation](../specs/SPEC-074.md) · [Metodbeslut](../adrs/ADR-048.md)

**Börja med syskonen 2022 och första barnet 2023–2024.** Riksmodellen ger 8 199 för många födda 2022. Av dessa är 6 672 syskon. Två år senare står första barnet ensamt för 10 312 av 19 263 för många födda. Att sänka alla födelserisker lika mycket skulle förvärra underskottet 2016–2018.

Den sökbara vyn fungerar lokalt. Välj scenario i Årsfel eller Träffsäkerhet. Övriga flikar visar egna, tydligt avgränsade jämförelser. Sök exempelvis på **2024 30-34** i Barnordning, **SBMB2** i Ekonomi eller **pair** i Parametrar. Klicka på rubriker för att sortera. Fel är modellvärde minus utfall.

## Var börjar felet?

[Huvudmodell PEHD](forsta-barnet.md), medel av 1 000 banor från samma start. Den följer grupper efter ålder, kön och barnantal. Givna SCB-värden för parandel, sysselsättning, inkomster, småhuspriser och migration påverkar utvecklingen. De är inga egna prognoser. Bolåneräntor och försäljningsuppgifter ingår i särskilda motprov.

| År | Första | Andra | Tredje | Fjärde och fler | Alla födda | Döda | Folkmängd vid årsslut |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2016 | −2 766 | −599 | −493 | −644 | −4 501 | −635 | −4 432 |
| 2017 | −932 | +456 | −216 | −610 | −1 301 | −1 611 | −6 898 |
| 2018 | −1 296 | −187 | +129 | −111 | −1 465 | −1 728 | −7 309 |
| 2019 | +1 502 | −165 | +681 | −129 | +1 888 | +1 900 | −10 881 |
| 2020 | +2 019 | +494 | +1 053 | +188 | +3 755 | +1 952 | −12 251 |
| 2021 | +181 | −371 | +123 | +343 | +276 | −1 471 | −18 883 |
| **2022** | +1 527 | **+3 969** | +1 791 | +913 | **+8 199** | −3 585 | −14 487 |
| **2023** | **+5 199** | +4 428 | +3 142 | +1 795 | **+14 564** | −2 439 | −889 |
| **2024** | **+10 312** | +3 891 | +3 042 | +2 018 | **+19 263** | +1 570 | +17 732 |

Små skillnader mellan kolumner beror på avrundning. Över nio år är överskottet 40 678 födda. Första barn står för 15 746, andrabarn för 11 917, tredje för 9 252 och övriga för 3 764. Det relativa överskottet är särskilt stort för tredjebarn, 6,7 % jämfört med 3,7 % för förstfödda. Förstfödda under 20 år överskattas med 3 692 på 4 517 observerade under nio år. De allra yngsta delar i dag en gemensam grundrisk till och med 19 år. Det går att pröva den förenklingen separat.

**Folkmängden maskerar stora skillnader.** År 2023 saknas bara 889 personer trots ett överskott på 14 564 födda det året. Vid slutet av 2024 finns 41 832 för många 0–2-åringar, 4 529 för få 3–9-åringar och 19 571 för få från 10 år. [Registerförändringar](ledger73.csv) ligger utanför prognosen. Ålderspyramidens avstånd 2024 är 0,510 procentenheter mot målet 0,25.

**Dödligheten har ett eget mönster.** Totalt saknas 6 048 dödsfall. Modellen ger 6 171 för få bland män och 123 för många bland kvinnor. Bland 70–79-åringar av båda könen saknas 7 244 dödsfall, medan det är 3 124 för många bland dem som fyllt 85. Av underskottet vid 70–79 år ger ålders- och könsgruppernas beräknade storlek ett bidrag på +473 och dödsfrekvensen −7 717. Pröva därför särskilt trenden för äldre män innan en allmän ändring av dödligheten.

[Alla 30 scenarier och 13 mått](overview74.csv) · [Folkmängd, döda och nyfödda efter kön](population74.csv). En träff avser en årsvis observation inom modellens 95-procentiga intervall. Det gemensamma [rangprovet](ranks73.csv) och [felgränserna](accuracy73.csv) gäller fortsatt. Försäljningsproven har [egna rangresultat](market_ranks73.csv) och [felgränser](market_accuracy73.csv). Ingen av de 30 varianterna klarar målen. Åren är redan granskade.

## Är det fel antal möjliga mödrar eller fel födelsefrekvens?

[Åldersgrupper och barnordning](births74.csv) visar antal födda efter ålder vid årets slut. Vi använder registerbaserade kvinnoår som två närmevärden för barnantalet vid årets början. Varje kolumnpar summerar till samma fel, avrundning undantagen.

| 2024, 20–44 år | Fel i antal födda | Gruppstorlek, föregående års andelar | Frekvens, föregående års andelar | Gruppstorlek, årets andelar | Frekvens, årets andelar |
|---|---:|---:|---:|---:|---:|
| Första | +9 682 | −445 | +10 127 | +2 847 | +6 835 |
| Andra | +3 669 | −648 | +4 317 | −1 791 | +5 461 |
| Tredje | +2 955 | +100 | +2 855 | −1 071 | +4 025 |
| Fjärde | +1 022 | +53 | +969 | −285 | +1 307 |

Båda uppdelningarna pekar mot för hög födelsefrekvens 2024. Av överskottet på 10 312 förstfödda i alla åldrar finns 6 633 vid 25–34 år. För 30–34 år ger modellen 20 716 mot cirka 17 367 observerade. Det återstår att skilja parbildning, försök, graviditet och födsel åt. En avvikelse i frekvensen säger inte vilken mekanism som orsakade den.

**Motexempel.** För första barnet vid 20–44 år under hela 2016–2024 byter frekvensbidraget tecken från +9 881 till −27 160 när vi byter nämnare. Samma års kvinnoår påverkas av årets egna födslar. Föregående år ligger före den sökta startpunkten. Ingetdera är ett observerat bestånd den 1 januari. Resultaten är en känslighetsanalys. Skillnaden mellan metoderna är inget statistiskt konfidensintervall.

Så här räknar vi för varje ettårsålder och barnordning innan vi summerar.

1. Återskapa modellens antal kvinnor före födsel genom att räkna tillbaka från fördelningen direkt efter årets födslar. En femte eller senare födsel lämnar modern i gruppen 4+.
2. Multiplicera SCB:s antal kvinnor vid föregående årsskifte med andelen i rätt barnantalsgrupp för samma årskull året före respektive under året. Båda används bara vid efterkontrollen.
3. Gruppstorlekens bidrag är skillnaden i antal kvinnor gånger jämförelsegruppens födelsefrekvens. Återstoden är frekvensbidraget. Även ålders- och könsspecifika dödsfall delas upp med modellens egen definition av riskgruppen efter åldrande, födslar och nettoflytt.
4. Redovisa födelser i alla åldrar. Utelämna uppdelningen utanför 20–44 år och där en jämförelsegrupp saknar nämnare. För femte och senare barn gäller det bland annat 20–24 år med föregående års andelar 2020, 2021 och 2024.

## Individmodellen har större avvikelser

[Ny jämförelse av de arkiverade individkörningarna](individual74.csv), 16 frön per variant. Årsmedel 2016–2023 per 5 000 personer i starten 2012. Samma fasta skala används genom hela perioden. [Tidigare kalibrering](historisk-kalibrering.md) avslutades 2015. Vid flerbörd räknas högst ett barn som förstfödd. Skillnader i registrering av tidigare barn kan påverka jämförelsen.

| Per år | Sverige | Fri migration | Given migration |
|---|---:|---:|---:|
| Födda | 59,01 | 102,15 | 95,01 |
| Första barn | 25,17 | 50,02 | 45,76 |
| Syskon | 33,84 | 52,12 | 49,25 |
| Döda | 48,98 | 56,80 | 58,95 |
| Invandrade | 61,03 | 69,87 | Indata |
| Utvandrade | 26,85 | 30,49 | Indata |

Med given migration återstår 36 för många födda om året och nästan 190 för många invånare vid utgången av 2023 per 5 000 startpersoner. Den nationella kohortmodellens bättre träff får därför inte användas som belägg för att individernas beslut är rätt modellerade. Standardfelen i filen avser medelvärdet över frön. Samma individer följs över tid.

## Arbete, inkomster, sparande och bostad

[Ekonomitabellen](economy74.csv) innehåller 221 jämförelser, varav 179 har värden på båda sidor. De 42 övriga omfattar 36 skattningar för kombinationen region, upplåtelseform och rum utan gemensam observation, fyra bostadsrättsgrupper utan simulerade hushåll och två ofullständiga kostnadsjämförelser. Mått som gäller olika populationer är märkta som indirekta. Återgivna bidragsregler och barnomsorgstaxor är kontroller av belopp. De visar inte vad hushållen faktiskt sparar.

- [Utbildning, sysselsättning och lön](individmodell.md). För 2024 är absolutfelet i genomsnitt 0,35 procentenheter för utbildningsandelar och 0,76 för sysselsättning vid oförändrade andelar. Båda varianterna med övergångar ger 0,77. De ger ingen förbättring över den enkla jämförelsen. Alla fyra löneceller ligger för lågt, i snitt 1 550 kr per månad.
- [Hushållens ekonomi](hushallssparande-bostadspriser.md). Disponibel inkomst ligger inom SCB:s redovisade marginal i fyra av fyra grupper. Utrymme efter boendet gör det i en av fyra. För par med två barn underskattas utrymmet med 37 001 kr per konsumtionsenhet och år. Samtidigt underskattas den samlade boendeutgiften med 41 221 kr per hushåll och år. Måtten har olika vikter, definitioner och medianer.
- [Upplåtelseform](scb-boendeutgifter-uttag.md). För samma tvåbarnsgrupp är hyresutgiften 114 179 mot 116 400 kr och utgiften vid äganderätt 404 060 mot 168 600 kr. Den samlade medianen i modellen är ändå 114 179 kr. Ägande saknar SCB:s skattekorrigering och urvalet av köpare skiljer sig. Kontrollera hushållens fördelning på upplåtelseformer och finansiering innan en gemensam kostnad ändras.
- **Priser och lån.** I 18 kommunår 2020–2025 är det genomsnittliga absoluta procentfelet för småhus 13,73 % mot 7,38 % för en enkel tillväxtprognos. Modellen underskattar Stockholm med i snitt 1,52 miljoner och överskattar Malmö med 618 000 kr. I låneprovet är belåningsgraden 79,0 % mot 69,0 %. Tolv simulerade förstagångsköpare i tre kommuner och FI:s nationella urval av nya bolån har olika sammansättning. Jämförelsen är en varningssignal.
- **Kvar att mäta.** Tid i stabilt arbete hos båda, sparande per barnantal över flera år, bostadsrättsköp, andelen sålda annonser, återtagna objekt och kvarvarande skuld. Utan dem går det inte att särskilja förlustaversion från brist på kapital till nästa bostad.

## Vad ingår i parameterlistan?

[336 poster](inventory74.csv) omfattar 43 nationella underlag, modellval, utfall och luckor. För individmodellen visas 33 inställningar, 21 grundvärden för sannolikheter och andelar, 10 motivvikter, 38 tillval, 66 signaler, 91 pilvikter och 34 registrerade flöden. Listan visar standardvärden och vilka tillval som kan användas. Den omfattar inte varje intern konstant eller alla tidigare scenariers överskrivningar. En social signal på en skala 0–1 saknar i regel ett direkt jämförbart svenskt mått. [Forskningsunderlag för rutorna och pilarna](aterkopplingar-evidens.md).

## Nästa motprov

1. Håll första barnet givet efter år och ålder när syskonökningen 2022 undersöks. Kontrollera om 1→2 och 2→3 fortfarande överskattas. Jämför med oförändrad syskonrisk och pröva känsligheten för tid sedan förra barnet.
2. Pröva 0→1 för 25–34 år och yngre än 20 separat. Prioritera barnantal vid årsskiftet och tid efter första sammanboendet. Pröva arbets- och bostadshinder bara för exponerade grupper. Kontrollera om de träffar både 2022 och 2023–2024.
3. Pröva en egen dödlighetstrend för äldre män. Jämför hushållens faktiska upplåtelseformer, skuld och kassaflöde inom varje grupp. Behåll tidigare gränser och pröva ändringar på nya år eller regioner.

## Reproduktion

[SCB:s ålders- och könsserier](swedish69.csv), [befolkningsserien](../nativity/annual.csv), [individkörningar](test50.csv) och de tidigare publicerade [riksproven](forsta-barnet.md) är versionshanterade. [Human Fertility Database, Sverige](https://www.humanfertility.org/Country/Country?cntr=SWE&lastUpdate=20250724), version 24 juli 2025, Max Planck Institute for Demographic Research och Vienna Institute of Demography, registerkälla SCB. Bearbetade uppgifter enligt [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). SWEbirthsVVbo anger uppnådd ålder, SWEbirthsRRbo används för periodens totalsummor per ordning och SWEexposRRpac för de två andelsmåtten. Den tidigare riksmodellens p_0–p_4 behåller SWEexposRRpa och årskullarna 1980–1995. Råarkivet stannar lokalt.

Kör från projektroten med en ny utdatakatalog. Den andra raden med Python kan också köras separat med docs som underlag för att bygga vyn utan HFD-arkivet.

```powershell
$archive = "$env:USERPROFILE/Downloads/SWE (1).zip"
python -m nativity.audit_panel $archive outputs/kontroll74
python -m nativity.audit_view outputs/kontroll74 outputs/kontroll74/avvikelser.html
```

Omkörningen av alla 30 riksscenarier gav 15 identiska resultatfiler jämfört med SPEC-073. Inga parametrar har anpassats till granskningsåren. Tidigare beslutspunkter står kvar.
