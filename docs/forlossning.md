# Att vilja ha barn och samtidigt frukta förlossningen

[Hur barnönskan kan förändras](barnonskan.md) · [Vardagsvillkor och service](aterkopplingar-evidens.md) · [Forskningsplan](forskningsplan.md)

**Två skilda frågor.** Kan oro inför en första förlossning göra att den som längtar efter barn undviker graviditet? Kan erfarenheten av en födsel ändra viljan, möjligheten eller tidpunkten för ytterligare ett barn? Den första vägen försvinner ur en studie som börjar på mödravården. Den andra underskattas om vi bara frågar dem som återkommer för en ny graviditet.

Riktad litteraturgenomgång 29 december 2026. Svenska intervjuer, register, kohorter och myndighetskällor jämförs med nordiska data och internationella forskningsöversikter. Sökspår var preconception fear of childbirth, subsequent childbearing, analgesia preferences, emergency and elective caesarean, planned home birth, transfer och unplanned out-of-hospital birth. Vissa resultat bygger på publicerade sammanfattningar. Detta är en forskningsskiss. [Fas 1](../nativity/fertility.py#L55) saknar dessa individuella tillstånd. Inga kliniska rekommendationer eller nya parametrar följer av kartan.

## Före, under och efter

```mermaid
flowchart TD
    R["R · Rädsla före graviditet"] --> U["U · Undvikande eller väntan med försök"]
    R --> F["F · Rädsla under graviditet"]
    F --> K["K · Önskat och faktiskt förlossningssätt"]
    F --> B["B · Önskad och given smärtlindring"]
    F --> H["H · Önskad och planerad födelseplats"]
    H --> T["T · Faktisk plats och eventuell överflyttning"]
    D["D · Avstånd och tillgänglig vård"] --> T
    K --> V["V · Upplevelse och återhämtning"]
    B --> V
    T --> V
    V --> R
    V --> N["N · Nästa barns utfall"]
    K --> N
    U --> N
```

R efter V gäller inför en möjlig **senare** graviditet. Vägen R–F kan bara följas bland dem som blir gravida. K, B och H består av flera tidpunkter. Diagrammet sammanfattar dem för läsbarhet. En medicinsk indikation kan påverka flera rutor samtidigt.

## Tio rutor med skilda mätningar

| Ruta | Uppgift per person eller förlossning | Underlag och begränsning |
| --- | --- | --- |
| R | Rädsla före första graviditet och inför en ny. Fråga separat om smärta, kontroll, tidigare erfarenheter och oro för barnet. | [Svenska intervjuer](https://pubmed.ncbi.nlm.nih.gov/36307851/) visar att rädsla kan föregå första graviditeten. Nio särskilt utvalda kvinnor ger ingen befolkningsandel. |
| U | Barnlängtan, vilja att undvika graviditet, skydd, tänkt startdatum och faktisk försöksstart | [Intervjustudien](https://pubmed.ncbi.nlm.nih.gov/36307851/) beskriver aktiva strategier för att undvika graviditet. [SCB](https://www.scb.se/hitta-statistik/artiklar/2017/Livspusslet-hinder-for-att-skaffa-barn/) belyser alternativa skäl för väntan. |
| F | Rädsla vid flera tillfällen, erbjudet och mottaget stöd, tidigare förlossning | [Svensk longitudinell studie](https://pubmed.ncbi.nlm.nih.gov/21764400/) och [Cochrane om insatser](https://www.cochrane.org/evidence/CD013321_nicht-pharmakologische-interventionen-bei-angst-vor-der-geburt-tokophobie-der-schwangerschaft). Registrerat stöd beror även på tillgång och hjälpsökande. |
| K | Önskemål, plan, indikation, beslutsögonblick och utfall. Skilj spontan vaginal, instrumentell, planerat och akut kejsarsnitt. | [SBU om önskemål](https://www.sbu.se/sv/publikationer/SBU-utvarderar/kejsarsnitt-pa-kvinnans-onskemal--fordelar-och-nackdelar-for-kvinna-och-barn/?pub=90859) avgränsar en särskild fråga. Alla planerade snitt kan inte räknas som önskade av patienten. [Svenska registerstudien](https://obgyn.onlinelibrary.wiley.com/doi/10.1111/1471-0528.13021) jämför utfall. |
| B | Önskad, erbjuden, tillgänglig och given metod, tid, upplevd effekt. Separera epidural (EDA), spinal, kombinationer, lustgas, andra metoder och ingen behandling. | [Svenska preferenser och utfall](https://pubmed.ncbi.nlm.nih.gov/25998874/), [Socialstyrelsen om EDA](https://www.socialstyrelsen.se/siteassets/sharepoint-dokument/artikelkatalog/ovrigt/2023-12-8887.pdf#page=21) och [Cochrane](https://www.cochrane.org/evidence/CD000331_epidurals-pain-relief-labour). Särredovisa anestesi vid operation och smärtlindring under värkarbete. Tillåt flera metoder. |
| H | Önskad plats, accepterad plan tidigt och plan vid värkstart. Ange planerad assistans och urvalskriterier. | [Nordisk kohort](https://obgyn.onlinelibrary.wiley.com/doi/10.1111/aogs.12858) inkluderar kvinnor antagna för hemfödsel vid förlossningsstart. Varken nekade eller alla som önskade föda hemma ingår. |
| T | Plats när barnet föds, oplanerad födsel utanför sjukhus, överflyttning före eller efter födsel, orsak, brådska och tid | [Socialstyrelsens fråga 5](https://www.socialstyrelsen.se/statistik-och-data/statistik/alla-statistikamnen/graviditeter-forlossningar-och-nyfodda) anger särskilda rapporteringskoder från 2023. Z38.1 kan inte identifiera planerade hemfödslar. [Svensk överflyttningsstudie](https://pubmed.ncbi.nlm.nih.gov/21742288/). |
| D | Restid vid aktuell tidpunkt, lokal tillgång till förlossningsvård, bedövning och stöd för planerad hemfödsel | [Svensk restidsstudie](https://pubmed.ncbi.nlm.nih.gov/33779982/) mäter resväg och oplanerad födsel utanför sjukhus. Lokal tillgänglighet för varje önskad metod återstår att kartlägga. |
| V | Smärta, kontroll, bemötande, skillnad mot plan, helhetsomdöme och fysisk återhämtning, med mättidpunkt | [Svenska kvinnor långt från klinik](https://pubmed.ncbi.nlm.nih.gov/34763514/) och [svensk hemfödselstudie](https://pubmed.ncbi.nlm.nih.gov/21742288/) belyser olika erfarenheter. Nöjdhet med smärtlindring och helhetsupplevelse kan skilja sig. |
| N | Ny önskan, försök, graviditet, graviditetsutfall, tid till nästa levande födsel, antal födda och slutligt barnantal | [Medicinska födelseregistret](https://www.socialstyrelsen.se/statistik-och-data/register/medicinska-fodelseregistret/) och [uppföljning av förlossningsrädsla](https://pubmed.ncbi.nlm.nih.gov/30431149/) ger delar av kedjan. Ett förlossningstillfälle kan avse flera barn. Utebliven senare födsel anger ingen orsak. |

## De 14 pilarna

| Pil | Fynd | Tolkning och motprov |
| --- | --- | --- |
| R → U | [Svenska intervjuer](https://pubmed.ncbi.nlm.nih.gov/36307851/) beskriver undvikande trots tankar på framtida barn. | Kvalitativt stöd. Följ även aldrig gravida. Står försöksstart still när rädslan minskar vid samma barnlängtan? |
| R → F | [Rädsla före graviditet](https://pubmed.ncbi.nlm.nih.gov/36307851/) och [förlopp efter inskrivning](https://pubmed.ncbi.nlm.nih.gov/34763514/) studeras i skilda urval. | Lucka mellan mätningarna. Ingen automatisk överföring av samma rädslenivå. |
| F → K | [Svensk uppföljning](https://pubmed.ncbi.nlm.nih.gov/30431149/) fann fler snitt bland kvinnor som tidigare fått stöd för svår rädsla. [Cochrane](https://www.cochrane.org/evidence/CD013321_nicht-pharmakologische-interventionen-bei-angst-vor-der-geburt-tokophobie-der-schwangerschaft) finner att insatser kan minska snitt, med osäkerhet om kliniskt betydelsefull förändring i rädsla. | Skilj önskemål och medicinsk indikation. Jämför inte behandlade med obehandlade som om rädslan från början varit lika. |
| F → B | [Svensk prospektiv studie](https://pubmed.ncbi.nlm.nih.gov/25998874/) skiljer preferens och mottagen behandling. | Indirekt. Pröva om rädsla förutsäger önskemål men inte tillgång eller faktiskt bruk efter hänsyn till förloppet. |
| F → H | [Nordiskt material](https://obgyn.onlinelibrary.wiley.com/doi/10.1111/aogs.12858) börjar efter valet. [Svenska intervjuer](https://pubmed.ncbi.nlm.nih.gov/36307851/) fångar oro före det. | Lucka. Rädsla för smärta och rädsla att förlora kontroll kan leda åt olika håll. Fråga även dem som bytt plan. |
| H → T | [Fyra nordiska länder](https://obgyn.onlinelibrary.wiley.com/doi/10.1111/aogs.12858) följde planerade hemfödslar. Omkring en tredjedel av förstföderskorna och 8 % av omföderskorna flyttades till sjukhus under förlossningen eller inom 72 timmar efteråt. | Observerad övergång. Överflyttning efter födseln ändrar inte födelseplats. Andelarna avser det nordiska urvalet. |
| D → T | [Svensk kohort](https://pubmed.ncbi.nlm.nih.gov/33779982/) fann högre risk för oplanerad födsel utanför sjukhus med längre resa. | Samband. Jämför risk per förlossning. Många fall kan ändå inträffa nära sjukhus där fler bor. |
| K → V | [Svensk uppföljning](https://pubmed.ncbi.nlm.nih.gov/34763514/) förknippar bland annat akuta snitt med negativa erfarenheter och rädsla. | Indikationen och brådskan kan påverka båda. Jämför inom samma ursprungliga plan och riskläge. |
| B → V | [Svensk studie](https://pubmed.ncbi.nlm.nih.gov/25998874/) fann mindre positiva helhetsupplevelser bland dem som fick EDA. [Cochrane](https://www.cochrane.org/evidence/CD000331_epidurals-pain-relief-labour) finner bättre smärtlindring och möjligen större nöjdhet med lindringen. | Olika utfall och studiedesign. Svårare förlopp kan öka efterfrågan på EDA. Försöken visar ingen tydlig ökning av snittfrekvensen. |
| T → V | [Svenska planerade hemfödslar 1998–2005](https://pubmed.ncbi.nlm.nih.gov/21742288/) visar större missnöje vid överflyttning. Bemötande och organisation nämns. | Själva komplikationen kan förklara delar av sambandet. Studera kontinuitet, brådska och avvikelse från plan. |
| V → R | [Svensk studie vid tre sjukhus](https://pubmed.ncbi.nlm.nih.gov/21764400/) kopplar negativ erfarenhet och tidigare rädsla till rädsla ett år efteråt. | Mät förändring från tidigare nivå hos alla. Oro ett år efteråt är ett närmevärde för rädsla inför ett nytt beslut. |
| V → N | [Stockholm, längre intervall](https://pubmed.ncbi.nlm.nih.gov/11950179/) och [annan svensk kohort, inget påvisat samband](https://pubmed.ncbi.nlm.nih.gov/24266603/). [Tysk panel](https://pubmed.ncbi.nlm.nih.gov/26238935/) gäller bredare välbefinnande. | Blandat. Skilj förändrad önskan från återhämtning, förändrad hälsa och förmåga att bli gravid. |
| K → N | [Svenska register, 771 690 förstföderskor med enkelbörd 1992–2010](https://obgyn.onlinelibrary.wiley.com/doi/10.1111/1471-0528.13021). Relativ övergångstakt till andra födseln jämfört med spontan vaginal första födsel var 0,85 efter akut och 0,82 efter planerat snitt. | Samband. Dessa hazardkvoter är varken absoluta sannolikheter eller effekter på önskan. Pröva tidigare fertilitetsproblem, ålder, hälsa och familjeplan. Lägg inte på en extra effekt om vägen genom V redan räknats. |
| U → N | [Svensk uppföljning 7–14 år](https://pubmed.ncbi.nlm.nih.gov/30431149/) fann fler än två förlossningar hos 8,2 % i gruppen med behandlad svår rädsla och 22,0 % i jämförelsegruppen. | Indirekt, selekterat deltagande och ingen separat skattning av undvikande. Registrera sena omstarter och återhämtning. Ingen behandlingseffekt kan utläsas. |

## Kontroll före användning

* **Första födseln.** Starta före graviditet. Följ även den som längtar starkt och undviker graviditet. Försök utan graviditet, graviditet utan uttalat försök, missfall, avbrytande och levande födsel har skilda nämnare. Avsaknad av förlossningspost får förbli okänd.
* **Nästa födsel.** Utgå från alla med ett första förlossningstillfälle. Redovisa tidigare levande födda och antal förlossningar separat. Dela efter flerbörd, ålder, region, tidigare hälsa, tidigare önskan och tid sedan födseln. Följ även dem som aldrig försöker igen. Hantera utvandring, död och avslutad observation.
* **Plats och överflyttning.** Räkna först efter plan vid förlossningsstart och sedan faktisk plats. Behåll överflyttade i ursprungsgruppen. Kontrollera kodtäckning per år och region. Före 2023 krävs särskilda underlag för planerad hemfödsel. [Engelska Birthplace](https://www.bmj.com/content/343/bmj.d7400) visar betydelsen av riskurval och tidigare födslar. [Cochrane](https://www.cochrane.org/evidence/CD000352_planned-hospital-birth-versus-planned-home-birth) fann mycket svagt randomiserat underlag för jämförelsen av planerad plats. Detta underlag avgör inte vilken plats som är säkrast för en individ.
* **Oberoende prov.** Pröva först om svenska fördelningar av förlossningssätt och smärtlindring kan återges under andra år än dem som använts för anpassning. Håll sedan tid till nästa barn undan. Testa om rädsla och upplevelse tillför prognosvärde utöver tidigare hälsa, avsikt och förlossningssätt. Om bara födslar finns går det inte att avgöra om önskan förändrats.

Särskild lucka gäller effekten av att i förväg veta att önskad hjälp kommer att finnas. Den kan påverka försöksstart långt före en eventuell behandling. Den som bara jämför mottagen vård bland födande kan inte pröva den hypotesen.
