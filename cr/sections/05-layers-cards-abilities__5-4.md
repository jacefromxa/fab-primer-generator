---
id: "5.4"
section_title: "5.4 Static Abilities"
chapter: "05-layers-cards-abilities"
chapter_title: "5 Layers, Cards, & Abilities"
rule_count: 17
---

# 5.4 Static Abilities

> Chapter: 5 Layers, Cards, & Abilities


## 5.4 Static Abilities

**5.4.1** A static ability is an ability that generates effects without resolving a layer on the stack. Static abilities are written as statements.

**5.4.2** Static abilities that are functional generate static continuous effects.[6.2.3]

**5.4.3** A meta-static ability is a static ability that generates effects that apply to the rules outside of the game.

**5.4.3a** If a meta-static ability that modifies rules outside the game ceases to exist during a game, it does not affect the legality of the rules followed outside the game.
Example: Shiyana, Diamond Gemini has the text "You may have specialization cards of any hero in your deck." If the player controlling Shiyana has specialization cards in their card-pool, and Shiyana lost this meta static ability during a game, having specialization cards in the card-pool is still legal.

**5.4.4** A play-static ability is a static ability that generates effects that apply to the playing of its source card.

**5.4.4a** An additional-cost ability is a play-static ability that adds one or more asset-costs and/or effect-costs to play the source card. Additional-cost abilities are typically written in the format "As an additional cost to play this [COST]," where COST is the additional cost to be paid. An additional-cost ability is optional if the COST of the ability uses the term "may" and must be declared when playing a card.[5.1.3]

**5.4.4b** An alternative-cost ability is a play-static ability that replaces one or more asset-costs and/or effect-costs to play the source card. Alternative-cost abilities are typically written in the format "You may [COST] rather than pay this's [BASE]," where COST is the alternative cost to be paid instead of the cards BASE asset-costs and/or effect-costs. Alternative-cost abilities are optional and must be declared when playing a card.[5.1.3] An alternative cost has no effect on any additional costs that must be paid or modifications to the asset-cost.

**5.4.4c** If a play-static ability generates a triggered effect that references the playing of its source, the effect triggers immediately if the trigger condition is met. Triggered effects of play-static abilities are typically written in the format "[EFFECT]. When you do, [ABILITIES]," where the trigger condition is playing the card using the preceding effect of the play-static ability.[5.5]
Note: Cards printed before 2022 have also used the format "[COST]. If you do, [ABILITIES]," where ABILITIES generate one or more discrete effects.

**5.4.4d** If a play-static ability generates a conditional continuous effect that references the playing of its source, the effect is generated at the time the condition is met. Conditional continuous effects of play-static abilities are typically written in the format "[EFFECT]. If you do, [CONTINUOUSEFFECT]," where the replacement condition is playing the card using the proceeding effect of the play-static ability.

**5.4.5** A property-static ability is a static ability that defines the property, or value of a property, on an object that would normally be found elsewhere on that object.
Example: Mutated Mass has the text "This card's {p} and {d} are equal to twice the number of cards in your pitch zone with different costs," which is a property-static ability that defines the power and defense of the card, otherwise printed on the card with (c).

**5.4.5a** Property-static abilities function anywhere in and outside the game.

**5.4.6** A triggered-static ability is a static ability that generates a single triggered effect.[5.5]

**5.4.6a** If the source of a triggered-static ability ceases to exist from an event that would trigger its effect, and the ability was functional immediately before the event occurs, then the triggered effect is triggered.
Example: Merciful Retribution has the text "Whenever an aura or attack action card you control is destroyed, deal 1 arcane damage to target hero." If Merciful Retribution is in the arena under the control of a player and is destroyed, its triggered effect will trigger, because the destruction event of Merciful Retribution is also the condition of the effect.

**5.4.7** A while-static ability is a static ability with a condition that makes it functional under specified circumstances. While-conditional abilities are written in the format "While [CONDITION], [ABILITY]" or "If [CONDITION], while [CONDITION], [ABILITY]," where the ABILITY is the static ability that is functional whenever the CONDITION is met.
Example: Yinti Yanti has the text "While this is defending and you control an aura, it gets +1{d}," which is a while-static ability that is functional when it is a non-permanent defending card because it has a while-condition that is met when the card is defending.

**5.4.7a** A while-static ability is functional when its while-condition is met and when its source is public, when its source is private if the while-condition explicitly specifies it, or when its source is private and the while-condition specifies it functions in that private zone. Otherwise, a while-static ability is not functional.
Example: Heave is a while-static ability that means "While this is in your hand, …," where the while condition specifies the source being in a zone that is private by default. This means that Heave is functional when its source is private in the player's hand.
Example: Blood Debt is a while-static ability that means "While this is in your banished zone, …," where the while-condition specifies the source being in a zone that is public by default. This means that Blood Debt is not functional when its source is private in the player's banished zone.

**5.4.7b** A hidden triggered ability is both a while-static ability and triggered-static ability, where the while-condition specifies that the source is private or in a private zone. If the triggered condition is met while the ability is functional and the source is private, the owner may decide to trigger the effect. If they do, the source of the ability becomes public and the triggered effect produces a triggered-layer to be added to the stack. The source remains public until the triggered-layer resolves or otherwise ceases to exist, and then it returns to being private.
Example: The Librarian has the text "While The Librarian is face down in arsenal, at the start of your turn, you may turn him face up," which is a hidden triggered ability that is functional when The Librarian is face down in arsenal and the start of turn event occurs. The player decides to trigger the effect, The Librarian becomes public, and when its triggered-layer resolves it is officially turned face up in the arsenal.

