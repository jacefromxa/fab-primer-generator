---
id: "7.3"
section_title: "7.3 Defend Step"
chapter: "07-combat"
chapter_title: "7 Combat"
rule_count: 11
---

# 7.3 Defend Step

> Chapter: 7 Combat


## 7.3 Defend Step

**7.3.1** The Defend Step is a game state where defending cards may be declared by a hero being attacked.

**7.3.2** First, defending cards are declared for the attack-target(s). Cards declared this way become defending cards for the attack-target(s) on the active chain link.[7.0.5] Declaring a card this way is not considered playing that card - it does not incur the cost of playing that card, it does not add it as a layer on the stack, and it does not resolve any resolution abilities on that card.

**7.3.2a** If the attack-target is a hero, their controller may declare any number of non-defense-reaction cards from their hand and/or public equipment permanents they control. Otherwise, a player may only declare cards for an attack-target if a rule or effect specifies it.

**7.3.2b** A card cannot be declared if (A) it does not have the defense property (0 is a value), (B) it is already a defending card on a chain link, or (C) it would make the current set of declared cards illegal to become defending.
Example: If an attack has overpower (can't be defended by more than one action card) and is already defended by an action card, an action card cannot be declared because it cannot become a defending card.

**7.3.2c** If a player declares two or more defending cards for an attack-target, they decide the order those cards are declared and become defending.
Example: Flic Flak has the text "If the next card you defend with this turn is a card with combo, it gains +2{d}." If a player declares two or more cards, they choose the order they become defending, and thus which of those cards Flic Flak's ability will apply to.

**7.3.2d** All declared cards for an attack-target are put onto the active chain link as a single multi-event as defending cards for that attack-target. The order in which the declared cards become defending within the multi-event is determined by the order in which were declared.[1.9.2]
Example: Bastion of Unity has the text "Unity - When this defends together with a card from hand, this gets +1{d} until end of turn." If one player declares Bastion of Unity and another player declares a card from hand, Bastion of Unity's effect will trigger because both cards defend together as part of the same multi-event.

**7.3.2e** If two or more players may declare defending cards for an attack-target, they do so in clockwise order starting with the player that controls the attack-target.[1.1.6]
Example: If a player's hero is attacked, that player declares any defending cards first, then in clockwise order, players may declare additional defending cards, such as cards with Protect.

**7.3.2f** If there are two or more attack-targets, defending cards are declared for each attack-target in clockwise order of their controller, starting from attacking hero.[1.1.6] Then, if two or more attack-targets are controlled by the same player, defending cards are declared for each attack-target in an order determined by that controlling player. Cards only defend the attack-target they are declared for. All declared cards for each attack target are put onto the active chain link in separate events as defending cards.
Example: Apocalypse Automaton has the text "This attacks up to X target opposing heroes, …." If two players' heroes are attacked by an Apocalypse Automaton, the defending cards for each hero are declared in clockwise order from the controller of the attack. The first hero's player declares defending cards, then any player may declare additional defending cards (such as cards with Protect), and finally, those declared cards become defending cards for that hero. This process then repeats for the second hero.

**7.3.3** Second, the turn-player gains priority.

**7.3.4** Third and finally, when the stack is empty and all players pass in succession, the Defend Step ends and the Reaction Step begins.

