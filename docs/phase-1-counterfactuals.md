# Kontrafaktiska körningar med fas 1

Modellen kördes med samma syntetiska startbefolkning på 100 000 personer. Först reproducerades de ordinarie scenarierna A–D och både TFR och totala födslar stämdes av varje år. De extra körningarna ändrar utvalda sannolikheter och tidpunkter i samma modell. De visar vad de valda antagandena kan åstadkomma. Effektstorlekarna är syntetiska och någon kalibrering mot svenska observationer gjordes inte.

Frågor och historiska motprov kommer från överlämningen i [barnafödandeprocesser](https://github.com/lbsa71/darkest-harvest/blob/80c4315/docs/barnafodande-processer.md). Historiska kostnader från [barnkostnadskalkylen](https://github.com/lbsa71/darkest-harvest/blob/80c4315/specs/024-barnkostnad/README.md) användes inte som underlag för dessa parametrar.

## Konstant grundmotivation

Scenariot **B + C** kombinerar ett mer attraktivt barnfritt alternativ och färre födslar utan föregående intention, med samma grundmotivation som A. Det ger TFR 1,212 år 2025 jämfört med 1,964 i A. D har samma periodantaganden som B + C och tillåter en förändrad motivationsfördelning i senare födelsekohorter. D ger TFR 1,127. Modellens skillnad mellan B + C och D är 0,085 barn per kvinna. Den siffran beror på de valda parametrarna.

| Scenario 2025 | Barnönskan, % | Försök, % | Första | Syskon | Totalt | Ålder vid första | TFR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 58,45 | 7,26 | 1 943 | 2 655 | 4 598 | 25,86 | 1,964 |
| B | 46,64 | 5,71 | 1 665 | 2 046 | 3 711 | 26,05 | 1,780 |
| C | 61,07 | 7,79 | 1 202 | 1 224 | 2 427 | 26,97 | 1,430 |
| B + C | 49,24 | 6,20 | 961 | 820 | 1 781 | 27,22 | 1,212 |
| D | 44,87 | 5,64 | 901 | 728 | 1 628 | 27,35 | 1,127 |

Barnönskan och försök anges som årsandelar av kvinnor 15–49. Födslar avrundas till hela antal. I C ligger önskan och försök högre som andelar än i A samtidigt som födslarna minskar. När färre födslar går via den oplanerade vägen förändras sammansättningen av ålder och tidigare barnantal. Skillnaden i andelar kan därmed uppstå även när sannolikheten för barnönskan i ett givet tillstånd är oförändrad.

På den additiva skalan är interaktionen `B + C − B − C + A` år 2025 −0,033 för TFR och +242 för totalt födda. Färre födslar i tidigare steg påverkar hur många möjliga föräldrar som finns 2025. Slutsatsen om förstärkning beror på vilket utfall som mäts.

## Bostadsmarknad och hushållets fasta åtaganden

Alla bostadsfall utgår från B + C. Det första ingreppet representerar pristryck från tvåinkomsthushåll utan barn i ett gemensamt köparsegment. Som grov approximation antas 70 procent av de partnerbundna utan barn ha två inkomster. Andelen av alla partnerbundna i fertil ålder multipliceras med 3 år och med en faktor som ökar linjärt från 0 år 1990 till 1 år 2025. Fördröjningen läggs till åldern med högst sannolikhet för avsedd tidpunkt. Hushållets egna fasta åtaganden ger ett separat påslag på 1 år vid full infasning. Båda påslagen får verka för alla pariteter i detta test.

I körningarna med återkoppling används varje falls egen andel vid årets början. Kontrollen med given marknadsbana använder B + C:s andel vid samma år i alla fall. Den kontrollen gör det möjligt att variera egna åtaganden vid samma pristryck. Inkomster, lånebetalningar, bostadsutbud och ägarnas kapitalvinster ingår ännu inte som tillstånd.

| Fall 2025 | Barnönskan, % | Försök, % | Första | Syskon | Totalt | Ålder vid första | TFR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| B + C | 49,24 | 6,20 | 961 | 820 | 1 781 | 27,22 | 1,212 |
| Marknad | 49,44 | 6,21 | 942 | 790 | 1 733 | 27,58 | 1,177 |
| Fasta åtaganden | 49,50 | 6,22 | 938 | 782 | 1 721 | 27,67 | 1,169 |
| Båda | 49,73 | 6,21 | 915 | 746 | 1 661 | 28,04 | 1,126 |
| Båda med given marknadsbana | 49,73 | 6,21 | 916 | 748 | 1 664 | 28,02 | 1,128 |

Interaktionen `båda − marknad − fasta åtaganden + referens` var −0,0074 i TFR 2025 och −461 födslar summerat 1990–2050. Med given marknadsbana var motsvarande kontraster −0,0059 och −384. En stor del av den extra minskningen uppstod alltså redan med den givna marknadsbanan genom modellens övriga övergångar. Återkopplingen gav ett mindre ytterligare bidrag för dessa parametrar. Om grupperna köper olika objekt är noll pristryck det relevanta scenariot.

För kohorten född 2000 sjönk det fullbordade medelantalet från 1,377 i B + C till 1,327 när båda bostadsmekanismerna var aktiva. Barnlösheten vid 50 steg från 26,36 till 27,21 procent. De två fallen **båda** och **D** gav nästan samma TFR 2025, samtidigt som medelålder vid första barn och barnlöshet i kohorten född 2000 skilde sig. I D var motsvarande värden 27,35 år och 28,85 procent. Det är ett konkret skäl att jämföra tidpunkt och kohortutfall tillsammans med periodens TFR.

## Historiskt motprov

Observerad svensk TFR steg från 1,71 år 1934 till omkring 2,60 år 1945. Grundscenariot A föll från 2,673 till 2,605. Antalet födda i A steg samtidigt med 68 i den syntetiska befolkningen. Det senare utfallet fångar även förändrad storlek och ålderssammansättning. [Sandström, 2017, s. 1626](https://www.demographic-research.org/volumes/vol37/50/37-50.pdf#page=4).

Motprovet behåller konstant grundmotivation och ändrar partnerbildningsparametern med högst +0,12 och tidpunktskurvans topp med högst −1,5 år, linjärt infasat från 1934 till 1945. Varje fall har samma utgångsvärde 1934.

| Fall | TFR 1934 | TFR 1945 | Förändring |
| --- | ---: | ---: | ---: |
| A | 2,673 | 2,605 | −0,068 |
| Starkare partnerbildning | 2,673 | 2,775 | +0,102 |
| Tidigare timing | 2,673 | 2,625 | −0,048 |
| Båda | 2,673 | 2,806 | +0,133 |

Partnerbildning och timing kunde tillsammans vända tecknet. Uppgången var klart mindre än den observerade, och inget fall återgav utgångsnivån. Att A kom nära 1945 års observerade värde räcker alltså inte för att förklara uppgången. En historisk kalibrering behöver särskilda data om partnerbildning, födelseintervall och åldersspecifik fertilitet.

Pendling, reservhämtning och föräldraideal ingick inte i körningen. För de frågorna krävs separata övergångar för upplevd möjlighet att få vardagen att gå ihop, intention och påbörjat försök. Testbara motprov är lång pendling med och utan reservhämtning vid fast respektive flexibel arbetstid samt starkare föräldraideal med och utan förändrad upplevd förmåga.
