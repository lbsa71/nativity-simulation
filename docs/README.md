# Operator documentation

- [Tredje barnet, uppskjutande och ekonomisk osäkerhet](tredje-barnet.md)

- [Syskonfödslar under pandemin och återgång till arbetsplatsen](pandemi-syskon.md)

- [Syskonfödslar och ekonomiskt utrymme före graviditeten](syskon-ekonomi.md)

- [Var avviker Nativity från Sverige?](avvikelser.md) · [Sökbar jämförelse](avvikelser.html) · [Parameterlista](inventory74.csv)

- [Första barnet, parbildning, arbete, boende och uppskjutande](forsta-barnet.md)

- [Syskonfödslar, dödlighet och SCB:s justeringsposter](syskon-och-dodlighet.md)

- [Statistisk förenlighet och ackumulerade fel](slump-och-precision.md)

- [Vändpunkter i barnafödandet och 95-procentsmålet](vandpunkter.md)

- [Sveriges befolkning, punktvisa korrigeringar och 95-procentsmålet](sverige69.md)

- [Hur utebliven graviditet påverkar fortsatta försök och separation](vantans-foljder.md)
- [Arv och avstånd över 100 generationer](arv-och-avstand.md)

- [Individuell fertilitet, parkombinationer och partnerbyte](partnerbyte.md)

- [Varför börjar 1 092 öppna par inte försöka?](beslutstid.md)

- [Biologiska skillnader mellan parkombinationer](parfertilitet.md)

- [Från första barnet till nästa försök, graviditet och födsel](nastaforsok.md)

- [Vad ändras när vi känner till mammornas tidigare barn?](starthistorik.md)

- [Hur mycket av syskonvågen återstår när första barnet är givet?](forstfodda.md)

- [Tid från föregående barn till nästa försök och födsel](syskonintervall.md)

- [Syskonvågen vid tre olika startår](paritet.md)

- [Ålder, uppskjutande och den svenska nedgången](aldersprov.md)

- [Uppskjutande i de svenska ålderskurvorna](tidsforskjutning.md)

- [Hur gammal vill jag vara när barnet är tonåring?](foraldrarnas-alder.md)

- [Sveriges födelsetal och senare återhämtning](alder-och-aterhamtning.md)

- [När försvinner effekten av tillfällig barnönskan?](kvarstaende-effekt.md)

- [När slutar startvillkoren spela roll?](konvergens.md)

- [Uppvärmning tills startgenerationen lämnat modellen](uppvarmning.md)

- [Föräldrar och tidigare generationer vid start](startfamiljer.md)

- [Historisk kalibrering och given migration](historisk-kalibrering.md)

- [Ålderspyramid och tidsbegränsade störningar](chocker.md)

- [Kalibrering med fasta felgränser](kalibrering.md)

- [Svensk startbefolkning, nästa barn och utfallsprov 2024–2025](sverigestart.md)

- [Kontinuerliga graviditetstider och omkörda scenarier](handelseklocka.md)

- [Namn efter årskull, tradition och vigsel](namn.md)
- [Befolkningstillväxt, graviditetsutfall och tidssteg](tillvaxt-tidssteg.md)

- [Livslopp med SQLite, släktlinjer och lokal kapacitet](livslopp.md)

- [Livslopp, familjehändelser och två hem efter en separation](familjeliv.md)

- [Kör och ändra individmodellens flöde, diagram och tidssteg](flodesmodell.md)

- [Phase 1 model and data catalogue](phase-1.md)
- [Parameters used in the simulation and experiments](forskningssparbarhet.md#parametrar-som-användes)
- [Fas 1 · Resultat från kontrafaktiska körningar](phase-1-counterfactuals.md)
- [Specks adoption log](specks-adoption.md)
- [README draft review and decisions requiring approval](specks-draft-review.md)
- [Spårbarhet för forskningsunderlag, partnerhypotes och svenska datakällor](forskningssparbarhet.md)
- [Forskningsplan för Nativity](forskningsplan.md)
- [Barnönskan, tio dimensioner och tre konkurrerande hypoteser](barnonskan.md)
- [Svensk dagspress 1645–2026, språkbruk och förklaringsbörda](dagspress.md)
- [Normer, försök och födda i 50 syntetiska körningar](normforsok.md)
- [Varför normerna inte ger extra förstärkning, från samma par till 60 års uppföljning](normsamspel.md)
- [Vem behöver förklara sitt val? Svenska normer 1826–2026 och källornas gränser](normer.md)
- [Stad, land, flytt och gemenskap utan barn](stad-och-land.md)
- [Kört prov av digitalisering och barnafödande 2004–2025](stad-land-digitalisering.md)
- [ESS i Sverige 2006/07 och 2018/19 – stad, land och synen på barnfrihet](ess-barnfrihet.md)
- [Förlossningsrädsla, kejsarsnitt, smärtlindring och hemförlossning](forlossning.md)
- [Litteratur och mätning för varje ruta och pil i kartan över vardagsvillkor](aterkopplingar-evidens.md)
- [Återkopplingar i familjebeslut, hypoteser och motprov](aterkopplingar.md)
- [Årsvis individ- och hushållsmodell med svenska källor och validering](individmodell.md)
- [Hushållens sparande, prislistor och kört bostadsprisprov](hushallssparande-bostadspriser.md)
- [Konsumentverkets referensbudgetar och källfiler 2024–2027](konsumentverkets-referensbudget.md)
- [Kört syntetiskt nollprov för dejtingappar och barnönskan](dejtingapp-nollprov.md)
- [Svensk befolkningsbalans · körd källkontroll](scb-befolkningsbalans.md)
- [Historisk återspelning från 1966 · körda etapper bakåt](historisk-aterspelning.md)

Use one Markdown record per ID. Keep capabilities in flat SPEC-NNN.md files or numbered folders with specks.md. Keep independent PLAN-NNN.md records under plans/. Link requirement and decision sections in both directions.
Use @spec and @adr with section identifiers in source and tests, or adjacent PATH.specks.json mappings with spec and adr arrays. Only numeric SPEC-NNN#REQ-NNN and ADR-NNN#DEC-NNN identifiers resolve. Map older names to numbered sections and preserve the original source. Review roles in specks-policy.json. Only supervisors may grant permanent file or directory exemptions with reason and provenance.
Run `npx @lbsa71/specks check` to validate the catalogues or `npx @lbsa71/specks index --fix` to repair entries and add missing guides.
