# Hur mycket förklarar uppskjutande, partnerålder och biologi?

[Uppföljning med separat kalibrering för varje barnantal och tre startår](paritet.md)

**Vi kan ännu inte tillskriva de tre mekanismerna en säker andel av Sveriges nedgång.** I Sverige minskade antalet födda med 18 974 mellan 2016 och 2024. Med alla tre mekanismerna aktiverade ger modellen i stället **12 881 fler**. Första barn minskar i modellen men syskon ökar ungefär dubbelt så mycket. Det ger en konkret ledtråd till nästa kontroll.

[336 körningar](age-panel59.csv) · [Jämförelser och osäkerhet](age-report59.csv) · [Svenska ålderskurvor](tidsforskjutning.md) · [ESS om åldersnormer](foraldrarnas-alder.md) · [Protokoll](../adrs/ADR-033.md)

## Huvudprovet

Uppgifterna är medelvärden för 24 frön. Antal är uppräknade till rikets skala. Officiella uppgifter kommer från [SCB:s födda](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101H/FoddaK/) och [föräldrarnas medelålder](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101H/MedelAlder1/). Föräldraåldrarna är en separat kontroll och påverkar inte parameterinställningarna.

| Utfall | Sverige 2016 | Sverige 2024 | Modell 2016 | Modell 2024 |
|---|---:|---:|---:|---:|
| Födda | 117 425 | 98 451 | 125 174 | 138 055 |
| Modern under 30 | 48 207 | 28 310 | 50 654 | 45 597 |
| Modern 30–34 | 40 176 | 40 656 | 40 065 | 48 758 |
| Modern 35+ | 29 041 | 29 481 | 34 454 | 43 700 |
| Förstagångsmammans ålder | 29,15 | 30,59 | 29,87 | 29,81 |
| Pappans ålder, alla födda | 33,90 | 34,58 | 33,23 | 33,76 |

Den observerade förändringen är −16,2 % och den simulerade +10,3 % av respektive startnivå. Förändringen i modellens ålder vid första förlossningen är −0,07 ± 0,62 år jämfört med observerade +1,44 år. Pappans ålder ökar med 0,53 ± 0,47 år bland födda med känd pappa. Det genomsnittliga åldersavståndet vid dessa födslar går från 1,80 till 1,59 år i modellen. Två olika förstagångsföräldrars medelåldrar kan inte användas som ett direkt mått på åldersskillnaden i faktiska par.

**För många födslar hos yngre och för stor ökning hos äldre.** Sverige hade 19 897 färre födda med en mamma under 30. Modellen får bara 5 058 färre. I de två äldre grupperna tillsammans ökar antalet med 920 i Sverige och cirka 17 938 i modellen. Okänd ålder gör att grupperna i SCB inte summerar exakt till totalen. År 2024 underkänns totalen och grupperna under 30 och 35+. Gruppen 30–34 är osäker. År 2016 klarar de två yngre grupperna testet, medan antalet totalt och gruppen 35+ är osäkra.

### Första barn och syskon drar åt olika håll

| I modellen | 2016 | 2024 | Förändring ± två standardfel |
|---|---:|---:|---:|
| Första barn | 75 942 | 63 614 | −12 328 ± 7 324 |
| Syskon | 49 232 | 74 440 | +25 209 ± 6 893 |
| Alla födda | 125 174 | 138 055 | +12 881 ± 10 292 |

Första tvillingförlossningen ger ett första barn och ett syskon. I treårsmedlen 2016–2018 mot 2022–2024 minskar första barn med 10 089 och syskon ökar med 13 460. Totalt ger det +3 372 ± 5 078 mot observerade −15 146. Felet finns alltså kvar även om vi minskar beroendet av ett enskilt ändår. Antalet modellerade syskon steg redan från cirka 49 200 år 2016 till 63 500 året därpå. Modellen kan bära med sig en våg av första barn från starten. Det måste prövas med annan starttid och bättre initial historik.

Detta är en uppdelning av **modellens** utfall. Den använda svenska ålderstabellen skiljer inte på första barn och syskon. Den säger därför inte hur stort felet är för respektive ordningsnummer. I medeltal per 5 000 startpersoner minskar påbörjade försök i par från 97,4 till 87,7, varav försök till första barn från 50,1 till 36,9. Registrerade graviditetsförluster går från 12,2 till 12,9. Dessa serier är inte kalibrerade svenska observationer.

## Motprov

