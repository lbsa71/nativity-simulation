# Vad ändras när vi känner till mammornas tidigare barn?

[Uppföljning av pågående försök, graviditeter och nästa födsel](nastaforsok.md)

**Startbefolkningen går att förbättra kraftigt. Den svenska nedgången i andra och tredje barn återstår att förklara.** När vi låser förstfödslarna till Sveriges år och åldrar och rekonstruerar familjehistoriken minskar modellens ökning av alla syskon från 5 935 till 2 251 mellan 2016 och 2024. Sverige hade 11 886 färre. Skillnaden mellan modellversionerna är mindre än två standardfel. Med treårsmedel blir överensstämmelsen sämre.

Den mest användbara ledtråden kommer från en annan kontroll. När första barn föds direkt i simuleringen ser antalet tredje barn 2024 nästan rätt ut. Två stora fel tar ut varandra.

## Varför en träff på tredje barnet kan vilseleda

Vi jämför kvinnoår med exakt ett respektive två tidigare barn och födda i nästa ordning per 1 000 sådana kvinnoår. Här används enbart den körning där första barnet tilldelas direkt. Den har en faktisk, uppföljningsbar befolkning efter ingreppet.

| År | Nästa barn | HFD per 1 000 | Modell per 1 000 | Modellens fel i kvinnoår |
|---|---|---:|---:|---:|
| 2012 | 1→2 | 139,6 | 61,4 | +2,5 % |
| 2012 | 2→3 | 27,2 | 45,1 | −3,0 % |
| 2016 | 1→2 | 140,8 | 98,3 | +15,6 % |
| 2016 | 2→3 | 30,0 | 29,2 | −21,4 % |
| 2024 | 1→2 | 121,2 | 96,9 | +13,7 % |
| 2024 | 2→3 | 23,6 | 33,6 | −31,9 % |

År 2024 föds 12 407 tredje barn i den här körningen mot Sveriges 12 813. Modellen har bara 68 % av Sveriges kvinnoår med två barn men cirka 142 % av frekvensen för tredje barnet. Produkten blir ungefär 97 % av det svenska antalet. Redan första året ligger frekvensen för andra barnet långt under den svenska trots att antalet kvinnoår ligger nära. En möjlig följd är att mödrar blir kvar längre med ett barn och att för få når två. Även ålderssammansättning, inflyttades historik och hur försöken startar kan påverka.

[Årliga frekvenser och fel i kvinnoår](rates64.csv) bygger på HFD:s åldersspecifika frekvenser viktade med dess kvinnoår vid föregående barnantal, 18–49 år. Modellen räknar exponering vid kvartalens början och barn efter ordning över samtliga födelseåldrar. Små skillnader i ålderstäckning, avrundning och flerbörd kan därför påverka jämförelsen. Ett andra barn kan vara den andra tvillingen. Måtten beskriver födda, inte sannolikheten för ett nytt försök. Jämförelsen är beskrivande och känslig för vilka åldrar som ingår i varje grupp.

## Huvudprov med exakt antal förstfödda per år och ålder

Vi använder [samma omviktning som tidigare](forstfodda.md). Vi följer framtida syskon till simulerade förstfödda och ger varje svensk ålderscell dess faktiska antal förstfödda. För 6 655 av 619 074 förstfödda saknas simulerade mödrar i precis rätt ålder och vi lånar förlopp från närmaste ålder samma år. Barn till kvinnor som redan hade barn vid inträdet räknas upp separat. Antalen nedan är på Sveriges skala.

| Födda | Sverige 2016 → 2024 | Tidigare förändring | Ny nivå 2016 → 2024 | Ny förändring ± 2 SE | Ändring mot tidigare ± 2 SE |
|---|---:|---:|---:|---:|---:|
| Andra | 42 999 → 37 129 | +2 691 | 34 289 → 35 811 | +1 522 ± 2 655 | −1 169 ± 5 202 |
| Tredje | 16 571 → 12 813 | +3 224 | 13 091 → 15 065 | +1 973 ± 2 289 | −1 251 ± 3 337 |
| Alla efter första | 67 330 → 55 444 | +5 935 | 51 253 → 53 504 | +2 251 ± 4 135 | −3 684 ± 7 383 |

För andra barnet krymper det genomsnittliga absoluta årsfelet 2020–24 från 3 187 till 2 676. För tredje krymper det från 1 836 till 1 692. Den viktigaste ändringen gäller nivån 2016. Bland kvinnor som redan hade barn vid inträdet ökar antalet andra barn då från 14 145 till 15 568 och tredje barn från 11 300 till 12 328. År 2024 bidrar samma kategori i den nya modellen med bara 1 264 andra barn och 3 161 tredje barn. Resten följer på förstfödslar under simuleringen.

