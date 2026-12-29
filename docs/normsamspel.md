# Varför blir det ingen extra förstärkning?

[Det första försöket](normforsok.md) · [Normkartan](normer.md) · [Kör om analyserna](normdiagnostik.md) · [Forskningsplanen](forskningsplan.md)

## Tre olika frågor

1. **Verkar båda i samma riktning?** Ja, i det kontrollerade försöket höjer båda tröskeln inför första barnet. De tar inte ut varandra där.
2. **Blir effekten tillsammans större än summan?** Det kräver en extra samspelseffekt. I modellen adderas signalerna före beslutet. När samma par prövas med båda förändringarna återstår nästan inget samspel i sannolikheten att påbörja ett försök.
3. **Växer skillnaden över tid?** Antalet födda kan avvika mer när färre födda i en generation ger färre möjliga föräldrar i nästa. Det kan ske även om den individuella påverkan är oförändrad.

Allt nedan avser syntetiska försök med koden i [a58fedf](https://github.com/lbsa71/nativity-simulation/tree/a58fedf). Vi har inte skattat svenska normeffekter eller valt nya modellvikter.

## Vad det första försöket stängde av

L mäter pressen att förklara att man saknar barn. J mäter pressen att motivera att man skaffar barn. I samtliga fyra jämförelsefall i det [första försöket](normforsok.md) låstes **både** L och J. [Network.step](../nativity/flow_graph.py) låter låsta värden ersätta beräknade resultat varje steg. Därför kunde ökad acceptans C inte sänka L, och vare sig språk D eller föräldraideal I kunde höja J. Andra vägar via exempelvis umgänge och upplevd kostnad var kvar. Det var ett försök med bestämda nivåer på två krav. Det mätte inte hur mycket de inkommande pilarna förstärkte utvecklingen.

### Först när allt annat hålls lika

Vid jämvikt med övriga ingångar neutrala får vi följande genom att räkna på [vikterna](../nativity/flow_graph.py) och kontrollera med 400 kvartalssteg. F är första barnets tröskel, S nästa barns. Båda reglagen för påverkan på beredskap är 0,4 som i ursprungsprovet.

| Inställning | F | S | Ändrad beredskap inför första barnet | Efter första barnet |
| --- | ---: | ---: | ---: | ---: |
| L = J = 0,5 | 0,50 | 0,50 | 0 | 0 |
| Bara L sänkt till 0,2 | 0,62 | 0,50 | −0,048 | 0 |
| Bara J höjt till 0,8 | 0,59 | 0,59 | −0,036 | −0,036 |
| Båda | 0,71 | 0,59 | −0,084 | −0,036 |

En ändring i L går direkt till F med vikten −0,4. J går via K med vikterna 0,6 och 0,5. Första barnets förändring blir precis summan. Efter första barnet försvinner den direkta vägen från L för den föräldern. Partnern kan fortfarande sakna barn. Värdena mäts på modellens skala, inte i procentenheter födelser.

Den interna slingan synlighet B → acceptans C → språk D → synlighet B har viktprodukten 0,6 × 0,5 × 0,3 = 0,09. Vid stationära ingångar och utan begränsning till skalans ändpunkter blir den lokala förstärkningen 1/(1−0,09) ≈ 1,10. Det gäller enbart B i denna del av signalnätet. Om A (exponering för vuxna utan barn) ökar från 0,50 till 0,60 vid neutralt I ger de två vägarna via C→L och D→J tillsammans cirka −0,0039 på beredskapsskalan inför första barnet. Det är mycket mindre än vår manuella ändring på −0,084. Vi valde stora fasta steg för att göra mekanismen synlig.

## Samma par, samma ögonblick

Jag spelade upp de fyra alternativen precis före [varje relevant beslut](../nativity/flow_events.py) under tio år med 20 frön. Endast referensfallet fördes vidare. Samma par, ekonomi, ålder, tidigare barn, önskan och tid kvar i steget användes därmed i alla fyra alternativ. Redan påbörjade försök och perioder utan möjlig start uteslöts. En kvinna kan bidra vid flera beslut.

| Inför kvinnans första barn, 29 428 beslutstillfällen | Referens | Lägre L | Högre J | Båda |
| --- | ---: | ---: | ---: | ---: |
| Parets beredskap i snitt | 0,5720 | 0,5341 | 0,5490 | 0,5111 |
| Minst 0,36 i beredskap | 94,40 % | 92,29 % | 93,53 % | 91,36 % |
| Beräknad sannolikhet för försöksstart i återstående del av steget | 13,11 % | 11,87 % | 12,35 % | 11,14 % |

**Här syns vad som tar ut vad.** I 196 fall räckte bara kombinationen för att paret skulle hamna under gränsen. I 176 andra fall hade endera förändringen ensam redan räckt. De senare kan inte passera samma gräns två gånger. Nettot var 20 extra passager av 29 428. Försöksstarten är dessutom slumpmässig ovanför gränsen och beror på återstående tid. Samspelet i startsannolikheten blev +0,036 procentenheter, nära noll. För de 24 198 tillfällena efter första barnet var motsvarande antal 3 respektive 3.

När vi låter livsloppen utvecklas självständigt kan det finnas fler tillfällen att försöka senare. Omstarter räknas igen. Pågående försök fortsätter även vid lägre beredskap och en graviditet kan uppstå utan försök. Därför är antalet försöksstarter, antalet par som någonsin försöker och antalet födda skilda utfall.

## Fler frön ändrar tolkningen av det gamla resultatet

Vi jämför de fyra fallen inom varje frö. Samspel = båda − bara lägre L − bara högre J + referens. Negativt betyder en större nedgång än summan av de enskilda nedgångarna. Positivt betyder mindre nedgång om båda sänker utfallet. Med flera tecken på huvudeffekterna måste man läsa alla fyra nivåer.

| Födda efter tio år | Referens | Lägre L | Högre J | Båda | Samspel |
| --- | ---: | ---: | ---: | ---: | ---: |
| Första 5 fröna, exakt omkörning | 209,0 | 193,6 | 191,6 | 191,8 | +15,6 |
| 96 frön inklusive de första fem | 196,85 | 190,29 | 189,24 | 183,95 | +1,27 |

Med 96 frön blev det **12,91 färre födda** i kombinationen än i referensen (ungefärligt 95-procentigt intervall för simuleringens medelvärdesskillnad −15,16 till −10,65). Den additiva förväntan var 182,68 födda. Samspel +1,27 har intervallet −1,90 till +4,45. Ursprungstolkningen att kombinationen gav ungefär samma utfall som en ändring i taget håller inte i det större provet.

Uppdelat i första barn och syskon var samspelet −1,22 respektive +2,49. Det finns alltså en viss utjämning mellan utfall. Födda utan föregående försök ökade med 0,65 mellan referens och kombination, men bidrog bara med +0,07 till samspelet. Den vägen förklarar inte huvudresultatet.

## Vad händer över generationerna?

Samma 32 frön i varje rad nedan, 300 startpersoner, samma tre födelsekohorter som tidigare och fyra steg per år. De båda kraven hålls på sina angivna nivåer under hela perioden. Antal födda är ackumulerade. Skillnaden i sista kolumnen gäller födda per 1 000 kvinnoår i åldern 18–49, före avrundning.

| År från start | Referens | Båda | Skillnad | Samspel i födda (95 % intervall) | Skillnad per 1 000 kvinnoår |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 197,84 | 185,09 | −12,75 | +5,38 (−0,55 till +11,30) | −8,21 |
| 25 | 345,91 | 320,66 | −25,25 | +3,09 (−6,00 till +12,19) | −5,99 |
| 40 | 583,34 | 496,75 | −86,59 | +13,16 (−4,14 till +30,45) | −11,50 |
| 60 | 1 017,38 | 833,28 | −184,09 | +17,31 (−15,00 till +49,62) | −11,61 |

Skillnaden växer från 6,4 % efter tio år till 18,1 % efter sextio. Efter sextio år är samspelet i födda per 1 000 kvinnoår +0,36 (−2,34 till +3,07). Även en lång serie med färre födda kan alltså ha litet samspel.

**Var uppstår de 184 färre födda?** Vi följer mödrarnas härstamning, även efter att personer lämnat modellen. Varje födsel räknas bara en gång.

| Modern tillhör | Referens | Båda | Skillnad |
| --- | ---: | ---: | ---: |
| Startbefolkningen | 317,69 | 297,47 | −20,22 |
| Döttrar till kvinnor i startbefolkningen | 442,91 | 350,44 | −92,47 |
| Dotterdöttrar och senare led | 70,28 | 37,56 | −32,72 |
| Inflyttade från utlandet eller deras efterkommande på mödernet | 186,50 | 147,81 | −38,69 |

Antalet kvinnoår föll från 10 194 till 9 445. En symmetrisk uppdelning per frö hänför **70,3** av skillnaden till färre kvinnoår och **113,8** till färre födda per kvinnoår. Även det senare måttet påverkas av ålder, tidigare barn, partner och migration. Det är en bokföringsuppdelning, inte en orsaksskattning. Invandring i modellen beror på befolkningens storlek och kan därmed också förstärka skillnader. Yngre generationer har ofullständig uppföljning. Vi mäter inte slutligt barnantal.

## Hur mycket gör de faktiska pilarna?

Ett andra försök låter L och J röra sig fritt. Vi slår av och på C→L (acceptans till press att motivera frånvaro) och D→J (språk till press att motivera föräldraskap). Alla andra pilar, inklusive I→J, finns kvar. Referensen är därför en annan än ovan.

| Födda, 32 frön | Båda pilar av | Bara C→L | Bara D→J | Båda på | Samspel |
| --- | ---: | ---: | ---: | ---: | ---: |
| 10 år | 196,00 | 195,59 | 195,81 | 195,72 | +0,31 |
| 25 år | 340,41 | 342,91 | 342,06 | 341,50 | −3,06 |
| 40 år | 569,97 | 574,56 | 577,19 | 574,78 | −7,00 |
| 60 år | 984,78 | 996,78 | 1 003,34 | 998,69 | −16,66 |

Vid 60 år blir det **13,91 fler** födda med båda pilarna aktiva (−0,12 till +27,93). Samspelet −16,66 (−33,70 till +0,39) betyder här en mindre ökning än den additiva. Skillnaden per 1 000 kvinnoår är −0,11 (−1,55 till +1,32). Den stora nedgången med låsta krav kan alltså inte tillskrivas dessa två återkopplingsvägar.

### Varför kan tecknet skifta?

Alla signaler påverkar nästa ruta genom avvikelsen från 0,5. Under den punkten kan samma pil bidra i omvänd riktning jämfört med över den. A är ett utjämnat mått på andelen vuxna 18–49 utan registrerade barn. Även unga, väntande, ofrivilligt barnlösa och gravida ingår. Alla börjar utan barn. När många i samma ålder får barn tillsammans faller A och i nästa våg kommer unga vuxna utan barn in. Signalen blir därför känslig för kohorterna.

| År i försöket | A, tre kohorter | L | J | F | A med jämnt viktade åldrar 18–49 vid start |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1–5 | 0,816 | 0,479 | 0,516 | 0,522 | 0,863 |
| 6–10 | 0,392 | 0,464 | 0,586 | 0,586 | 0,598 |
| 11–20 | 0,173 | 0,547 | 0,565 | 0,507 | 0,287 |
| 21–30 | 0,525 | 0,532 | 0,514 | 0,475 | 0,465 |
| 31–40 | 0,516 | 0,477 | 0,569 | 0,568 | 0,511 |
| 41–50 | 0,266 | 0,534 | 0,523 | 0,491 | 0,305 |
| 51–60 | 0,345 | 0,541 | 0,467 | 0,438 | 0,356 |

Tolv frön i vardera startfördelningen, full normkarta. Ort och steg vägs med antalet kvinnor 18–49. Tröghet gör att A och L inte vänder samtidigt. Bredare startåldrar ändrar vågorna men löser inte det gemensamma problemet att ingen har barn vid start. Det finns inget särskilt arv av föräldrarnas normer till barnet. [Nya personer](../nativity/flow_people.py) får en ny slumpad grundegenskap och delar senare ortens omgivning.

## Om kraven bara ändras i tio år

Med samma 24 frön släpptes låsen i alla fyra alternativ efter år tio. Alla 96 förlopp matchade sina varaktiga motsvarigheter vid år tio. Därefter kunde signalerna i båda grupperna utvecklas fritt. Tidigare födslar och normernas kvarvarande tillstånd följde med. Nedan jämförs båda ändringarna med respektive referens.

| Utfall | Krav låsta alla 60 år | Lås bara de första 10 åren |
| --- | ---: | ---: |
| Födda år 1–10, skillnad | −10,58 | −10,58 |
| Födda år 1–60, skillnad | −170,54 | −60,04 |
| Födda enbart år 41–60, skillnad | −89,96 | −25,75 |
| Kvinnoår enbart år 41–60, skillnad | −496,26 | −223,69 |
| Födda per 1 000 kvinnoår enbart år 41–60, skillnad | −10,67 (−13,55 till −7,79) | −1,06 (−4,16 till +2,03) |

**Den demografiska följden överlever den första förändringen.** Efter att låsen släppts föds fortfarande färre barn under de sista tjugo åren (−25,75 med intervall −41,28 till −10,22), samtidigt som skillnaden per kvinnoår är osäker och liten. Det är förenligt med att de mindre födelsekullarna spelar roll även när normpåverkan har försvagats. Det ger inget säkert belägg för att en norm har ärvts eller förstärkts.

I jämförelsen med 24 frön är den varaktiga skillnaden −170,54. I huvudserien med 32 frön är den −184,09. Samma 24 används på båda sidor i tabellen för att isolera skillnaden mellan försöksuppläggen.

## Vad bör ändras först?

1. Ge startbefolkningen åldersanpassade ingående familjer och tidigare barn. Jämför med samma start efter en inkörningsperiod. Håll åldersfördelningen fast i en separat standardiserad jämförelse. Att bara förlänga dagens start kan föra med sig konstgjorda vågor.
2. Skilj den lokala andelen utan barn från exponering för personer som aktivt avstår och lever väl. Jämför åldersspecifik exponering med dagens gemensamma 0,5 som referenspunkt. Pröva vad en generation faktiskt förmedlar till nästa genom familjen och nätverken.
3. Behåll den additiva regeln som jämförelse. Pröva en särskild samverkan först om det finns en hypotes som kan motbevisas, exempelvis att höga föräldrakrav gör andras positiva barnfria liv mer relevanta för samma person. Mät i så fall betydelsen för första försöket bland annars jämförbara personer, även dem som väntar. En sådan regel ska kunna förlora mot den enklare modellen.

## Osäkerhet och kontroll

Intervallen är skillnader inom frö med medelvärde ± 1,96 standardfel över frön. De speglar enbart simuleringens slump vid givna antaganden. Flera utfall och uppföljningstider har jämförts. Samma start och frö minskar variationen, men olika händelser kan förskjuta senare slumpdrag mellan personer. Dödlighet, migration, partnerbildning och ekonomi är fortsatt syntetiska. Födelser i nya generationer är inte belägg för kulturell överföring.

[Körkod och definitioner](normdiagnostik.md) för alla fyra delprov. Befolkningsbalans, generationstillhörighet och summan av första barn och syskon kontrollerades vid varje rapporttid. De första fem fröna gav åter 209,0, 193,6, 191,6 och 191,8 födda. Inga ändringar i modellens standardkörning eller öppna forskningsbeslut.
