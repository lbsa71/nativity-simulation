# Vad händer när ett barn ärver en koordinat från vardera föräldern?

**Om kort avstånd ger fler barn blir populationen alltmer likartad i det här försöket.** En annan regel kan driva samma två komponenter åt rakt motsatt håll. Själva arvet räcker för att tappa många ursprungliga värden, även när spridningen ändras mycket lite.

![Medelavstånd över 100 generationer för tre olika urvalsregler och två populationsstorlekar](vektorer68.svg)

## Tre regler för samma startbefolkning

Varje person har en punkt (x, y). Båda koordinaterna dras oberoende och likformigt från 0 till 1 vid starten. Jag tolkar en invers som en vikt som avtar med avståndets längd. Med d = √((x₁−x₂)² + (y₁−y₂)²) får vi följande.

| Regel | Relativ vikt för att ett par ska bli föräldrar till nästa barn |
|---|---|
| Likhet gynnas | 1/(1+d) |
| Neutral | 1 |
| Olikhet gynnas | 1+d |

Valet 1/(1+d) ger en ändlig vikt även när två personer har identiska värden. Den största möjliga vikten i likhetsprovet är ungefär 2,41 gånger den minsta. Ettan bestämmer hur starkt avståndet påverkar utfallet. Att bara vända tecknet på en vektor skulle behålla dess längd.

Fadern ger barnet sitt x och modern sitt y. Om fadern har (0,1 mätt på x och 0,7 på y) och modern (0,8 på x och 0,4 på y) får barnet x = 0,1 och y = 0,4. Alla helsyskon får exakt samma punkt. En dotter bär faderns x men ger det aldrig vidare med denna regel. För söner gäller motsvarande begränsning för moderns y. En ny kombination kan uppstå i varje generation. Ingen helt ny koordinat kan uppstå.

## Resultat efter 100 generationer

Alla grupper börjar med samma punktmoln inom varje frö och storlek. Paren bildas slumpmässigt på nytt varje generation. För varje barn väljs ett av paren proportionellt mot vikterna. Ett par kan få flera barn. Nästa generation har alltid samma storlek. Medelvärdena gäller 24 körningar per kombination. Avståndet mäts bland alla nybildade par innan de får barn.

| 5 000 personer | Medelavstånd | Medelvärde av 1/(1+d) | Unika värden per axel | Spridning kring gruppens centrum |
|---|---:|---:|---:|---:|
| Start | 0,521 | 0,676 | 5 000 | 0,408 |
| Likhet gynnas | 0,070 | 0,936 | 29,8 | 0,058 |
| Neutral | 0,511 | 0,681 | 48,6 | 0,403 |
| Olikhet gynnas | 0,795 | 0,605 | 35,8 | 0,647 |

**Varför dras punkterna ihop?** En person i ett område med många andra punkter i närheten har oftare en partner på kort avstånd. När kort avstånd gynnas blir sådana koordinater vanligare bland barnen och därmed också bland nästa generations möjliga partner. Vilka koordinater som till slut dominerar varierar mellan körningarna. Vid generation 100 låg gruppens centrum i genomsnitt 0,062 från kvadratens mitt i likhetsprovet.

**Varför försvinner värden även utan urval?** Redan första generationen kan högst halva befolkningen föra varje axel vidare. Vissa par får inga barn. I en liten sluten grupp blir slumpen viktig. Med 500 personer sjunker medelavståndet från 0,522 till 0,361 även i kontrollen och till 0,030 när likhet gynnas. I en ändlig population kan ett värde som tagit över en hel axel aldrig försvinna igen här. Även när olikhet gynnas kan slumpen på mycket lång sikt slå ut alla alternativ.

## Betydelse för Nativity

Ett mått som gynnar likhet kan gradvis höja den genomsnittliga kompatibiliteten. Det gäller om vi låter dess nivå påverka befruktningschansen direkt. I detta experiment är antalet barn per generation givet, så vi kan bara uttala oss om fördelningen mellan par. En ökning av kompatibilitetsmåttet säger inget direkt om hur många barn som föds i Sverige.

[Syskonprovet](vantans-foljder.md) behåller de tidigare slumpmässiga parvärdena. Det isolerar effekten av att reagera på väntan. Innan vi använder koordinaterna i befolkningsmodellen bör vi jämföra syskon som får olika kombinationer, inflöde av nya värden och hur mycket resultatet beror på gränserna i kvadraten. Det här är en matematisk modellidé utan belägg för en viss genetisk mekanism. Den saknar överlappande generationer, mobilitet, släktskapsbegränsning och förändrade beteenden.

[Samtliga mätpunkter](vectors68.csv) använder power −1, 0 och 1 i tabellens ordning efter startraden. Spread är roten ur medelkvadrerat avstånd till gruppens centrum, drift är avståndet från centrum till kvadratens mitt och two_se är två standardfel för medelvärdet över frön. Kör `python -m nativity.inheritance outputs/replik68` i en befintlig katalog där resultatfilen saknas.

[Experiment](../nativity/inheritance.py) · [Specks](../specs/SPEC-068.md#req-003-inherited-coordinates) · [Metod](../adrs/ADR-042.md#dec-003-coordinates)