### Motprov

| Förändring i antal | Andra | Tredje |
|---|---:|---:|
| Sverige 2016–24 | −5 870 | −3 758 |
| Ny start, sex månaders väntan | +1 522 | +1 973 |
| Samma barnantal, likformiga intervallvikter | +966 | +675 |
| Tolv månaders väntan | +4 550 | +858 |
| Separata väntetider 12, 24 och 18 månader | +2 772 | +1 214 |
| Tidigare anpassade försöksfaktorer, sex månader | −8 188 | +1 677 |
| Samma faktorer, separata väntetider | −8 701 | +3 119 |
| Förstfödslar styrda direkt, sex månader | −948 | −237 |

- **Treårsmedel 2016–18 mot 2022–24.** Sverige fick 4 773 färre andra och 3 131 färre tredje barn per år. Huvudprovet ger −199 respektive +2 845, jämfört med tidigare −2 667 och +1 912. Alla syskon går från tidigare −609 till +1 694 mot Sveriges −9 646.
- **Omstart 2020.** Mellan 2021 och 2024 ger sex månaders väntan +16 500 andra barn och −6 708 tredje mot Sveriges −5 763 och −3 392. Med separata väntetider blir det +15 405 och −7 014. Andra barnen börjar extremt lågt, 17 761 mot 42 892 år 2021 i sexmånadersprovet. En våg efter omstart kvarstår även med registerstyrt barnantal.
- **Tidigare kalibrering.** Faktorerna anpassades till 2013–15 i [paritetsprovet](paritet.md). De ger en nedgång för andra barnet och missar riktningen för tredje. Den här omkörningen ändrar inga faktorer. Åren efter 2015 har redan granskats i tidigare experiment och är ingen ny blind kontrollperiod.
- **Direkt styrning.** Av 7 834 tilldelade förstfödslar i småpopulationerna behövde ingen byta åldersgrupp. I 82 fall saknades en partner som uppfyllde tidskravet för att registreras som far. Detta prov påverkar vilka som blir mödrar, partnerhistorik och följande beslut. Den exakta omviktningen kan inte fånga alla sådana följder.

[Årsnivåer och barn efter tidigare föräldraskap](paths64.csv) · [Alla 48 jämförelser med osäkerhet och årsmedelfel](contrasts64.csv)

## Hur vi byggde startbefolkningen

1. **Observerat.** För varje ettårsålder 18–49 använder vi fördelningen på 0, 1, 2, 3 och 4+ tidigare barn den 31 december 2011 respektive 2019. HFD:s svenska registertabell summerar till nio färre kvinnor än den befintliga befolkningsfilen vid första starten och exakt samma antal vid den andra. Vi behåller den befintliga folkmängden och använder andelarna inom varje ålder. Systematiskt urval ger högst en kvinnas avrundningsfel per ålder och grupp i varje körning.
2. **Rekonstruerat.** Vi följer varje födelsekohort från året den fyller 15 till december före start. HFD:s svenska födda efter ordning och kohort divideras med kohortens kvinnoår. Vi fördelar avrundade födslar på 4 000 möjliga livsförlopp per kohort och drar sedan förlopp villkorat på ålder och tidigare barn. Vi bevarar så långt möjligt rangordningen av de tidigare familjestorlekarna. Historiken saknar individuella registerlänkar och tar inte särskild hänsyn till vilka som flyttat. Inga födslar efter respektive start används för denna rekonstruktion.
3. **Antaget.** Minst två kalenderår mellan historiska födelseår och högst ett barn per år. Intervall på 2–4 år till andra barnet och 3–6 år till senare barn har tre gånger övriga tillåtna vikter. Motprovet ger alla möjliga intervall samma vikt. Båda ger exakt samma antal kvinnor inom varje ålder och barnantalsgrupp för varje frö. I de två historikbankerna för 2012 saknades plats för tre födslar vardera och i 2020 års bank sex. Varje tilldelad kvinna kunde få en historik. Historiska tvillingar och korta intervall är en lucka. Under själva simuleringen finns flerbörd.
4. **Familjer.** Samma personer och par behålls. Minderåriga länkas om efter födelseår, med företräde för en befintlig mor som passar. Hennes nuvarande partner kan tilldelas faderskap om åldern medger det. Relationsstart och föräldrahistorik kan därför ändras. Ett matchat barn ger sin simulerade födelsetid, annars används mitten av året. Pågående graviditeter prövas på nytt med samma slumptal och försök initialiseras därefter med befintliga regler.

Ett konkret exempel är mammor med ett barn i åldern 30–34 år vid starten 2012. I gamla modellen hade 7,8 % fått sitt barn under de senaste tre åren. Det blir 63,0 % med viktade intervall och 65,4 % med lika vikter. **Detta är en skillnad mellan modellantaganden. Tid sedan senaste födseln är fortfarande okänd på individnivå.**

