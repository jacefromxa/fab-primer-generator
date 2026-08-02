---
id: "3.0"
section_title: "3.0 General"
chapter: "03-zones"
chapter_title: "3 Zones"
rule_count: 39
---

# 3.0 General

> Chapter: 3 Zones


## 3.0 General

**3.0.1** A zone is a collection of objects. There are 15 types of zones: arms, arsenal, banished, chest, combat chain, deck, graveyard, hand, head, hero, legs, permanent, pitch, stack, and weapon.

**3.0.1a** A zone is considered empty when it does not contain any objects and has no permanents equipped to it. An equipment zone is exposed if it is empty. A zone does not cease to exist if it is empty.

**3.0.2** Each player has their own arms, arsenal, banished, chest, deck, graveyard, hand, head, hero, legs, and pitch zones; and has two weapon zones. The stack zone, permanent zone, and combat chain zone are shared by all players.
Note: Cards printed before 2023 have used the phrase "zone you control" which refers to a zone that the player owns.

**3.0.3** An object can have one of two possible states of visibility: public, or private. A public object is an object where information about the properties of the object is currently available to all players. A private object is an object where the information about the properties of that object is not currently available to all players.

**3.0.3a** A player may look at any private object they own, or is in a zone that they own, unless the object is in the deck zone.

**3.0.4** A public zone is a zone in which the default visibility of objects is public. A private zone is a zone in which the default visibility of objects is private.

**3.0.4a** The arms, banished, chest, combat chain, graveyard, head, hero, legs, permanent, pitch, stack, and weapon zones are public zones.

**3.0.4b** The arsenal, deck, and hand zones are private zones.

**3.0.4c** A public zone may contain a private object, if the object is made private while in that zone, or if the object is moved into that zone as a private object. The private object remains private until a rule or effect makes it public.

**3.0.4d** A private zone may contain public objects if the object is made public while in that zone, or if the object is moved into that zone as a public object. The public object remains public until a rule or effect makes it private.

**3.0.4e** If a rule or effect specifies an object in a public zone, the source must be public for the rule or effect to apply unless otherwise stated.
Example: Tome of Torment has the text "You may play this from your banished zone." If a Tome of Torment is private (face-down) in the banished zone, a public zone, its ability would not apply because it does not explicitly state face-down.

**3.0.5** The arena is a collection of all the arms, chest, combat chain, head, hero, legs, permanent, and weapon zones.

**3.0.5a** The arena is not a zone. If an object would be put into the arena by a rule or effect without specifying a zone, it is placed into the permanent zone as a permanent.

**3.0.5b** The arsenal, banished, deck, graveyard, hand, pitch, and stack zones are not part of the arena.

**3.0.6** The layout and representation of zones and objects in those zones are defined by tournament rules.

**3.0.7** When an object moves from one zone to another, the object leaving its old zone (origin) and the object entering its new zone (destination) is performed simultaneously. At no point is the object not in a zone.

**3.0.7a** The object as it leaves the origin is considered the object moving for rules and effects. If the object is private at its origin and would be private at its destination, it is considered to have no properties for effects.
Example: Levia has the text "If a card with 6 or more {p} has been put into your banished zone this turn, …,". If a card is banished and it has 4{p} as it leaves its origin and 6{p} when it enters the banished zone, it is considered to have 4{p} when it moves zones and does not meet the condition of Levia's effect.
Example: Levia has the text "If a card with 6 or more {p} has been put into your banished zone this turn, …," If a card with 6{p} is banished face-down from the player's hand, it was private at the origin and is private at the destination, so it is considered to have no properties when it moves zones and does not meet the condition of Levia's effect.

**3.0.7b** If the origin and the destination of a move are the same, then no move occurs. If the object would go from public to private during the move, it just becomes private instead. If the object would go from private to public during the move, it just becomes public instead.
Example: Mark of the Beast has the text "If this would be put into your graveyard from anywhere, instead banish it." If Mark of the Beast is banished face-down, and then an effect tries to put it into the graveyard, it will become face-up and remain in the banished zone. It is still considered the same card as before.

**3.0.8** If a private object would move zones and be public at the destination, it becomes public before any further replacement effects are applied and it is moved. If a public object will move zones and be private at the destination, it becomes private before any further replacement effects are applied and it is moved.
Example: Azalea's activated ability puts a card from the deck (private object) into the arsenal face-up (public object in a private zone), therefore it becomes public before it is moved.
Example: Intimidate puts a card from hand (private object) into the banished zone face down (private object in a public zone), therefore it does not become public before it is moved.

