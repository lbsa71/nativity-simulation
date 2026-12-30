# När en graviditet dröjer

**Pausen och vägen tillbaka till nya försök har störst betydelse för andra barnet i det här provet.** Om båda mekanismerna är på minskar andelen som får nästa barn inom åtta år från 56,55 till 50,59 % för ettbarnsmödrar och från 32,43 till 29,02 % för tvåbarnsmödrar. Utfallet för tredje barnet är betydligt osäkrare. Vi hittar ingen tydlig extra förstärkning när pausen kombineras med högre separationsrisk.

Resultaten gäller antagna reaktioner på ett års utebliven graviditet. Modellen får fler att vänta länge, men återger fortfarande inte Sveriges nedgång. För andra barnet ökar avvikelsen från svenska data. Vi behåller därför reaktionerna som valbara försök. [Arv och parkombinationer över 100 generationer](arv-och-avstand.md) prövas separat.

## Hur många får nästa barn?

Förstfödslarna styrs direkt efter år och ålder. Vi följer alla som efter en förlossning 2012–2016 hade ett eller två barn. En första tvillingfödsel ger inträde vid två. Även de som aldrig börjar försöka och de som lämnar simuleringen finns med i nämnaren. Vi mäter nästa förlossning.

| Svar på väntan | 1→2 inom 3 år | 1→2 inom 8 år | 2→3 inom 3 år | 2→3 inom 8 år |
|---|---:|---:|---:|---:|
| Parprofil utan reaktion | 16,98 % | 56,55 % | 9,93 % | 32,43 % |
| Bara paus | 15,70 % | 50,52 % | 9,59 % | 29,99 % |
| Bara fördubblad separationsintensitet | 16,88 % | 55,77 % | 11,33 % | 31,56 % |
| Paus och fördubblad intensitet | 15,93 % | 50,59 % | 10,47 % | 29,02 % |
| Halverad intensitet utan paus | 16,77 % | 56,71 % | 10,18 % | 32,94 % |
| Samma spridning på individer, utan reaktion | 17,00 % | 55,55 % | 11,16 % | 34,26 % |
| Samma spridning på individer, båda reaktionerna | 17,14 % | 51,29 % | 9,51 % | 27,20 % |

[Hela förloppet från födsel till försök, graviditet och nästa födsel](stages68.csv). I parprofilen med båda reaktionerna blir utfallet 1 553 av 3 070 respektive 413 av 1 423. Utan reaktion är det 1 739 av 3 075 och 493 av 1 520. Vilka som ens når två barn påverkas av vad som hände efter det första.

### Förstärker mekanismerna varandra?

Skillnad efter åtta år i procentenheter mot motsvarande variant utan reaktion. ± anger två standardfel från simuleringen. Vi räknar om andelarna med samma frö utelämnat i varje variant i tur och ordning, före avrundning. Osäkerhet om beteenden, modell och data tillkommer.

| Ändring | 1→2 | 2→3 |
|---|---:|---:|
| Bara paus | −6,03 ± 2,17 | −2,44 ± 3,82 |
| Bara fördubblad separationsintensitet | −0,78 ± 1,88 | −0,88 ± 2,95 |
| Båda | −5,97 ± 1,86 | −3,41 ± 3,25 |
| Samspel utöver summan av enskilda effekter | +0,85 ± 2,45 | −0,09 ± 3,92 |
| Halverad intensitet | +0,16 ± 1,95 | +0,51 ± 3,15 |
| Båda, med all variation på individer | −4,26 ± 2,56 | −7,06 ± 3,26 |

Om separationsintensiteten höjs när pausen redan är införd ändras 1→2 med +0,07 ± 2,08 och 2→3 med −0,97 ± 2,69. Skillnaderna ryms i simuleringens osäkerhet. Efter tre år är effekterna av båda tillsammans −1,05 ± 2,29 och +0,54 ± 2,78. Tiden för första försöksstart, ett års aktiva försök och en efterföljande graviditet gör att många ännu inte har hunnit påverkas.

## Vad händer under väntan?

