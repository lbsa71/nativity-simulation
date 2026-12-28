# Fryst uttag av svenska boendeutgifter

[CSV-uttaget](scb-housing-costs-2020-2024.csv) innehåller 324 celler, varav 15 saknar värde i källan. Tomt fält bevarar saknad uppgift eller undertryckt cell. Alla belopp och felmarginaler är årsbelopp i kronor. Tabellernas tusental kronor har multiplicerats med 1 000. `measure=households` är antal hushåll. `region` avser kommun i `rent`, publicerad regiongrupp i `regional` och riket (`00`) i övriga serier. `tenure=1,2,3,123` avser hyresrätt, bostadsrätt, äganderätt respektive samtliga i SCB-tabellen. Modellfilerna uppdateras uttryckligen vid källrevision. Tidigare uttag ska gå att återskapa från versionshistoriken.

## PxWeb API v2

Använd `https://statistikdatabasen.scb.se/api/v2/tables/{tabell}/data` med `lang=sv`, `outputFormat=json-stat2` och `valueCodes[DIMENSION]` för varje val. Koder i samma dimension separeras med kommatecken. Använd även 2024 som separat kontrollperiod. SCB-värdenas publicerade felmarginaler behålls på egna rader även där ett genomsnitt av de signerade felen skulle dölja avvikelser mellan celler.

| Serie | Tabellversion | Val i API-uttaget |
| --- | --- | --- |
| `rent` | 2026-10-02 | `Region=0180,1480,1280`, `AntalRum=2,3,4`, `Hyresuppg=Ah_lgh`, `ContentsCode=00000126,00000124`, `Tid=2020,2024`. [TAB4603](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__BO__BO0406__BO0406E/BO0406Tab03/) |
| `regional` | 2025-05-27 | `Region=00,0010,0020,0042`, `Upplatelseform=1,2,3`, `ContentsCode=0000061K,000000U5`, `Tid=2020,2024`. [TAB1176](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__HE__HE0202/HE0202T02N/) |
| `rooms` | 2025-05-27 | `Upplatelseform=1,2,3`, `Lagenhetstyp=2RK,3RK,4RK,5+RK,TOTALT`, `ContentsCode=0000061R,0000061P`, `Tid=2020,2024`. [TAB1177](https://statistikdatabasen2.scb.se/sv/table/TAB1177) |
| `components`, äganderätt | 2025-05-27 | `Utgifter=020,040,050,060,070`, `BakgrVar=-100,101-120,121-140,141-160,totalt`, `ContentsCode=000002BZ,000002C0`, `Tid=2020,2024`. [TAB4513](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__HE__HE0202/HE0202T14/) |
| `components`, bostadsrätt | 2025-05-27 | `Utgifter=110,140`, `BakgrVar=50-70,70-90,90-110,totalt`, `ContentsCode=000002VN,000002VM`, `Tid=2020,2024`. [TAB5130](https://www.statistikdatabasen.scb.se/pxweb/sv/ssd/START__HE__HE0202/HE0202T15/) |
| `family` | 2025-05-27 | `Upplatelseform=1,2,3,123`, `Hushallstyp=SBUB64,SBMB1,SBMB2,SBMB3+`, `ContentsCode=00000125,0000012A,0000012F`, `Tid=2024`. [TAB4608](https://statistikdatabasen2.scb.se/sv/table/TAB4608) |