| Start och historik | Historiska barn under 18 år | Matchade till boende barn | Minderåriga utan föräldralänk |
|---|---:|---:|---:|
| 2012 viktad | 22 840 | 21 140 | 662 |
| 2012 lika vikter | 22 746 | 21 132 | 623 |
| 2020 viktad | 23 328 | 21 886 | 709 |

Tabellen summerar 24 syntetiska populationer per rad. Vid starten 2012 med viktning saknas efter omkopplingen båda föräldralänkarna för i genomsnitt 28 minderåriga per 5 000 personer, tidigare noll. Det är en modellbrist. Vi skapar inga extra personer för omatchade födslar. Detta försök ändrar även hushållens sammansättning och kan inte isolera en ren effekt av födelseintervall. Standardmodellen förblir oförändrad.

[Fördelningar, fel i procentenheter och andel med senaste barn under tre år](start64.csv) · [Länkar per körning](audit64.csv)

## Slutsats och nästa prov

Följ ettbarnsmödrarna från första födseln och dela upp tiden till nytt försök, graviditet och födsel efter ålder, partnerstatus och tid sedan föregående barn. Kontrollera särskilt hur många försök och graviditeter som redan pågår vid start för varje barnantal. Upprepa med en start där alla barn behåller en omsorgslänk. Kräv att både antalet kvinnoår och frekvensen vid 1→2 och 2→3 håller innan antal tredje barn används som stöd för en förklaring. Resultaten avgör ännu inte hur mycket av den svenska nedgången som orsakas av uppskjutande, partnerålder eller biologiska begränsningar.

## Källor, osäkerhet och reproduktion

[HFD. Human Fertility Database](https://www.humanfertility.org/Country/Country?cntr=SWE&lastUpdate=20250724). Max Planck Institute for Demographic Research (Germany) and Vienna Institute of Demography (Austria). Hämtad 29 december 2026, Sverigeversion 24 juli 2025. Registerkälla Statistiska centralbyrån via HFD. [Svensk dokumentation](https://www.humanfertility.org/File/GetDocumentFree/Docs/SWE/SWEcom.pdf) · [Användningsvillkor](https://www.humanfertility.org/Data/UserAgreement). HFD:s beräknade frekvenser och exponeringar har bearbetats enligt [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Registerunderlaget och den lokala banken ingår inte i repot.

I arkivet används SWEbirthsVVbo och SWEexposVV för rekonstruktion samt SWEmic och SWEexposRRpac för utfallskontroll. Fördelningen på tidigare barn kommer från separata SWEparity.txt under Input Data, Women by age and parity. Den här körningen använde en lokal summering av tabellen i 64 åldersrader, kontrollerade mot radtotalerna. Programmet kan också läsa själva registertabellen. Förstfödslar och jämförda antal kommer från [Eurostats svenska födda](eurostat61.csv) i [demo_fordager](https://ec.europa.eu/eurostat/databrowser/view/demo_fordager/default/table?lang=en). Källorna överlappar svenska register. Utfallen hålls utanför anpassningen i detta prov men är inte oberoende datainsamlingar.

216 simuleringar med 5 000 personer, fyra tidssteg per år, åldersmekanismerna DPB, samma migration och 24 frön 701–724 per variant. Vi kontrollerade 2 424 årsbalanser, återskapade tidigare årsresultat och kontrollerade omviktningen separat genom att summera svenska förstfödslar gånger simulerade syskon per första födelseår och ålder. Två standardfel beräknas genom att utelämna samma frö ur båda versionerna och skatta om vikterna, ett frö i taget. Det beskriver simuleringsvariation givet historikbanken. Osäkerhet om modellval, indata och alternativa historikbanker tillkommer.

Kör med Python 3.12 och nya målkataloger. Lägg HFD-filerna lokalt under outputs/hfd64. På den här datorn finns också den färdiga banken under outputs/hfd64/derived och körningarna under outputs/prov64.

```powershell
python -m nativity.maternal_hfd outputs/hfd64/SWE.zip outputs/hfd64/SWEparity.txt outputs/hfd64/bank
python -m nativity.maternal_panel outputs/hfd64/bank outputs/replik64 --workers 16
python -m nativity.maternal_report outputs/replik64 outputs/hfd64/bank outputs/hfd64/SWE.zip
```

[Specifikation](../specs/SPEC-064.md) · [Metodbeslut](../adrs/ADR-038.md) · [Historikbank](../nativity/maternal_hfd.py) · [Föräldralänkar](../nativity/maternal_opening.py) · [Körning](../nativity/maternal_panel.py) · [Utvärdering](../nativity/maternal_report.py)