**3.0.8a** If the destination or visibility of the movement of an object is modified, then the visibility of the object is immediately re-evaluated before any further replacement effects are applied and it is moved.
Example: Drone of Brutality has the text "If this would be put into your graveyard from anywhere, instead put it on the bottom of your deck." If Drone of Brutality is discarded (from the private hand zone to the public graveyard zone), the card first becomes a public object, then the replacement effect replaces the destination to be the deck (a private zone), the card becomes a private object, and finally, the cards are moved to the bottom of the deck.

**3.0.9** If an object enters a zone that is not in the arena and is not the stack zone, or a public object becomes private while it is not in the arena, it resets - its previous existence ceases to exist and it becomes a new object with no relation to its previous existence.
Example: Endless Arrow is played and during the reaction step, Snapdragon Scalers is activated to give it "go again." Endless Arrow hits and returns to the player's hand (a zone outside the arena) and therefore becomes a new object. If the player plays Endless Arrow again it will not have "go again" because it is a new Endless Arrow card with no relation to its previous existence.

**3.0.9a** An ability that triggers when an object moves from one zone to another still references the new object, as long as the object remains a public object.
Example: Merciful Retribution has the text "Whenever an aura or attack action card you control is destroyed, … If it's a non-token Light card, put it into your hero's soul." If a non-token Light card in the arena is destroyed, it moves to the graveyard and becomes a new object. However, because Merciful Retribution triggers on the object moving to the graveyard (as part of its destruction) it still references the new object it becomes in that zone for the triggered-layer it produces. If the non-token Light card moves to another zone or becomes private before the layer resolves, the triggered-layer loses that reference.

**3.0.9b** An ability with an effect that moves an object from one zone to another still references the new object for the remainder of any effects it generates, as long as the object remains a public object.
Example: Bull's Eye Bracers has the text "If you have no cards in your arsenal, you may put an arrow card from your hand face-up into your arsenal. It gets +1{p} until end of turn." If an arrow card is put into the arsenal, it becomes a new object. However, because the activated ability of Bull's Eye Bracers was the source of the effect that moved the arrow card, the rest of the effect still references the new object it became in that zone.

**3.0.9c** The process of how an object becomes a new object is preserved as the history of that new object.
Example: Slithering Shadowpede has the text "If this was banished from your hand this turn, you may play it from your banished zone." If Slithering Shadowpede is banished from hand, it resets and becomes a new object in the banished zone, but the information regarding where it was banished from is preserved, allowing it to be played from the banished zone this turn.

**3.0.10** Zones of the same type are independent of their creation method. If a rule or effect creates a zone of the same type as an existing zone, the created zone is not distinguishable as being created by that rule or effect - only that there is now an additional zone of that type.

**3.0.10a** If a rule or effect moves an object into a specified type of zone, and there are two or more zones that match the specified type, the player that owns the object chooses which zone that object is moved to.

**3.0.10b** If the zone of a player ceases to exist, and there is only one of that type of zone owned by the player, any cards in that zone are cleared and the zone ceases to exist.

**3.0.10c** If the zone of a player ceases to exist, and there are two or more of that type of zone owned by the player, an empty zone of that type owned by the player ceases to exist. If there are no zones of that type owned by the player that are empty, the player chooses which zone will cease to exist - any cards in that zone are cleared and the zone ceases to exist.

**3.0.11** If a rule would move an object to a zone that does not exist, or the zone cannot contain that object, the object is cleared instead.[3.0.12] If an effect would move an object to a zone that does not exist, or the zone cannot contain that object, and the object would not cease to exist from another rule or effect, then the move event fails.
Example: Uzuri has the text "… put target attacking card with stealth from the active chain link on the bottom of its owner's deck." If the target attacking card with stealth has the token type, it ceases to exist before it is put on the bottom of the deck.

**3.0.12** To clear an object, move it from its current zone to its owner's graveyard.

**3.0.12a** If the object is a token, macro, or a non-card-layer, it leaves its current zone and simply ceases to exist.

**3.0.13** If an effect refers to one or more zones without specifying the owner of those zones (or specifying "any"), it refers to the zones owned by the controller of the effect.

**3.0.14** A sub-card is a card that is under a permanent or a card on the stack. A top-card is the card on top, and the sub-card is underneath.

**3.0.14a** A card is only considered to be under a permanent if specified by a rule or effect.

**3.0.14b** A sub-card is not considered to be in the arena, even if its top-card is in the arena. If a card becomes a sub-card, it ceases to exist and becomes a new card with no relation to its previous existence.[3.0.9]

**3.0.14c** If a top-card moves zones and remains the same object, its sub-cards move to the same zone as part of the same event and remain sub-cards. If a top-card becomes a sub-card of another permanent, all of its sub-cards also become sub-cards of that permanent.

**3.0.14d** If the top-card is public, all sub-cards are also public. If a top-card is private, all sub-cards are also private.

**3.0.14e** If a top-card ceases to exist, its sub-cards are cleared as part of the same event.[3.0.12]

