# Livslopp och familjebildning

[Flödet](flodesmodell.md) · [Forskningsplan](forskningsplan.md) · [Familjer](../specs/SPEC-040.md) · [Visning](../specs/SPEC-041.md) · [Beslut](../adrs/ADR-016.md)

## Följ ett liv

Kör från projektroten i PowerShell med Python 3.12. Exemplet använder [familjeliv.json](../examples/familjeliv.json).

```powershell
python -m nativity.flow --config examples/familjeliv.json --explore outputs/Livslopp.html --output outputs/familjeliv.json
Invoke-Item outputs/Livslopp.html
```

Dra tidsreglaget eller spela från början. Vid slutet startar uppspelningen om. Sök på ID eller påhittat namn, välj ortstyp, födelseår eller en händelse. Klicka på en anhörig för att följa den personen. Ett årtal i historiken tar dig till första sparade läget efter händelsen. Visa alla tar också med försök och graviditeter. Personer som lämnat populationen går att söka upp via Avlidna eller utvandrade. Namn och porträtt är illustrationer. ID är identiteten.

I exemplet kan du söka på **#2** och följa skilsmässan 2046, det nya paret 2048 och omgiftet 2051. Följ barnens länkar och titta på hushållets utgifter vid olika tidpunkter. Hushållets ekonomi avser det senaste beräknade steget, personens sparkapital avser stegets slut. Gemensamma belopp visas hos båda vuxna. Lägg aldrig ihop dem två gånger. Beloppen avrundas till kronor för visning. En tom budget betyder att uppgiften saknas.

De 35 åren 2024–2058 ger ett slutläge vid ingången till 2059. Avstämning för exempeldata är 300 + 495 födda + 103 invandrade − 25 döda − 89 utvandrade = 784 invånare. Av 163 separationer var 87 skilsmässor och 76 samboseparationer. Totalt 134 barnhändelser registrerades vid separation. Samma barn kan uppleva mer än en sådan. Åtta barn föddes när modern saknade partner. Inget barn föddes via de tre solobehandlingarna. Dessa två mått svarar på olika frågor.

## Vad behöver köras om?

- Ändra scenario, frö, tidssteg eller mekanism genom att göra en ny körning. Detaljvyn kan öppnas hur många gånger som helst utan Python, server eller nätverk.
- `--ticks 4` beräknar kvartal. `--stride 1` sparar varje steg. Utelämna stride för årsvisa lägen. Start och slut sparas alltid. Händelser indexeras även mellan lägena. Ett årtal anger stegets kalenderår. Budgeten beräknas före födslar och eventuella sena separationer.
- `--output` sparar sammanställningen. `--history` kan dessutom spara fullständiga personrader och modellens händelser för analys. `--explore` använder en valfri observatör i [flow.py](../nativity/flow.py), [ett kompakt arkiv](../nativity/explore.py) och [en HTML-mall](../nativity/viewer.html). Inga externa anrop. Undvik att lägga verkliga personuppgifter i filen.
- Exemplet blir ungefär 1,8 MB. Kostnaden växer med antalet sparade personlägen och händelser. För riksskala bör körningen i stället skriva till ett lokalt index på person och tid, exempelvis SQLite. Börja med urval och läs endast vald historik. Ett API för flera användare eller styrning under pågående körning är ett separat steg. Behåll batchkörningen som reproducerbar referens.

## Vad familjemodellen antar

Utelämna `family` eller sätt det till null för tidigare dynamik. Ett tomt objekt aktiverar [standardantagandena](../nativity/flow_people.py). Visa använda värden under Om körningen. Alla nya styrkor och sannolikheter är experimentella. Testerna godkänner inga empiriska val.

| Inställning | Antagande och begränsning |
| --- | --- |
| marry 0,15, divorce 0,03, rates.split 0,06 | Sambo först. Årlig basrisk för giftermål i befintliga par, skilsmässa respektive samboseparation. Lokal signal påverkar upplösning. Utträde genom död eller utvandring räknas separat. Ingen ny match samma steg som separation. |
| risk_match 0,20, risk_readiness 0,06 | Erfarenhet av egen separation, föräldrarnas separation under uppväxt och lokal andel 18–49-åringar som någon gång separerat vägs 35/35/30. Den högsta risken i paret dämpar matchning, den egna dämpar beredskap. Det är en proxy för upplevd risk. |
| shared_child 0,08 | Möjlig extra beredskap om någon redan har barn och paret saknar gemensamt barn. Barnets registrerade föräldrar följer med vid ombildning. Första gemensamma förlossningen kan inträffa även efter uppbrott. |
| solo 0,012 | Årlig basrisk för behandlingsstart utan partner vid 25–42 års ålder från andra kvartalet 2016, viktad med individuell drivkraft, längtan och motvilja. Högst en cykel per steg. 1 är ett särskilt stresstest som tvingar start när övriga villkor uppfylls. |
| ivf_share 0,48, ivf_success 0,20, iui_success 0,16 | Väg vid start och sannolikhet för modellerad graviditet per start. Frysbehandling, väntetid och faktisk vårdtillgång saknas. Ingen far tillskrivs vid donation. Senare relation ändrar inte ursprunget. Förlust, avbrytande, tvillingar, utträde och pågående graviditet följs som i övriga modellen. |
| shared_care 0,50, maintenance 1 700 kr/mån | En stabil dragning per barn används när föräldrar bor isär. Vid växelvis boende behövs utrymme i båda hemmen, konsumtionen delas. Annars betalar det andra hemmet ett schablonunderhåll per barn. Huvudhemmet följer i första hand modern. Barnbidrag och flerbarnstillägg beräknas en gång där och fördelas efter boendeandel. Inga juridiska anspråk modelleras. |

