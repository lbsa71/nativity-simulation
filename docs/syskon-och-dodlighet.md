# Syskon, dödlighet och registerförändringar 2016–2024

Fortsättning i [Första barnet och bostadsmarknaden](forsta-barnet.md).

**Antalet tidigare barn hjälper oss att förutsäga syskon. De valda intervallvikterna ger ingen samlad förbättring. Dödligheten kommer betydligt närmare Sveriges utfall.** Alla 13 modeller förkastas i det gemensamma statistiska provet och missar de stränga precisionskraven.

![Ackumulerat fel i födda respektive döda](fel72.svg)

Den nya huvudmodellen ger nästan rätt antal födda 2016, bara åtta för få. Samtidigt räknar den 1 727 för många förstfödda och sammanlagt omkring 1 735 för få syskon. År 2024 räknar den 124 057 födda mot Sveriges 98 451. Det stora felet fanns delvis redan vid starten men doldes av att olika födelseordningar avvek åt olika håll.

## Syskon med samma antal förstfödda

Vi följde varje körnings simulerade antal förstfödda från modellen med uppdaterad dödlighet. Två extra motprov fick exakt dessa antal varje år och samma fördelning sinsemellan över moderns ålder. Inga observerade svenska förstfödslar efter 2015 matades in. Tabellen visar ackumulerat överskott under nio år. Positivt betyder att modellen ger för många barn.

| Modell | Första | Andra | Tredje | Fjärde och senare | Totalt |
|---|---:|---:|---:|---:|---:|
| Tidigare födelsemodell med ny dödlighet | 38 123 | 47 957 | 18 519 | 5 925 | 110 524 |
| Samma förstfödda, syskon efter ålder och tidigare barnantal | 38 123 | 31 510 | 10 603 | 2 400 | 82 635 |
| Samma förstfödda, även vikter för intervall | 38 123 | 30 880 | 11 948 | 3 971 | 84 921 |

Den första omläggningen minskar överskottet av andrabarn med cirka 34 %. Där ändras också hur historiska födelsetal används. **Skillnaden mellan de två sista raderna isolerar intervallmodellen bättre.** Med vikterna blir överskottet 630 mindre för andrabarn men 1 345 större för tredje och 1 571 större för senare barn. Det genomsnittliga absoluta årsfelet för andrabarn ökar från 3 554 till 3 564. Vi behåller därför lika intervallvikter som enkel jämförelse. Det är fortfarande möjligt att verkliga intervall har stor betydelse.

Den separata jämförelsen med samma femåriga basperiod och utan låsta förstfödslar pekar i samma riktning. Med enbart ålder överskattas andrabarn med 59 658. Med ålder och tidigare barnantal blir det 38 347. Med intervallvikter blir det 37 571. Överskottet av förstfödda är omkring 57 730 i alla tre fallen. När även första barnet modelleras per barnlös kvinna med oförändrade historiska frekvenser stiger överskottet till 69 415. Nya grupper av barnlösa verkar inte få barn i den takt som 2011–2015 års frekvenser förutsätter.

### Konstruktion och osäkerhet