Positiv andel betyder att modellen återger en minskning, negativ andel att den i stället ger en ökning. Varje kolumn dividerar den simulerade minskningen med Sveriges minskning för samma jämförelse. Intervallen är ± två standardfel i procentenheter. De är inte sannolikheter och kan gå utanför 0–100.

| Scenario | 2016 mot 2024 | Treårsmedel |
|---|---:|---:|
| Alla mekanismer, DPB | −67,9 ± 54,2 % | −22,3 ± 33,5 % |
| Tidigare modell | +58,7 ± 50,7 % | +58,3 ± 32,6 % |
| Utan de tre mekanismerna | +14,6 ± 54,8 % | +47,8 ± 49,5 % |
| Utan åldersstyrda beslut, PB | +25,8 ± 47,9 % | +57,2 ± 34,6 % |
| Partner behandlad som jämnårig, DB | −41,6 ± 35,5 % | −7,5 ± 35,3 % |
| Utan biologisk nedgång efter 27, DP | −82,9 ± 63,6 % | −52,0 ± 46,6 % |
| Åldersnormer frysta vid 2012 | −38,7 ± 46,0 % | −15,1 ± 31,0 % |
| Ingen tidsbrådska | −20,4 ± 57,7 % | −28,3 ± 35,3 % |
| Pension utan effekt | −42,9 ± 51,1 % | −22,6 ± 33,8 % |
| Pension frigör tid | −60,0 ± 38,0 % | −20,0 ± 28,1 % |
| Idealet flyttas ytterligare två år | +2,9 ± 48,5 % | +49,2 ± 31,5 % |

Två kontroller är särskilt viktiga.

1. **Nivå och förändring kan ge motsatta omdömen.** Den tidigare modellen återger drygt halva minskningen men börjar på 172 746 födda 2016 och slutar på 161 604 år 2024. Med de nya mekanismerna sjunker det genomsnittliga absoluta årsfelet 2016–2024 från 65 690 till 27 100. Det räcker inte för att godkänna utvecklingen.
2. **Extra uppskjutande gör skillnad inom modellen.** Det ger 13 434 ± 8 721 färre födda 2024 än huvudprovet. Men huvudprovet rör sig åt fel håll. Stresstestet landar på 124 621 födda 2024, bara 553 färre än 2016. Åldern vid första födseln ökar med 0,39 ± 0,47 år. Treårsmedlen ger ett större fall, 7 455 ± 4 774 per år. Det går därför inte att hävda att stressprovet förklarar hälften av Sveriges nedgång. Det extra skiftet är antaget och årsberoendet är stort.

### Hur mycket tillför varje mekanism?

Här gäller frågan hur mycket **modellens minskning ändras** när varje mekanism införs. Positivt bidrag betyder större nedgång. Skillnaderna beräknas parvis före medelvärdesbildning. Alla åtta kombinationer ingår.

| Genomsnittligt tillskott över sex ordningsföljder | Antal födda i minskningen | Andel av svensk minskning, procentenheter | Treårsmedel, procentenheter |
|---|---:|---:|---:|
| D · Tidpunkt, social ålder och pension | −12 196 ± 6 366 | −64,3 ± 33,6 | −67,0 ± 30,5 |
| P · Faktisk partnerålder i åldersreglerna | −1 844 ± 5 069 | −9,7 ± 26,7 | −11,0 ± 17,6 |
| B · Biologisk ålder | −1 607 ± 8 999 | −8,5 ± 47,4 | +7,9 ± 33,3 |
| **Sammanlagt jämfört med alla av** | **−15 647 ± 12 529** | **−82,5 ± 66,0** | **−70,1 ± 58,7** |

D ändrar både startnivån och slutnivån. Med PB men utan D föds cirka 166 819 barn 2016 och 161 920 år 2024. D dämpar alltså nivån mer i början än i slutet. Denna skillnad i tid förklarar varför D kan ge färre födda i båda ändåren och samtidigt motverka nedgången. D omfattar också brådska och stopp. Det är inte en ren effekt av fler års väntan.

I den kompletta modellen bidrar B till en större nedgång med 2 845 ± 13 939 födda jämfört med DP. Den stora biologiska effekten på **nivån** behöver alltså inte ge en stor effekt på **förändringen**. Den separata effekten av partnerålder är också osäker. Ändrad pensionsriktning och utebliven tidsbrådska gav inga säkra skillnader i nedgång mot huvudprovet. Avvikelsen från att bara summera de tre enskilda bidragen var −395 ± 17 665 födda. Det ger inget tydligt stöd för att mekanismerna förstärker varandra i just detta prov. Stor osäkerhet gör att en förstärkning inte heller kan uteslutas.