I den direkt styrda befolkningen 2012–2024 räknar vi alla omprövningar, även bland dem som var föräldrar redan 2012. Samma par kan ompröva flera gånger. Följande gäller båda reaktionerna tillsammans.

| Tidigare barn | Omprövningar | Pauser | Observerade omstarter i samma par | Separationer under reaktionstid |
|---|---:|---:|---:|---:|
| Ett | 4 949 | 2 459 | 1 308 | 253 på 17 167 parkvartal |
| Två | 2 660 | 1 361 | 499 | 126 på 9 540 parkvartal |

Vid ett barn följs 53 % av pauserna av en observerad omstart och vid två barn 37 %. En utebliven registrerad omstart kan bero på kort återstående observationstid, oplanerad graviditet, separation eller att villkoren för ett nytt försök aldrig uppfylls. Vi kan inte räkna alla dessa par som personer som slutat vilja ha barn.

Bland ettbarnsmödrarna i födelsekohorterna stiger andelen med minst två försöksstarter inom åtta år från 9,95 till 20,81 % medan andelen med en ny graviditet sjunker från 67,41 till 60,98 %. **Fler starter kan alltså betyda fler avbrott.** Andelen som separerat före nästa förlossning eller uppföljningens slut stiger från 15,19 till 17,56 % vid ett barn och från 15,99 till 16,65 % vid två. En senare födsel ger också mer tid att observera en separation.

[Händelser och exponering](reviews68.csv). Wait_exposed mäter parkvartal vid separationsbeslut under året efter en omprövning. Wait_split är separationer under dessa kvartal. Prior 3 inkluderar högre barnantal. Control har ingen mätning av omprövningar.

## Stämmer detta bättre med svenska födslar?

Vi viktar de fria förloppen till faktiskt antal förstfödda per år och ålder. I varianten med båda reaktionerna lånar 6 506 av 619 074 förstfödda förlopp från närliggande ålder. Här räknas barn efter ordningsnummer, inklusive flerbörder. MAE är genomsnittlig absolut årsavvikelse i antal barn 2020–2024.

| Variant | Ändring andra barn 2016–2024 | Ändring tredje barn | MAE andra | MAE tredje |
|---|---:|---:|---:|---:|
| Sverige | −5 870 | −3 758 | — | — |
| Parprofil utan reaktion | +1 986 | +616 | 4 307 | 1 612 |
| Bara paus | −2 245 | +2 729 | 7 476 | 2 668 |
| Bara högre separationsintensitet | +5 267 | +1 133 | 4 579 | 1 102 |
| Båda | +1 620 | +526 | 7 232 | 2 458 |

Med båda reaktionerna ger jämförelse mellan treårsmedel 2016–2018 och 2022–2024 också ökning, +400 och +1 967. Vid direkt styrda förstfödslar blir ändringen 2016–2024 i stället −237 och −4 267. Omstart 2020 ger från 2021 till 2024 +13 306 och −3 427 mot Sveriges −5 763 och −3 392. Att tredjebarnen ibland hamnar nära räcker inte för att välja modellen.

År 2024 sjunker antalet andra barn per 1 000 kvinnoår med ett tidigare barn från 87,2 till 74,3 i den direkt styrda modellen. Sverige ligger på 121,2. Vid två tidigare barn sjunker frekvensen från 34,6 till 24,6 mot svenska 23,6. Exponeringen med ett barn ligger 29,6 % för högt och med två barn 36,1 % för lågt. Nästa prövning bör skilja tid till första försöket efter födseln från väntan efter avbrott. Båda behöver mätas även bland dem som aldrig får nästa barn.

Samtliga 5 952 årsbalanser slöt och förstfödslarna höll sina kvoter utan åldersbyten i de direkt styrda körningarna. Tre kontroller återgav 2 232 årsresultat, 720 uppföljningsrader och 36 073 kohortrader från föregående prov exakt. Vi räknade även om de parvisa skillnaderna och deras standardfel separat.

## Hur väntan påverkar paret

