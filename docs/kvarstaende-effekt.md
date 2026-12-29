# När försvinner effekten av en tillfällig skillnad i barnönskan?

**Födelsetalen kom nära varandra. Folkmängden gjorde det inte.** Under de sista 60 modellåren föddes i genomsnitt 304 fler barn i befolkningen som började med starkare barnönskan. Nästan hela skillnaden kan räknas fram ur hur många personår som fanns i de båda befolkningarna. Det behövs ingen kvarstående skillnad i födelsetal för att få den storleksordningen.

[64 körningar](panel56.csv) · [33 jämförelser](persistence56.csv) · [Första provet](konvergens.md) · [Svenskt motprov](alder-och-aterhamtning.md) · [Förhandsval](../adrs/ADR-030.md)

## Vad ändrades?

Vi upprepade bara jämförelsen mellan stark och svag barnönskan från [det första provet](konvergens.md). För varje nytt frö 601–632 startade vi två befolkningar om 1 000 personer med samma åldrar, besparingar och familjeband. För vuxna satte vi längtan F och undvikande G till 0,95 respektive 0,05 eller omvänt vid starten. Därefter uppdaterades komponenterna som vanligt. Det är en kraftig tillfällig förändring av två delar av barnönskan. Den fasta individuella drivkraften ändrades inte.

Vi använde den syntetiska svenska starten 2024, kvartalssteg, kontinuerlig graviditetstid och ingen migration under 240 år. Den sista startpersonen dog efter 105,25–118,5 år. Vid första gemensamma periodgränsen därefter, år 120, var medianen tre generationsled på mödernet. År 240 var medianen sju led. Uppvärmningspersonerna har då varit borta i mer än ett sekel.

## Resultat per utfall

| Mått | Starkare vid start | Svagare vid start | Parad skillnad ± två standardfel | Tolerans |
|---|---:|---:|---:|---:|
| Födda per 1 000 personår, år 0–30 | 13,79 | 11,89 | +14,89 ± 1,39 % | 5 % |
| Första födslar per 1 000 barnlösa kvinnoår, år 0–30 | 97,51 | 75,93 | +25,02 ± 2,69 % | 10 % |
| Födda per 1 000 personår, år 180–240 | 13,10 | 13,10 | −0,05 ± 1,38 % | 5 % |
| Första födslar per 1 000 barnlösa kvinnoår, år 180–240 | 78,73 | 77,95 | +1,07 ± 3,02 % | 10 % |
| Andel som fött före 45, fyllde 18 år under år 180–210 | 87,60 % | 87,52 % | +0,08 ± 0,93 procentenheter | 3 procentenheter |
| Invånare år 240 | 2 287 | 1 861 | +20,64 ± 3,68 % | 5 % |

Det fanns ett tydligt utslag i början. För de fyra kompletta 30-årsperioderna efter år 120 låg hela intervallet inom toleransen för båda födelsetalen i varje period. Skillnaden i folkmängd låg utanför i samtliga fyra. Slutbefolkningen var större i 31 av 32 par efter starkare längtan vid start.

För varje kvinna som ingick vid det första kvartalets början efter 18-årsdagen följde vi om hon födde ett första levande barn före 45-årsdagen. En kvinna som dog under uppföljningen är kvar i nämnaren. I de tre fullföljda grupperna efter år 120 var skillnaderna +0,33, −0,55 och +0,08 procentenheter. Alla tre klarade gränsen. För gruppen som fyllde 18 under år 210–240 saknas full uppföljning. Den redovisas därför inte. Periodmåttet använder i stället samtliga första förlossningar och antalet barnlösa kvinnor 18–49 vid kvartalens början som approximation av tiden under risk.

### Varifrån kommer de extra födslarna?

För varje par under år 180–240 beräknas antalet som antal personår gånger födelsetal. Skillnaden i personår multipliceras med parets genomsnittliga födelsetal. Skillnaden i födelsetal multipliceras med genomsnittligt antal personår. Bidragen summerar exakt till skillnaden i antal händelser innan avrundning.

| Händelser | Starkare | Svagare | Fler händelser | Bidrag från fler personår | Bidrag från olika tal |
|---|---:|---:|---:|---:|---:|
| Alla födda | 1 646,3 | 1 341,9 | +304,4 ± 58,6 | +306,7 ± 53,9 | −2,3 ± 20,0 |
| Första förlossningar | 658,1 | 536,2 | +122,0 ± 21,3 | +116,5 ± 21,2 | +5,5 ± 18,0 |

I andra raden används endast barnlösa kvinnoår 18–49. I båda fallen är bidraget från fler personår större än bidraget från olika födelsetal även när vi jämför den lägre gränsen för det första med den största absoluta gränsen för det andra. Intervallen för bidragen från olika tal omfattar noll. Det är en bokföringsmässig uppdelning. Den avgör inte om exempelvis partnerurval och ekonomi samtidigt har effekter som går åt olika håll.

### Hur ska uppvärmningen användas?

- För just denna tillfälliga störning kan mätning av födelsetalen börja vid **modellår 120** enligt den valda regeln. Det är den första tillåtna 30-årsgränsen, inte ett exakt biologiskt årtal. Vi kan inte dra samma slutsats om andra startstorlekar, ändrad åldersstruktur eller öppna gränser.
- För antal invånare och totalt födda behöver vi ett förankrat startbestånd och en egen kontroll av befolkningsbalansen. Att bara vänta ut startgenerationen tar inte bort de barn och barnbarn som hunnit födas.
- Den starka tillväxten i båda scenarierna gör nivåerna olämpliga som svensk prognos. [Sveriges observerade utveckling](alder-och-aterhamtning.md) kräver också variation inom åldrar. Skillnader i folkmängd räcker inte som förklaring.

## Osäkerhet och reproduktion

Relativa skillnader är medelvärdet över frön av skillnaden dividerad med medelvärdet inom paret. Jämförelsen av andelar sker i procentenheter. Osäkerheten avser variation mellan frön. Att ett intervall ryms inom toleransen innebär praktisk överensstämmelse för detta prov, inte exakt likhet. För att godkännas krävs minst två kompletta perioder i följd fram till sista observerbara perioden. Den förvalda summeringen av de sista 60 åren är en extra kontroll. Alla 33 jämförelser räknades om från rådata. Den tidigare panelens 504 resultat förblev oförändrade.

Från projektroten, med nya filnamn för utdata, kan du räkna om [rapporten](../nativity/persistence.py) och sedan upprepa [simuleringen](../nativity/convergence.py).

```powershell
New-Item -ItemType Directory -Force outputs
python -m nativity.persistence docs/panel56.csv outputs/analys56.csv
python -m nativity.convergence outputs/ny-panel56.csv --workers 6 --replication
python -m nativity.persistence outputs/ny-panel56.csv outputs/ny-analys56.csv
```