## Vad behöver prövas härnäst?

Innan mer finjustering behöver vi svenska riskgrupper efter ålder, tidigare barnantal och tid sedan föregående barn. Kontrollera särskilt om för många unga vuxna får sitt första barn i början av simuleringen och därefter snabbt får syskon. Jämför samma kalenderår efter flera oberoende starter och håll isär medföljande barn, tidigare barn vid invandring och nyfödda. För att bedöma partnermarknaden behöver vi även observerade ålderspar vid relationsstart. Vi har inte anpassat effekterna efter utfallet eller gjort dem till nya standardvärden.

## Hur mekanismerna fungerar

Det här är ett förhandsbestämt känslighetsprov. ESS anger uppfattningar om andra. Kopplingen till beteende är ett antagande. Ett frivilligt stopp kan påverka planerade försök utan att hindra en oplanerad graviditet. Ett planerat försök kan också fortsätta när en graviditet inte längre är biologiskt möjlig i modellen.

### D · Uppskjutande, tidspress och framtida familjeliv

Båda partnernas beredskap prövas på nytt vid varje beslut. Vid väntad ålder vid födseln under idealåldern minskar beredskapen med upp till 0,36 över fem år. När den egna upplevda övre gränsen närmar sig kan brådska i stället tillföra upp till 0,12. Under de sista två åren före gränsen börjar beredskapen avta. Två år efter gränsen upphör planerade försök, även pågående. Parternas befintliga villkor för gemensamma försök och tidigare beslut att sluta gäller fortfarande.

[De två svenska ESS-omgångarna](foraldrarnas-alder.md) ger idealålder 25,7 → 26,8 för kvinnor och 27,1 → 28,3 för män. Motsvarande övre gränser är 42,5 → 44,1 respektive 47,8 → 49,0. Vi interpolerar från 2006,5 till 2018,5 och håller sedan talen fasta. Individerna får ett personligt tillägg med standardavvikelse två år som gäller båda åldrarna. Detta innebär **ingen pålagd ny normförskjutning efter 2018,5** i huvudprovet. Scenariot `later` höjer idealen med ytterligare två år successivt 2016–2024. Det är ett stresstest.

Vi räknar på föräldrarnas ålder vid en tänkt födsel om nio månader och därefter när barnet blir 13, 16, 19 och 25. För varje ålder ökar den antagna pensionseffekten linjärt från 65 till 69 och medelvärdet påverkar beredskapen med högst −0,20 i huvudprovet. Alternativen är noll och +0,20. Vi har varken observerad individuell pensionsplan eller skattad effekt av pension. Den förenklade regeln om arbete till 67 i ekonomimodellen ändras inte.

### P · Vilken ålder partnern faktiskt har