Hushållens återstående belopp påverkar sparandet och den ekonomiska pressen i nästa beslut. Modellen fördelar inga bostadstillgångar eller skulder genom bodelning. Den beskriver inte heller alla familjeformer. Startpersonerna har inga rekonstruerade tidigare relationer eller barn. Ett nytt par med tidigare barn betyder därför inte säkert att barnet bor hos paret.

## Separat stresstest

```powershell
$scenario = Get-Content examples/familjeliv.json -Raw | ConvertFrom-Json
$scenario.family = @{solo=1}
$scenario.years = 5
$scenario | ConvertTo-Json | Set-Content -Encoding utf8 outputs/solo.json
python -m nativity.flow --config outputs/solo.json --stride 1 --explore outputs/Soloprov.html --output outputs/soloprov-resultat.json | Out-Null
(Get-Content -Raw outputs/soloprov-resultat.json | ConvertFrom-Json).totals | Select-Object born, iui_starts, ivf_starts, iui_born, ivf_born, unpartnered_born | Format-List
Invoke-Item outputs/Soloprov.html
```

Under fem år gav 185 inseminationsstarter och 186 IVF-starter 27 respektive 32 födda barn. Totalt föddes 148 barn, varav 36 när modern saknade partner. Välj Fått barn via solobehandling, följ barnet och undersök familjebanden. Stresstestet prövar bokföringen och är avsiktligt extremt.

## Sju jämförelser

Med 300 startpersoner, 15 år, kvartalssteg och tio frön per fall blev medelvärdena följande. Sista kolumnen visar minsta och största skillnad i födda mot samma frö med familjemodellen på.

| Fall | Födda | Första barn | Skilsmässor | Samboseparationer | Födda via solobehandling | Skillnad i födda |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Grundfall | 287,4 | 140,8 | 23,3 | 41,7 | 0,4 | 0 |
| Ingen solobehandling | 288,1 | 141,0 | 23,3 | 43,1 | 0 | −2 till +9 |
| Inga separationer | 309,6 | 144,8 | 0 | 0 | 0,2 | +3 till +46 |
| Ingen extra beredskap för gemensamt barn | 289,8 | 140,0 | 23,3 | 41,4 | 0,6 | −12 till +16 |
| Ingen dämpning av upplevd separationsrisk | 289,6 | 140,6 | 22,8 | 44,0 | 0,7 | −27 till +18 |
| Alla barn i ett hem efter uppbrott | 289,4 | 140,2 | 23,2 | 41,8 | 0,4 | −1 till +13 |
| Alla delar boende efter uppbrott | 287,0 | 140,8 | 23,3 | 41,7 | 0,4 | −4 till 0 |

Utan separationer ökade födda i alla tio jämförelser. Av ökningen på 22,2 var 4,0 första barn och 18,2 syskon enligt modellens definition. Dödsfall och utvandring kan fortfarande upplösa par. Behandlingarna gav bara fyra barn totalt i grundfallen. Födda via behandling kan inte räknas som ett lika stort nettotillskott. Ändrade livsförlopp påverkar nya partnerskap, andra födslar och vilka individer som får senare slumptal. Intervallen är observerad variation mellan tio frön, inga konfidensintervall. Korta uppföljningar visar inte slutlig kohortfertilitet.

Kör följande Python från projektroten för att återskapa tabellen.

```python
from nativity.flow import run,Config
from statistics import mean
cases={"family":{},"no_solo":{"solo":0},"no_split":{"divorce":0},"no_joint":{"shared_child":0},"no_risk":{"risk_match":0,"risk_readiness":0},"primary":{"shared_care":0},"shared":{"shared_care":1}}
for name,family in cases.items():
 rows=[]
 for seed in range(71,81):
    cfg=Config(population=300,years=15,ticks=4,seed=seed,family=family,rates={"split":0} if name=="no_split" else {})
    r=run(cfg)
    t=r["totals"]
    assert t["separations"]==t["divorces"]+t["cohab_splits"]
    assert t["born"]==sum(t[k+"_born"] for k in ("planned","default","ivf","iui"))
    rows.append([t[k] for k in ("born","first","divorces","cohab_splits","children_separated","blended_matches","first_shared_deliveries","unpartnered_born")]+[t["iui_starts"]+t["ivf_starts"],t["ivf_born"]+t["iui_born"]])
 if name=="family": base=rows
 delta=[a[0]-b[0] for a,b in zip(rows,base)]
 print(name,[mean(col) for col in zip(*rows)],min(delta),max(delta),flush=True)
```

## Oberoende prövning återstår

Jämför äktenskap och skilsmässor per gift par och varaktighet med [SCB](https://www.scb.se/hitta-statistik/sverige-i-siffror/manniskorna-i-sverige/skilsmassor-i-sverige/). Jämför barn som upplever föräldraseparation med [SCB:s barn- och familjestatistik](https://www.scb.se/hitta-statistik/statistik-efter-amne/befolkning-och-levnadsforhallanden/levnadsforhallanden/barn-och-familjestatistik/pong/statistiknyhet/barn--och-familjestatistik-20242/) efter harmonisering av ålder, boende, riskpopulation och upprepade händelser. Jämför solobehandlingar per väg med [Q-IVF, figur 33](https://www.medscinet.com/qivf/uploads/hemsida/%C3%85rsrapport%202026%20Final.pdf#page=37). Håll behandlingsstarter, unika patienter och levande födda isär. Kalibrera först när ingående familjer och åldersstruktur finns och spara senare år för prövning.