- [HFD Sverige](https://www.humanfertility.org/Country/Country?cntr=SWE&lastUpdate=20250724) ger årskull, uppnådd ålder och ordning i SWEbirthsVVbo. SWEexposRRpac anger registerbaserade kvinnoår med 0, 1, 2, 3 och 4+ tidigare barn. Deras fördelning vid samma ålder får approximera decemberstocken. HFD ger inga individuellt kopplade födelsedatum här.
- Vi börjar 2004 i den längsta intervallgruppen. För 2005–2015 fördelas födslar inom varje kohort över möjliga grupper och barnantalen stäms av mot nästa års ingång. Antalet som inte ryms i historiken motsvarar 1,76 födslar totalt. HFD:s åldersuppdelning innehåller bråkdelar. I [parametertabellen](fit72.csv) upprepas denna kontrollsumma i missed för varje rad och ska läsas en gång.
- Vi skattar frekvenser på 2011–2015. Åldrar under 20 respektive över 44 poolas i två grupper, märkta 19 och 45. Yttersta åldrarna approximeras med 12 och 55. Varje år flyttar kvinnorna upp en ålder. En födsel flyttar kvinnan till nästa barnantal och från och med nästa kalenderår kan hon få barn igen. Gruppen 4+ stannar i 4+ och tiden sedan senaste barnet börjar om. Denna gruppmodell förenklar flerbörder och antar samma sammansättning efter migration och dödlighet inom åldern.
- I intervallprovet får 2–4 år mellan första och andra barnet tre gånger vikten för andra intervall. För senare barn gäller det 3–6 år. Det är hypoteser från [den tidigare rekonstruktionen](starthistorik.md). Här tillåts även intilliggande kalenderår. Vi skattar om basrisken med viktad exponering så att ett annat intervallmönster inte automatiskt tredubblar antalet födda. Exempelvis är 30-åringars skattade basrisk för andra barnet i modellen med vikter 11,41 % och 34,23 % i det prioriterade intervallet. Utan vikter är den 22,56 %.
- För de åldrar som 2015 var 20–35 år jämför vi även andelarna 2024, då 29–44 år, med lika vikt per ålder. Huvudmodellens beräknade andel utan barn är 26,68 % mot 29,73 % i den tidigare HFD-kontrollen. Med ett barn blir det 18,81 % mot 18,45 %. Jämförelsen gäller simulerade grupper vid årets slut före nästa omräkning och HFD:s årsvisa exponering SWEexposRRpa. De mäter delvis olika saker. Den rena åldersmodellen saknar sådana grupper.

## Dödlighet

Med samma syskonmodell prövade vi följande alternativ. Fel avser modell minus Sverige. Sista kolumnen är största absoluta årsfelet i procent.

| Antagande | Döda 2020, fel | Ackumulerat fel 2016–2024 | Största årsfel |
|---|---:|---:|---:|
| Föregående simulerade års risker | −349 | +47 748 | 14,39 % |
| Frysta risker från 2011–2015 | +1 433 | +63 947 | 15,92 % |
| Ålders- och könsspecifik trend | −7 126 | −11 967 | 7,26 % |
| Trend med krispåslag flyttat till 2018 | −7 925 | −7 009 | 8,08 % |
| Trend med krispåslag 2020 | +1 970 | −5 887 | 3,76 % |

Vi skattar dödlighet i ettårsåldrar per kön 2001–2005 och 2011–2015. Förändringen i varje femårsgrupp beräknas med samma senare åldersvikter båda perioderna. Spädbarn, 1–4 år och 95+ behandlas separat. Kvotens tionde rot blir årsändringen från mittåret 2013. Exempelvis blir förändringen för 80–84 år cirka −2,07 % per år för män och −1,46 % för kvinnor. Detta är extrapolering. Den tillfälliga höjningen med 10 % år 2020 kommer från [det tidigare krisprovet](sverige69.md). Den upphör 2021. Vi har inte skattat ett nytt påslag från testårets utfall.

Det genomsnittliga absoluta årsfelet för döda sjunker från 2 250 med enbart trenden till 1 872 med påslaget 2020. Vid felplacerat påslag 2018 blir det 3 017. År 2022 saknas fortfarande cirka 3 562 dödsfall i huvudmodellen. Slutfelet för döda är −0,71 %, men redan 2018 är det ackumulerade felet −1,43 %. Därför missas kravet på högst 1 % vid varje årsslut.

## Registerförändringar

[SCB:s kvalitetsdeklaration, avsnitt 5.4, sida 22](https://www.scb.se/contentassets/9299bfcd87ba4c828a8d46b4db49d67a/be0101_-kd_2025.pdf#page=22) särredovisar händelser för tidigare år som påverkar den registrerade folkmängden samt rättningar. Den [publicerade justeringsposten](scb_adjustments72.csv) stämmer exakt med vår oberoende summering av [differenser per kön och ålder](residuals72.csv) samtliga nio år.

| Bidrag 2016–2024 | Personer |
|---|---:|
| Födda | +683 |
| Döda | −1 749 |
| Invandring | +35 710 |
| Utvandring | −5 050 |
| Rättningar | −600 |
| **Summa** | **+28 994** |

Den största årliga justeringsposten är +8 379 år 2021. År 2024 är den −928. Orsakerna finns på riksnivå och fördelas inte på enskilda åldersgrupper. Inga justeringsposter förs tillbaka till simuleringen.

Huvudmodellens överskott från födda och döda blir 112 491 − (−5 887) = 118 378. Givet samma migrationsflöden är skillnaden mot den registrerade folkmängden 118 378 − 28 994 = **89 384 personer**. [Årsbalansen](ledger72.csv) visar båda felen. Detta förklarar varför bättre dödlighet kan ge ett större befolkningsfel när födelsemodellen fortfarande överskattar antalet barn.

## Samma mål som tidigare

Största absoluta fel under perioden för medelbanan. De matchade förstfödslarna är ett efterhandsprov. De ersätter inte huvudmodellen.

| Mått | Gräns | Tidigare huvudmodell | Ny huvudmodell | Matchade förstfödda, lika intervallvikter |
|---|---:|---:|---:|---:|
| Födda, år | 2 % | 19,25 % | 26,01 % | 18,60 % |
| Födda, ackumulerat netto | 1 % | 11,07 % | 11,32 % | 8,32 % |
| Födda, ackumulerat absolut | 1,5 % | 11,26 % | 11,32 % | 8,73 % |
| Döda, år | 2 % | 14,40 % | 3,76 % | 3,77 % |
| Döda, ackumulerat netto | 1 % | 5,74 % | 1,43 % | 1,44 % |
| Döda, ackumulerat absolut | 1,5 % | 5,82 % | 2,05 % | 2,06 % |
| Folkmängd | 0,25 % | 0,313 % | 0,844 % | 0,563 % |
| Ålderspyramid, procentenheter | 0,25 | 0,989 | 0,975 | 0,761 |

[Metoden för hela simulerade förlopp](slump-och-precision.md) är oförändrad. Per modell används 200 pilotbanor, 1 000 jämförelser och 200 syntetiska kontroller. Sammanlagt 18 200 utvärderade banor. Ingen av de 13 000 jämförelsebanorna klarade alla praktiska krav. I det gemensamma rangprovet var noll av tusen minst lika avvikande som Sverige i varje variant. Det ger p = 1/1 001 ≈ 0,001, även med bredare störningar. Huvudmodellen förkastade 6 av 200 syntetiska kontroller. Perioden har granskats tidigare. Provet kan upptäcka modellfel men ger ingen oberoende bekräftelse av orsaker.

**Nästa prioritet är inträdet i föräldraskap.** Pröva om förändringar i åldersspecifik övergång 0→1 före 2016 går att extrapolera till nya grupper. Följ både antalet barnlösa och tiden till första barnet. Använd samma förstfödslar när syskonregler jämförs och pröva deras tidsmönster mot oberoende intervalluppgifter. Behåll de stränga gränserna.

## Reproduktion och spårbarhet

[Specks](../specs/SPEC-072.md) · [Metodbeslut](../adrs/ADR-046.md) · [Körning](../nativity/controls_panel.py) · [Statistiska prov](ranks72.csv) · [Årsintervall](bands72.csv) · [Gränser](accuracy72.csv) · [Årsfel](annual72.csv)

Kör med Python 3.12.10 och det lokala HFD-arkivet till en ny katalog.

```powershell
python -m nativity.controls_panel "$env:USERPROFILE/Downloads/SWE (1).zip" outputs/replik72 --workers 10
```

- benefit_now_counts återger den gamla huvudmodellen exakt. mortality_only byter bara dödlighetsregel. De använder föregående simulerade födelsetal, trend och den tidigare impulsen 2022.
- age, parity, joint och conditional använder i ordning ålder, tidigare barnantal för syskon, intervallvikter och slutligen även första barn per barnlös kvinna. Alla använder ny dödlighet med kris 2020. Här hålls födelseriskerna från 2011–2015 fasta utan födelsetrend eller påslag 2022. Jämförelsen med den tidigare huvudmodellen innehåller därför flera förändringar.
- spacing_only, level, trend och placebo använder samma syskonregler som joint och varierar dödligheten. blocks prövar de tidigare parvisa treårsblocken av prognosfel från 1971–2015 som bredare störningar ovanpå joint. De kan dubbelräkna variation och är inte särskilt skattade för den nya modellen.
- paired_flat och paired_gap håller förstfödslar från mortality_only fasta. Den simulerade totalsumman fördelas efter referensbanans kvinnor och den nya åldersprofilen med största rest. Båda använder samma åldersfördelning sinsemellan. Övriga nya banor använder gemensamma frön per index och separat slump för förstfödda, syskon och övrig befolkning.
- HFD, Max Planck Institute for Demographic Research och Vienna Institute of Demography, Sverigeversion 24 juli 2025, registerkälla SCB. Ålders- och barnantalsuppgifter har bearbetats enligt [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Råarkivet stannar lokalt. SCB:s publicerade justeringar läses först efter simulering och poängsättning.