Vi behåller de par som bildas enligt modellens regler. Vid beslutet använder vi mannens faktiska ålder eller prövar hur samma åldersregler fungerar om han betraktas som jämnårig med kvinnan. Vi ändrar varken hans födelseår, tidigare barn eller tidigare arbetsliv. Räknat över hela livsloppet kan senare par och utfall skilja sig som följd av andra beslut. P utan D och B ska ge exakt samma födelser som referensen, vilket är ett kontrollprov. Ett separat straff för åldersskillnaden skulle riskera dubbelräkning. [Europeiska resultat](https://doi.org/10.1553/p-nk6a-fj74) pekar också på olika mönster beroende på när relationen bildas.

Detta skattar ålderns betydelse vid försök och graviditet under modellens partnerval. Det testar inte hur en annan partnermarknad hade påverkat parbildningen. Modellen begränsar redan vilka åldersskillnader som kan uppstå.

### B · Biologisk ålder

Med B behålls den tidigare ålderskurvan för kvinnan, med topp vid 27. Mannens åldersfaktor minskar linjärt från 1 vid 32 år till 0,8 vid 52. För naturlig befruktning dras en privat gräns för varje individ med medelvärde 51,5, standardavvikelse tre och klippning till 40–57 år. Personen får inte veta sin dragna gräns i förväg. Modellen representerar upphörd ägglossning med denna approximation. Symtom under klimakteriet modelleras inte. Den tidigare gränsen för nya försök i par vid kvinnans 50-årsdag finns kvar i alla scenarier. Det innebär att endast dragningar under 50 påverkar möjligheten direkt. Redan inledda graviditeter kan slutföras.

Vid standardrisken interpoleras sannolikheten för graviditetsförlust mellan 16, 12, 10, 11, 17, 32 och 53 procent vid 18, 22, 27, 32, 37, 42 respektive 46 års ålder. Den individuella inställningen `rates.loss` skalar kurvan relativt 0,14. Sannolikheten begränsas så att den inte inkräktar på sannolikheten för avbruten graviditet. Ensamståendes behandlingar har kvar sina särskilda åldersvillkor och sannolikheter för behandlingsframgång. Efter befruktningen gäller samma förlustkurva. I avsaknad av B hålls den kvinnliga biologiska faktorn fast efter 27 och grundrisken för förlust är konstant. Det är en konstgjord kontroll.

Underlag för riktning och storleksordning är [1177 om klimakteriet](https://www.1177.se/liv--halsa/sa-fungerar-kroppen/klimakteriet/), [en dansk studie av tid till graviditet](https://pubmed.ncbi.nlm.nih.gov/23517858/) samt [norska registerdata om missfall](https://www.bmj.com/content/364/bmj.l869). Värdena i koden är scenarier. Varken den kvinnliga kurvan, mannens faktor, fördelningen av menopaus eller förlustkurvan är gemensamt kalibrerade mot svenska försök. B mäter hela paketet. En enskild effekt av klimakteriet kan inte läsas ur B.

## Körning och tolkning

- Vi kör [2012 års start](../examples/historik.json) utan omstart, 5 000 personer, kvartal, kontinuerlig graviditetstid, frön 701–724. Vi förlänger [SCB:s årliga bruttoflöden](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101J/Flyttningar97/) till 2024. Ålders- och könscellerna summerar till 116 197 invandrade och 86 449 utvandrade 2024. Detta ger 61 respektive 46 personer i urvalet. Modellen saknar fullständig familjehistorik för inflyttade. Åren är retrospektiva jämförelser med redan kända utfall.
- Antal multipliceras med 9 482 855 / 5 000. Årsnivåer jämförs med [SCB:s antal födda](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BE__BE0101__BE0101H/FoddaK/). För godkänt krävs att absolut avvikelse plus två standardfel ryms inom 5 % för antalet födda och 15 % för varje åldersgrupp i båda ändåren. Grupperna bygger på ålder vid årets slut och utesluter okänd ålder. Två standardfel beskriver slump mellan frön. Parameterosäkerhet och fel i modellens konstruktion tillkommer.
- För varje frö är minskningen antalet 2016 minus antalet 2024. Dividera med Sveriges minskning och multiplicera med 100. Ett negativt värde betyder ökning. Varje mekanisms tillskott beräknas som genomsnittlig ändring när den läggs till i var och en av de sex möjliga ordningsföljderna, så kallade Shapley-värden. Summan är skillnaden mellan alla på och alla av. Dessa bidrag beror på vilka motprov vi valt. De ska inte adderas till uppskattningen från [den separata tidsförskjutningen](tidsforskjutning.md).
- I resultatfilen är `decline` modellens egen förändring, `contrast` skillnader mellan prov. `extra` betyder alla på minus alla av, `without_X` alla på minus varianten utan X, `vs_X` alla på minus ett alternativ. `interaction` jämför de tre mekanismernas samlade ändring med summan av deras enskilda ändringar. `endpoints` är 2016 mot 2024 och `triennia` jämför medelvärden för 2016–2018 och 2022–2024.

### Reproduktion

Från projektroten med Python 3.12 och lediga filnamn. De första två kommandona räcker för att kontrollera den sparade panelen.

```powershell
New-Item -ItemType Directory -Force outputs
python -m nativity.age_report docs/age-panel59.csv outputs/kontroll59.csv
python -m nativity.age_panel outputs/panel-ny.csv --workers 6
python -m nativity.age_report outputs/panel-ny.csv outputs/rapport-ny.csv
```

I en egen konfiguration med `"clock": "continuous"` aktiverar `"age_model": {}` samtliga tre mekanismer. Utelämnad inställning ger den tidigare modellen. Välj 0 eller 1 för `timing`, `partner`, `biology`, `urgency` och `freeze`. `retirement` går från −1 till 1 och `extra` från 0 till 4 år. Se [regler](../nativity/age_model.py), [körningar](../nativity/age_panel.py), [utvärdering](../nativity/age_report.py) och [förhandsval](../adrs/ADR-033.md).
