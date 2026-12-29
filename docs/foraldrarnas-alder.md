# Hur gammal vill jag vara när barnet är tonåring?

[Genomfört åldersprov](aldersprov.md) och [jämförelse med observerade ålderskurvor](tidsforskjutning.md). Hypoteserna nedan avser utgångsläget före provet. De nya reglerna är valbara scenarier.

[Återhämtning efter 30](alder-och-aterhamtning.md) · [Tidigare svenska ESS-prov](ess-barnfrihet.md) · [Forskningsplan](forskningsplan.md)

En person kan vilja ha barn och ändå vilja avstå från att börja om med småbarn vid en viss ålder. Ett par kan också tidigarelägga ett försök av exakt samma skäl. Pröva båda riktningarna. Den som är redo nu kan vara den som först vill sluta försöka om några år.

## Vad svenskar svarar

Egen beräkning på 3 466 svenska intervjuer från European Social Survey. Slumpmässigt skilda frågeversioner gäller en kvinna eller en man. Könet i tabellen avser personen frågan handlar om. [Fråga D28 i ESS9](https://www.europeansocialsurvey.org/sites/default/files/2023-06/ESS9_source_questionnaires.pdf#page=38) gäller när det i allmänhet anses för sent att överväga att få barn, även ett första. Svaret kan avspegla såväl biologiska föreställningar som sociala förväntningar. Det mäter ingen enskild persons beslut.

| Omgång | Frågan gäller | Idealålder för att bli förälder | För gammal efter, medelålder | Aldrig för gammal | Angav ålder / giltiga svar på övre gränsen |
|---|---|---:|---:|---:|---:|
| 2006/07 | Kvinna | 25,7 | 42,5 | 4,7 % | 862 / 901 |
| 2006/07 | Man | 27,1 | 47,8 | 3,8 % | 890 / 927 |
| 2018/19 | Kvinna | 26,8 | 44,1 | 7,4 % | 688 / 732 |
| 2018/19 | Man | 28,3 | 49,0 | 3,4 % | 695 / 720 |

Avståndet mellan de uppgivna övre gränserna var ungefär fem år i båda omgångarna. Även idealåldern för att bli förälder steg. Det är upprepade tvärsnitt, inga observerade förskjutningar hos samma personer. Att sätta en individuell stoppregel vid dessa genomsnitt skulle förväxla svar om andra med egna avsikter.

## Pensionen som motprov

Bland dem som angav både ideal pensionsålder och en övre åldersgräns var det genomsnittliga avståndet för kvinnor 19,6 respektive 19,7 år och för män 15,6 respektive 15,6 år. Det ligger nära åldern för ett barns övergång till vuxenlivet respektive tonåren. Detta är skillnader mellan två allmänna åldersbedömningar. Vi vet varken om barnet skulle födas precis vid gränsen eller om den svarande tänkte på pensionen.

Om pensionen bestämmer gränsen borde de som anger ett extra år i ideal pensionsålder också ange en senare gräns för barn. Vi skattade den enkla viktade lutningen inom varje frågeversion och omgång.

| Frågan gäller | 2006/07, år per år (ungefärligt 95 % intervall) | 2018/19 |
|---|---:|---:|
| Kvinna | +0,13 (−0,01 till +0,28), n=751 | +0,10 (−0,06 till +0,25), n=615 |
| Man | +0,21 (+0,07 till +0,35), n=789 | −0,18 (−0,60 till +0,25), n=639 |

Tre av fyra intervall innefattar noll. Det ger svagt stöd för en gemensam pensionsregel. Själva mekanismen behöver en mer direkt fråga om förväntad egen och partners pension, ork, ekonomi och tid med barnen. Pension kan också frigöra tid. Undvik att räkna samma föreställning både via en allmän åldersnorm och som ett separat påslag för pension.

## Vilka beslut behöver modellen skilja på?

1. **Förmåga.** I [nuvarande parmodell](../nativity/flow_events.py) beror befruktning på kvinnans ålder och nya försök har en fast åldersgräns. Missfallsrisken är konstant. Det finns ingen individuell menopaus eller biologisk partnereffekt. Skilj minskande chans att bli gravid, graviditetsförlust och upphörd ägglossning. [1177 om fertilitet](https://www.1177.se/barn--gravid/graviditet/om-graviditeten/om-du-vill-bli-gravid/) och [klimakteriet](https://www.1177.se/liv--halsa/sa-fungerar-kroppen/klimakteriet/) skiljer åldersrelaterade förändringar från sista mensen. Simulerade personer bör bara känna sin egen uppskattning av tiden som återstår.
2. **Tidspress.** Senare föräldraskap bland vänner kan både göra det lättare att vänta och göra det socialt lättare att försöka sent. Pröva en tidigareläggning när den upplevda tiden börjar ta slut och ett senare beslut att avstå. Följ önskan, försök och födsel separat, även efter uppehåll. Dagens plan om att sluta bedöms huvudsakligen en gång per barnantal.
3. **Framtida familjeliv.** Räkna för var och en på ålder när ett möjligt barn blir 13, 16, 19 och 25, inklusive tid till födsel. Vid 38 och 48 års ålder vid födseln blir föräldrarna 54 och 64 när barnet är 16. Ett syskon tre år senare innebär 57 och 67. Samma par kan alltså bedöma nästa barn annorlunda. Jämför ändrad ork, försörjningsansvar och mer tillgänglig tid. [Arbetsmodellen](../nativity/flow_people.py) har i dag ett förenklat antagande vid 67 år.
4. **Vilken partner som är äldre.** Nya par har i dag högst tolv års åldersskillnad, med en annan gräns vid svensk initiering. Undersök riktningen på åldersskillnaden, åldern vid parbildning, tidigare barn och ombildning. [Compans, Trimarchi och Beaujouan](https://doi.org/10.1553/p-nk6a-fj74) finner svaga samband i tidigt bildade första relationer och regional variation vid senare parbildning. I norra Europa var förstabarn vanligare för kvinnor med jämnårig eller yngre partner i senare bildade första relationer. [Svenska 1800-talsdata](https://www.demographic-research.org/articles/volume/41/37/) är ett historiskt jämförelsefall. Inget av resultaten ger ett generellt straff per års skillnad.

**Prövning.** Jämför en modell med enbart åldersberoende biologi med tillägg för upplevd tidsbrist, social norm och förväntat familjeliv, var för sig och tillsammans. Tillåt noll eller motsatt effekt av pension. Håll partneråldrar och ålder vid parbildning isär. Åldersskillnaden är redan bestämd när båda åldrarna är givna, så skatta inte tre oberoende linjära effekter. Pröva först om en modell med båda åldrarna räcker, sedan om samspelet förbättrar förutsägelser för nya kullar. Jämför 0→1, 1→2 och 2→3 separat. Inga nya parametrar är godkända eller aktiverade.

## Reproduktion

[ESS3](https://doi.org/10.21338/ess3e03_7), [ESS9](https://doi.org/10.21338/ess9e03_3) och [Timing of life](https://ess.sikt.no/en/theme/321b06ad-1b98-4b7d-93ad-ca8a24e8788a/da7af630-86e5-47ce-94d3-6ea3b169ed8e/). Samma frågeversioner och vikter som i [tidigare analys](ess-barnfrihet.md). Positiva ålderssvar används för medelvärden. Noll på TOCHLD betyder aldrig för gammal. Specialkoder för pension exkluderas. Intervall med robusta HC1-standardfel och fasta vikter, utan full urvalsdesign eller justering för flera jämförelser. Ingen individdata publiceras.

```python
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import numpy as np
import pandas as pd

def read(name, cols):
    with ZipFile(Path.home() / "Downloads" / name) as archive:
        raw = archive.read(next(n for n in archive.namelist() if n.endswith(".dta")))
    return pd.read_stata(BytesIO(raw), columns=cols.split(), convert_categoricals=False)

key = "cntry essround idno anvcld pspwght "
a = read("ESS Theme - Timing of life.zip", key + "iagpnt tochld iagrtr")
b = read("ESS3e03_7-ESS9e03_3-subset.zip", key + "icsbfm admge")
d = a.query("cntry=='SE'").merge(b.query("cntry=='SE'"), on=["essround", "idno"],
                                validate="one_to_one", suffixes=["", "_2"])
assert len(d) == 3466 and d.anvcld.fillna(-1).eq(d.anvcld_2.fillna(-1)).all()
assert np.allclose(d.pspwght, d.pspwght_2)
d["target"] = d.icsbfm.fillna(d.admge)
assert d.target.isin([1, 2]).all()

def weights(x):
    w = x.pspwght.to_numpy(dtype=float, copy=True)
    return w / w.sum()

def avg(x, key):
    return weights(x) @ x[key].to_numpy(dtype=float)

for (wave, target), x in d.groupby(["essround", "target"]):
    q = x[x.tochld > 0]
    ok = x.dropna(subset=["tochld"]).copy()
    ok["never"] = 100 * (ok.tochld == 0)
    j = q[q.iagrtr.between(1, 100)].copy()
    w = weights(j)
    u = j.iagrtr.to_numpy(dtype=float) - avg(j, "iagrtr")
    v = j.tochld.to_numpy(dtype=float) - avg(j, "tochld")
    slope = (w @ (u*v)) / (w @ (u*u))
    se = (sum((w*u*(v-slope*u))**2)*len(j)/(len(j)-2))**0.5 / (w @ (u*u))
    print(wave, target, len(q), len(ok), avg(x[x.iagpnt > 0], "iagpnt"),
          avg(q, "tochld"), avg(ok, "never"), len(j), avg(j, "iagrtr") - avg(j, "tochld"),
          slope, slope - 1.96*se, slope + 1.96*se)
```