[Försöksklockan](../nativity/waiting_response.py) räknar bara den tid då paret aktivt försöker utan att bli gravida. En försöksstart mitt i ett kvartal bidrar med återstoden av kvartalet. Tiden före första försöket och tiden i paus eller graviditet bidrar inte. Om ett försök pågår vid simuleringens start räknas tiden därifrån. Tidigare försökstid är okänd.

Vid första tidsgränsen efter varje helt aktivt år utan graviditet ser paret över beslutet. Högst ett kvartals fördröjning tillkommer här. Överskjutande aktiv tid följer med till nästa år. Två mekanismer kan slås på var för sig i [händelseflödet](../nativity/flow_events.py).

- **Fortsätta försöka.** Med sannolikhet 0,5 tar paret en paus på minst sex månader. Båda slutar försöka. Möjligheten till oplanerad graviditet finns kvar. Efter pausen behöver paret på nytt uppfylla de vanliga villkoren, inklusive bådas beredskap och en ny försöksstart. Den långsiktiga barnönskan ändras inte direkt.
- **Relationen.** Efter varje omprövning ändrar vi intensiteten för separation eller skilsmässa under ett år, även om paret tar paus. Vi prövar faktor 2 för påfrestning och 0,5 för sammanhållning. För en årsrisk p och faktor f blir risken 1−(1−p)ᶠ. Detta är ett tillfälligt tillstånd för relationen. Vi har ingen separat mätning av känslor eller relationskvalitet.

Graviditet avbryter båda mekanismerna direkt, även om graviditeten senare slutar i missfall. Vid separation nollställs väntan och pausen. En återförening återger paret dess biologiska profil men ingen gammal väntetid. Pausbeslutet använder en egen slumptalsföljd. Övriga händelser kan ändå utvecklas olika när besluten skiljer sig.

För att aktivera båda mekanismerna anges `"waiting_response": {"pause": 0.5, "split": 2}` i konfigurationen. Utan denna inställning är mekanismerna avstängda. Alla storlekar är valda för att pröva känslighet. Vi har ingen skattning av hur vanligt varje svar är bland svenska par.

## Metod, källor och reproduktion

Åtta varianter med 24 gemensamma frön 701–724 och 5 000 personer per start. Varje variant körs med direkt styrda och fritt uppkomna förstfödslar från 2012 samt fri omstart 2020. Fyra tidssteg per år, kontinuerliga händelsetider, given migration, viktad [starthistorik](starthistorik.md) och samma sex månaders minsta syskonväntan som i [föregående prov](partnerbyte.md).

Control saknar extra fertilitetsvariation. Pair är det tidigare parscenariot med individuella och gemensamma vikter på 0,20 vardera. Pause, strain, both och support ändrar svar på väntan inom pair. Matched lägger samma totala variation på individerna. Matched_both lägger båda reaktionerna till matched. I [årsresultaten](paths68.csv), [förändringar och fel](contrasts68.csv) och [frekvenserna](rates68.csv) avser original alltid control och rebuilt respektive variant. I [parvisa jämförelser](effects68.csv) framgår den specifika jämförelsegruppen av reference.

Svenska utfall från [Eurostat](eurostat61.csv) och [HFD. Human Fertility Database](https://www.humanfertility.org/Country/Country?cntr=SWE&lastUpdate=20250724), Max Planck Institute for Demographic Research (Germany) and Vienna Institute of Demography (Austria), Sverigeversion 24 juli 2025, hämtad 29 december 2026. Registerkälla SCB. HFD:s exponeringar och frekvenser har vägts samman enligt [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Det är tidigare granskade serier. Ingen parameter anpassades i försöket.

Med Python 3.12 och den lokala HFD-banken körs följande till en ny katalog.

```powershell
$archive = "$env:USERPROFILE/Downloads/SWE (1).zip"
python -m nativity.waiting_panel outputs/hfd64/derived outputs/replik68 --workers 16
python -m nativity.waiting_report outputs/replik68 $archive
python -m nativity.inheritance outputs/replik68
```

[Specks](../specs/SPEC-068.md) · [Metodbeslut](../adrs/ADR-042.md) · [Körning](../nativity/waiting_panel.py) · [Utvärdering](../nativity/waiting_report.py) · [Separat vektorprov](arv-och-avstand.md)
