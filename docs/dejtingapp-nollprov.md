# Nollprov för dejtingappar och barnönskan

Den syntetiska startgruppen består av 2 048 singlar. Barnönskan och praktiskt stöd mäts före appstart. Starkare barnönskan ökar sannolikheten att använda appen i försöket. Studien håller isär två urval. I startgruppen påverkar tidigare barnönskan vem som börjar använda appen. Efter appstart påverkar appanvändning och stöd vilka som bildar par och vilka som är kvar tillsammans. En analys av bara kvarvarande par kan därför skapa samband även efter justering för tidigare barnönskan. I nollfallet är sannolikheten för barnönskan vid uppföljningen densamma för användare och icke-användare med samma värden före appstart. Barnönskan kan förändras mellan de två mättillfällena i båda grupperna. Parametrarna är valda för metodkontrollen. [SPEC-030](../specs/030-dating-app-null/specks.md) · [Försöksdesign](../specs/030-dating-app-null/spec.md) · [ADR-008](../adrs/ADR-008.md).

| Grupp vid uppföljning | Appanvändare | Icke-användare | Rå skillnad | Justerad för barnönskan före appstart | Justerad för barnönskan och stöd före appstart |
| --- | ---: | ---: | ---: | ---: | ---: |
| Hela singelgruppen vid start | 1 024 | 1 024 | +25,00 | 0,00 | 0,00 |
| Alla som bildade par, inklusive senare separerade | 640 | 384 | +23,33 | −1,67 | 0,00 |
| Par som fortfarande var tillsammans | 320 | 256 | +21,25 | −3,75 | 0,00 |

Skillnaderna är procentenheter för appanvändare minus icke-användare. Varje justerad jämförelse standardiseras till samma fördelning av egenskaper före appstart i hela startgruppen. I startgruppen räcker justering för tidigare barnönskan för att återge noll. I parurvalen återstår en skillnad eftersom urvalet påverkas av stöd. När även stöd ingår återger metoden **exakt noll** i alla tre grupper. Ett separat positivt kontrollfall lägger in en skillnad på **+6,25 procentenheter** i barnönskan för appanvändare, med samma urvalsregler. Metoden återger hela den skillnaden i alla tre grupper.

Resultatet verifierades med implementationen i Git-commit `2ea0f61`. Kör från repo-roten med Python 3.12.

```powershell
python -m nativity.dating_null
python -m unittest discover -s tests -p test_dating_null.py -v
```

Kommandot skriver en JSON-rapport och använder rationella tal för den interna nollkontrollen. Metoden förlitar sig i försöket på att båda egenskaperna mäts före exponeringen, att det finns båda appgrupperna i varje relevant grupp och att urvalsreglerna och barnönskan har den koppling som försöket anger. Förmätningen behövs för att skilja självselektion från en eventuell förändring i önskan. Provet omfattar appanvändning, parbildning, kvarvarande par och barnönskan vid uppföljning. Möteskanal, försök och födslar behöver egna mätningar och riskpopulationer. [Forskningshypotes och urval](forskningssparbarhet.md#urval-och-negativ-kontroll).

Regressionsproven upptäcker ett saknat startanrop, ett borttappat felutfall och en omfördelning av barnönskan mellan singlar och separerade som döljs i totalerna. Ett separat prov lägger effekten i en enda grupp vid start och kontrollerar att samtliga analyser fortfarande viktas mot hela startgruppen. [Testkod](../tests/test_dating_null.py).
