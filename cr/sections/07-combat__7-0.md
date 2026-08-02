---
id: "7.0"
section_title: "7.0 General"
chapter: "07-combat"
chapter_title: "7 Combat"
rule_count: 21
---

# 7.0 General

> Chapter: 7 Combat


## 7.0 General

**7.0.1** Combat is a game state where the combat chain is open and attacks undergo resolution in steps on the stack and combat chain. The resolution of a chain link consists of seven steps in order: Layer, Attack, Defend, Reaction, Damage, and Resolution.

**7.0.1a** During combat, while the combat chain is open, a player cannot play cards or activate activated abilities with the type action, except for attacks and attack-layers during the Resolution Step of combat.[7.6] An action card/ability can still be played/activated as an instant during any step of combat when a player has priority.

**7.0.2** The combat chain is a zone[3.6] that is open during combat and closed otherwise. It comprises chain links when it is open, and is empty when it is closed.

**7.0.2a** The combat chain starts the game closed. If the combat chain is closed and an attack or attack-layer is added to the stack, the combat chain opens and the Layer Step begins immediately. The combat chain remains open until it is closed again.[7.7.2]

**7.0.2b** When referring to combat chain as a time, the combat chain starts when it opens and ends when closes. If an effect states "this combat chain" it refers to the current combat chain if it is open - if the combat chain is closed the effect fails to be generated.

**7.0.3** A chain link is an element of the combat chain and represents the resolution of an attack. A chain link is neither an object nor a zone. A chain link comprises an active-attack, an attack-source (if any), and any number of defending cards.

**7.0.3a** A chain link is created when an attack is added to the combat chain as a chain link.[7.2.2] The attack becomes the active-attack of chain link N+1, where N is the number of existing chain links on the combat chain.

**7.0.3b** The active chain link is the most recent chain link of the combat chain to be resolved. When a chain link is created during the Attack Step it remains the active chain link until it resolves[7.6.2] or the combat chain closes.

**7.0.3c** When referring to a chain link as a collection, the properties, control, and ownership of a chain link are considered to be the same as the active-attack of that chain link. If the active-attack of a chain link ceases to exist, last known information about the active-attack is used to determine the properties, control, and ownership.[1.2.3]
Example: Double Strike has the text "When this chain link resolves, banish this." Even if the Double Strike ceases to exist, the chain link remains, and is considered a Ninja chain link controlled by the attacking hero.

**7.0.3d** If an effect states to "this chain link" it refers to the chain link that the source is on, or the active chain link if the source is not on the combat chain. As a time or duration, a chain link starts when it becomes the active chain link and ends when it is no longer the active chain link or the combat chain closes. As a location, the chain link is the respective collection of objects on the combat chain. If there is no active chain link (during the Layer or Resolution Step, or when the combat chain is closed) the effect fails to be generated.
Example: Flittering Charge has the text "If you've played an instant card this chain link, this gets go again." which refers to the chain link that Flittering Charge is on and refers to it as a time. The condition is met when an instant card is played during the Attack Step to the Damage Step while Flittering Charge is on the active chain link.

**7.0.3e** If there is an active chain link, any layer that is played/activated/triggered is considered to be played/activated/triggered on the active chain link for rules and effects.[7.0.3b]

**7.0.3f** To put a card on a chain link, that card moves to the combat chain and is associated with that chain link until it leaves the combat chain. Cards on a chain link are considered to be on the combat chain and in the arena.

**7.0.4** An active-attack, is an attack that has been put onto the combat chain as a chain link[1.4][7.0.3a].

**7.0.4a** If a card is put onto a chain link as an attacking card, the existing active-attack (if any) is cleared, and the new card becomes the active-attack for that chain link. It is considered a new attack, but the attack target(s) remain the same.
Example: Uzuri has the text "… put target attacking card with stealth from the active chain link on the bottom of its owner's deck, then put the banished card onto the active chain link as the attacking card." The card with stealth is essentially replaced by the banished card as the attack on the chain link. The banished card is considered a new attack for rules and effects, except that the target of the attack stays the same.

**7.0.5** A defending card is a card that is designated as defending on a chain link for an attack-target by a rule or effect.[7.3.2][7.4.2d][8.5.32]

**7.0.5a** To be added as a defending card, the card is put on the respective chain link. The card is considered to be defending until it leaves the combat chain. Then the "defend" event occurs and effects that trigger from defending are triggered. The controller of the card at the time it defends is considered to have defended with that card.
Example: Surging Militia has the text "This gets +1{p} for each non-equipment card defending it." and Inertia Trap has the text "When this defends an attack with {p} greater than its base, …" When Inertia Trap becomes a defending card against Surging Militia, the Surging Militia will gain +1{p} before the defend event occurs, and thus Inertia Trap will trigger.

**7.0.5b** If an effect would add a card on a chain link as a defending card, but the card is already defending on that chain link or the card cannot become a defending card due to another effect, the effect fails, no defend event occurs, and the card does not move zones.
Example: Amulet of Havencall has the text "Defense Reaction -- Destroy this: Search your deck for a Rally the Rearguard, add it to this chain link as a defending card, then shuffle." If Rally the Rearguard cannot be added as a defending card, it remains in the deck and the deck is shuffled.
Example: Quickdodge Flexors has the text "Defense Reaction -- {r}: Add this to the active chain link as a defending card. It has 2 base {d} this chain link." If Quickdodge Flexors is already defending card on the active chain link, then its ability is activated, it will remain a defending card on that chain link, no defend event will occur, but its base {d} will still be set to 2.

**7.0.5c** A defending card is considered to be defending against the active-attack on the chain link. If the active-attack ceases to exist, last known information about the active-attack is used to determine the properties, control, and ownership of the attack.[1.2.3]

**7.0.5d** A card can only defend on one chain link for one attack-target at a time. If there are multiple attack-targets and an effect adds a defending card to a chain link but does not specify which attack-target it defends for, the controller of the effect determines which attack-target it will defend for.

**7.0.5e** If exactly one card is put onto a chain link as a defending card it is considered to defend alone. If two or more cards are put onto a chain link as defending cards in the same event, they are considered to defend together.
Example: If a player declares two cards during the defend step of combat, those cards are considered to defend together. Then, if the player plays and resolves a defense reaction, that card is considered to defend alone because it is just one card being added as a defending card - despite there already being defending cards on the chain link.

