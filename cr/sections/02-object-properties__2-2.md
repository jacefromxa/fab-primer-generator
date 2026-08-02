---
id: "2.2"
section_title: "2.2 Cost"
chapter: "02-object-properties"
chapter_title: "2 Object Properties"
rule_count: 9
---

# 2.2 Cost

> Chapter: 2 Object Properties


## 2.2 Cost

**2.2.1** Cost is a numeric property of a card or ability, which determines the starting resource asset-cost to play the card or activate the ability.[5.1.6]

**2.2.2** The printed cost of a card is typically expressed within a resource point symbol located in the top right corner of the card. The printed cost defines the base cost of a card. If a card does not have a printed cost, it does not have the cost property (0 is a valid printed cost).

**2.2.2a** If the printed value is expressed as two or more undefined symbols and/or numeric values, they are additive for determining the base cost of a card.
Example: Spark of Genius has the cost property with the printed value of "XX," which determines the base cost as X+X for any value of X.

**2.2.3** The printed cost of an activated ability is expressed as {r} symbols as part of the description of the ability, where the number of {r} symbols dictates the printed cost. If there are no resource symbols, then the printed cost is 0. The printed cost defines the base resource cost of the ability.[5.2.1]

**2.2.4** The cost property of an object cannot be modified.

**2.2.4a** An effect that increases or reduces the cost of an object does not modify the cost property of that object. Effects that modify cost are only applied as part of the process for playing or activating that object.[5.1.6]
Example: An effect that reduces the cost to play a card does not change the cost property of that card in any way - it only changes the calculation of the resource cost when that card is being played.

**2.2.4b** An effect that refers to the cost of an object refers to the unmodified cost property of an object. An effect that refers to the payment of an object, refers to the modified cost of an object when it was paid to play/activate and put that object on the stack.

**2.2.5** The visual expression in {r} symbols and the numerical expression of cost are functionally identical.
Example: The text "Search your deck for a card with cost value 1," is considered to be the same as the text "Search your deck for a card with cost value {r}."

