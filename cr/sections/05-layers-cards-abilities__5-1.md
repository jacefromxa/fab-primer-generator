---
id: "5.1"
section_title: "5.1 Playing Cards"
chapter: "05-layers-cards-abilities"
chapter_title: "5 Layers, Cards, & Abilities"
rule_count: 28
---

# 5.1 Playing Cards

> Chapter: 5 Layers, Cards, & Abilities


## 5.1 Playing Cards

**5.1.1** To play a card is to move it to the stack as a card-layer.[1.6.2a] Only a card's owner can play it unless otherwise specified by a rule or effect. Playing a card involves the following steps in order: Announce, Declare Costs, Declare Modes and Targets, Check Legal Play, Calculate Asset-Costs, Pay Asset-Costs, Calculate Effect-Costs, Pay Effect-Costs, and Play.

**5.1.1a** A player can only play cards from their hand or arsenal zones unless otherwise specified by a rule or effect.

**5.1.2** Announce: First, the player proposes the card to be played. The card moves to the stack zone under that player's control and becomes the topmost layer of the stack.

**5.1.2a** Effects that apply to the next card played are applied if the card matches the effect description. Effects that are dependent on any undetermined parameters of the card are applied when those parameters are declared.
Example: There are three continuous effects active: "The next attack action card you play gains +3{p}," "Action cards cost {r} less to play," and "Attack action cards you control have +3{p}." When an attack action card is proposed to be played and is moved to the stack under the player's control, all three effects begin to apply immediately.
Example: Goliath Gauntlet has the text "The next attack action card with cost 2 or greater you play this turn gets +2{p}." If you play an attack action card with a cost of X, at the time you declare the value of X to be 2 or more, Goliath Gauntlet's effect will apply. If you declare X to be 0 or 1, Goliath Gauntlet will not apply.
Example: Become the Cup has the text "As you play this, choose a color. This gets the chosen color." When Become the Cup is announced, the effect is applied - the player declares a color and the card gets the chosen color.

**5.1.2b** A card may only be announced to be played if a rule or existing effect allows it to be played.
Example: Tome of Torment has the text "You may play this from your banished zone." which is a play-static ability that when functional, allows it to be played from the banished zone. If Tome of Torment is private (face-down) in the banished zone, its play-static ability is not functional and therefore it cannot be announced to be played.

**5.1.2c** If the card is a split-card, the player declares which side the split-card will be played with.[9.2.3] If the split-card has meld[8.3.38] the player may declare that the card is played with both sides. The declared side(s) determines the card's properties when put onto the stack and any subsequent effects applied to it.
Example: A player may play Null||Shock by declaring one of its sides (Null or Shock), or by declaring both sides using meld. Doing so determines the name, types, and abilities of the card on the stack until it ceases to exist.

**5.1.3** Declare Method and Costs: Second, the player declares the method in which the card is being played and the parameters for any costs to play the card.

**5.1.3a** If the card has a variable cost that includes X, the player must declare the value of X.[1.12.2] If the player uses an effect to play the card without paying the cost that includes X, then the player must declare X as 0.

**5.1.3b** If the card has additional costs that are optional, the player must declare all additional costs that will be paid.

**5.1.3c** If the card has an alternative cost or an effect that allows the player to play the card without paying the cost, the player must declare if the alternative cost will be paid or the effect will be used. If a card has two or more alternative costs and/or effects that allow the player to play the card without paying the cost, the player may only declare one (if any) of these.

**5.1.3d** If the card may be played through the use of two or more rules and/or effects, the player must declare which of one these rules or effects is being used to play the card. Effects that are not declared this way are considered not to have been used to play the card.
Example: Astral Etchings "If you control a Spectral Shield, you may play this as though it were an instant." If a player controls a Spectral Shield and plays Astral Etchings, they declare whether or not Astral Etchings is being played as an instant.
Example: Blasmophet, Levia Consumed has the text "Once each turn, you may play a card with blood debt from your banished zone." If a player plays a card with blood debt from their banished zone without using Blasmophet, Levia Consumed's effect, then they may still use that effect to play a different card with blood debt from their banished zone that turn.

**5.1.3e** If there are two or more effect-costs to be paid, the player declares the order those costs will be paid.

**5.1.4** Declare Modes and Targets: Third, the player declares the parameters of all resolution abilities.

**5.1.4a** If the card has any modal resolution abilities, the player must declare the modes for those abilities.[1.7.5] Then, if any resolution abilities generate effects that require a target, the player must declare all legal targets for those effects.[1.8.5]

**5.1.4b** If the card is an attack, the player must declare the target(s) of the attack.[1.4.5]

**5.1.5** Check Legal Play: Fourth, the card is evaluated if it is legal to play before any costs are paid. If a rule or effect prevents the card from being played, or the parameters of the proposed card are illegal, the card is illegal to play and the game state is reversed to before the card was announced.[1.10.3]

**5.1.6** Calculate Asset-Costs: Fifth, all asset-costs of the proposed card are calculated.[1.13]

**5.1.6a** First, rules define the starting asset-cost. Second, effects that set an asset-cost are applied. Third, effects that increase an asset-cost are applied. Fourth and finally, effects that reduce an asset-cost are applied - if an effect would reduce an asset-cost to be less than zero, it instead reduces it to zero. If two or more effects are applied at each step, then they are applied in timestamp order.[6.3.4]

**5.1.6b** The action asset-cost starts at zero. If the card has the type action and is not played as an instant, the action cost starts at one instead.

**5.1.6c** The resource asset-cost starts at the base resource cost of a card being played. If an alternative cost is declared that replaces the resource asset-cost for playing the card, then the resource asset-cost starts at zero instead.

**5.1.7** Pay Asset-Costs: Sixth, the player pays all asset-costs (if any).[1.14.2]

**5.1.7a** If any asset-cost is not paid in full, the card is illegal to play and the game state is reversed to before the card is announced.[1.10.3]

**5.1.8** Calculate Effect-Costs: Seventh, all effect-costs of the proposed cards are calculated.

**5.1.8a** If any effect-cost cannot be paid, based on the order declared by the player, the card is illegal to play and the game state is reversed to before the card was announced.[1.10.3]

**5.1.9** Pay Effect-Costs: Eighth, the player pays all effect-costs.

**5.1.9a** If a replacement effect modifies an effect-cost, and that cost cannot be paid (the effect does not resolve successfully), the card can still be played.

**5.1.10** Play: Ninth and finally, the card is now considered played and the player regains priority.

