---
id: "8.5"
section_title: "8.5 Effect Keywords"
chapter: "08-keywords"
chapter_title: "8 Keywords"
rule_count: 179
---

# 8.5 Effect Keywords

> Chapter: 8 Keywords


## 8.5 Effect Keywords

**8.5.1** Banish
Banish is a discrete effect. To banish an object, the instructed player moves the object to its owner's banished zone.

**8.5.1a** Putting an object into the banished zone because of a rule or effect other than banish is not considered banishing that object.

**8.5.1b** If an object would be banished but a replacement effect specifically modifies the destination to a zone other than the banished zone, the card is still considered banished.

**8.5.1c** If an object is banished until a certain condition is met, the banish event is generated normally and the object is returned to its previous zone immediately after the condition is met as a delayed discrete effect. If the object ceases to exist before being returned, the return fails.

**8.5.2** Create (token)
Create is a discrete effect. To create a token, produce the specified token and put it in the arena.

**8.5.2a** The properties of a created token, specified by the token keyword, are defined in .[8.6]

**8.5.2b** A token is put into the arena as it is created. Effects that trigger from the token entering the arena trigger as though the token was created first, then entered the arena. If an effect applies to the created token as it is created, it applies to it as it enters the arena.

**8.5.2c** A token enters the arena under the control of the player instructed to create it. If the token is created in a zone owned by a player, the token enters that zone under the control of that player.

**8.5.3** Deal (damage)
Deal is a discrete effect. To deal damage to an object, that object loses {h} equal to the damage dealt. Only living objects may be targeted.

**8.5.3a** If an object loses life from being dealt damage, the ability that generated the damage effect and the ability's source of the damage are considered to have dealt that damage. If the effect specifies the source of the damage, that source is considered to have dealt that damage instead. If the source is a non-living card, the player that controls the source and the player's hero are also considered to have dealt that damage.

**8.5.3b** There are 3 types of damage: generic, physical, and arcane. Generic damage is damage without a specified type - it is referred to as "damage." Physical damage is damage dealt by an object using its power value {p} during the damage step of combat - it is referred to as "{p} damage".[7.5] Arcane damage is damage dealt by an effect that specifically deals arcane damage.

**8.5.3c** If a non-living object would be dealt damage, the effect fails.[2.5.1a]

**8.5.3d** Losing life because of a rule or effect other than dealing damage is not considered dealing damage. An effect that causes life loss is not considered damage.[8.5.12]

**8.5.3e** An effect that triggers from a specific type of damage being dealt, other than generic damage, does not trigger from another type of damage being dealt.

**8.5.3f** An effect that modifies or prevents a specific type of damage,  other than generic damage, cannot modify or prevent another type of damage.

**8.5.4** Destroy
Destroy is a discrete effect. To destroy an object, put it into its owner's graveyard.

**8.5.4a** Putting an object into the graveyard because of a rule or effect other than destroy is not considered destroying that object.

**8.5.5** Discard
Discard is a discrete effect. To discard a card from a player's hand, put it from the player's hand into their graveyard.

**8.5.5a** Putting an object into the graveyard because of a rule or effect other than discard is not considered discarding that object.

**8.5.5b** If a player tries to discard a card when there are no cards in their hand, the discard effect fails.

**8.5.5c** If a card is discarded but a replacement effect modifies the destination to a zone other than the graveyard, the card is still considered discarded.

**8.5.6** Draw
Draw is a discrete effect. To draw a card, move the top card of the deck to the player's hand.

**8.5.6a** Putting an card into the hand because of a rule or effect other than draw is not considered drawing that card.

**8.5.6b** If a player tries to draw a card when there are no cards in their deck, the draw effect fails.

**8.5.6c** If a card is drawn but a replacement effect modifies the destination to a zone other than the hand, the card is still considered drawn.

**8.5.7** Gain (asset)
Gain is a discrete effect. To gain an asset, the player's or object's assets of the given type is increased by the specified amount.[1.13]

**8.5.7a** If a living object gains {h}, its life total is increased by the specified amount. If the object does not have the life property, then the gain effect fails.

**8.5.7b** If a non-turn-player would gain action points, then the gain effect fails.

**8.5.8** Gets (numerical property)
Gets is a continuous effect, referred to as modify, and includes all modifications to existing numerical properties. To modify an object, the numerical properties of the object are altered by the specified amount.[2.0.3]
Note: From Cards printed before 2023 have also used the keyword "gains/gain" and "has/have."

**8.5.8a** If the effect specifies to alter an existing property of the object, but the object does not have that property, it does not give it that property.

**8.5.8b** If the effect specifies the object has a base numerical property, the object gains that property with the specified base value. If the object already has that numeric property, it sets the base value of that property.

**8.5.9** Gets / Is (non-numerical property)
Gets/is is a continuous effect, referred to as modify. To modify an object, the object gains the specified object properties.[2]
Note: From Cards printed before 2023 have also used the keyword "gains/gain" and "has/have."

**8.5.9a** If the effect specifies the object gains a property, the object gains that property in addition to any existing properties it already has.

**8.5.10** Intimidate
Intimidate is a discrete effect and delayed-triggered effect. To intimidate a player, they banish a random card from their hand face-down, and then at the beginning of the end phase, it returns it to their hand.

**8.5.10a** The player is considered to have been intimidated, even if they did not banish a card from their hand.

**8.5.10b** If a player is not specified, the intimidate is a targeted effect.[1.8.5]

**8.5.10c** The triggered effect only returns the cards banished by its ability. If there are two or more temporary-triggered effects created by separate intimidate effects, they each only return the cards banished by their respective intimidate effect.

**8.5.11** Look
Look is a discrete effect or continuous effect. To look at a private object, the information about the properties of that object becomes known to the specified player(s).

**8.5.11a** If a duration is not specified, look is a discrete effect and the player(s) may look at the specified object until the next event in the game occurs. If a duration is specified, look is a continuous effect and the player(s) may look at the specified object for the duration as if it were a private object they owned that is not in a deck..[3.0.3]

**8.5.11b** If a player looks at a private object, it does not become a public object and it is not put into another zone.

**8.5.11c** If the object is public, the look effect fails.

**8.5.11d** If look is a continuous effect and the object is specified by a location, the object the player may look at are determined as a game state action. If the object a player may look at changes due to a rule or effect, the player may not look at that new object until any player would gain priority.

**8.5.12** Lose (asset)
Lose is a discrete effect. To lose an asset, the player's or object's assets of the given type is decreased by the specified amount.[1.13]

**8.5.12a** If a living object lose {h}, its life total is decreased by the specified amount. If the object does not have the life property, then the lose effect fails.

**8.5.12b** Losing life is not considered as damage being dealt, unless it is the result of a damage effect.[8.5.3] Losing life is not considered as a hit, unless it is the result of damage being dealt by an attack during the damage step of combat.[7.5.5]

**8.5.13** Loses (non-numerical property)
Loses is a continuous effect, referred to as modify. To modify an object, the object loses the specified object base properties.[2]

**8.5.13a** If the effect specifies the object loses a property, and the object does not have that property as a base property, it does not lose that property.

**8.5.14** Put (counter)
Put is a discrete effect. To put a counter onto an object, a specified counter begins to exist on the object.

**8.5.15** Put / Return (object)
Put/Return is a discrete effect. To put/return an object into/to a zone, move it from its current zone to the specified zone.

**8.5.15a** If a card would be put on top of a deck and there no other cards in the deck, it would be considered to be put on top of the deck and not on the bottom. The same applies if a card would be put on the bottom of the deck - it is not considered to be put on the top.

**8.5.15b** If a card would be put X cards from the top of the deck and there are fewer than X cards in the deck, the card is put beneath any cards in that zone. The same applies if a card would be put X cards from the bottom of the deck - it is placed above any cards in that zone.

**8.5.15c** If two or more cards would be put into the deck zone in the same location of a deck, the player chooses the order in which the cards are put there.[1.8.6d] If the deck is private, the order that the cards put into the deck is hidden information.

**8.5.16** Remove (counter)
Remove is a discrete effect. To remove a counter from an object, a specified counter ceases to exist on the object.

**8.5.16a** If there are two or more of the same counters on an object, it is irrelevant which of those counters is removed.

**8.5.16b** If two or more counters are removed, they are removed simultaneously in a single event.

**8.5.17** Reveal
Reveal is a discrete effect or continuous effect. To reveal a private object, make it public, then make it private again.[3.0.3]

**8.5.17a** Making an object public because of a rule or effect other than reveal is not considered revealing that object.

**8.5.17b** If a duration is not specified, reveal is a discrete effect and the object becomes public and then private as consecutive events. If a duration is specified, reveal is a continuous effect and the object remains public for the duration, then it becomes private.

**8.5.17c** Revealing a private object does not change its position in the deck (if it's in the deck) or put it into another zone.

**8.5.17d** If the object is public, the reveal effect fails.

**8.5.17e** If a player is instructed to reveal cards until a condition is met, it is considered to be revealing N cards as a single reveal event, where N is the total number of cards revealed this way. If there are no more cards to reveal and the specified condition is not met, the effect is considered to have failed - effects that trigger from revealing are still triggered.

**8.5.18** Roll
Roll is a discrete effect. To roll a die, toss a die to produce a sufficiently random orientation, and then the value of the uppermost die face is used as the result of the roll.

**8.5.18a** A roll is specified with the number and type of dice to roll. If two or more dice are specified then all dice are rolled and their result is taken simultaneously.

**8.5.18b** A die used in a roll must have uniquely distinguishable faces, with each face representative of a distinct integer value from one up to, and including, the number of faces on the die; and an equal likelihood that it will land face up.

**8.5.19** Search
Search is a discrete effect. To search for a card in a set of zones, the player looks at all the cards in those zones and then chooses a card from them.

**8.5.19a** If the search specifies any properties of the card that can be chosen, the search is performed on a non-empty zone, and there are no public cards with those properties in that zone; the player may choose to fail the search, even if there is a private card with those properties in that zone.

**8.5.19b** If the search specifies any properties of the card that can be chosen and there are one or more public cards with those properties in that zone, the player cannot fail the search.

**8.5.19c** If the search does not specify any properties of the card that can be chosen and the search is performed on a non-empty zone, the player cannot fail the search.

**8.5.19d** If the zone is empty, the search effect fails.

**8.5.20** Shuffle
Shuffle is a discrete effect. To shuffle a zone, put the cards in that zone in a sufficiently random order such that no one knows their order.

**8.5.20a** If there are no cards in the zone to shuffle, the zone is still considered shuffled.

**8.5.20b** If the effect specifies to shuffle cards into a zone, put the cards into the zone then shuffle that zone.

**8.5.20c** If the effect does not specify what zone to shuffle, the player shuffles their own deck.

**8.5.21** Name
Name is a discrete effect. To name an card, declare the name property of an card.[2.7]

**8.5.21a** A card cannot be named using its moniker, the full name of the card must be declared.

**8.5.21b** Only specified cards that exist in the game can be named. The card does not have to be legal to play in the current game to be named. The player cannot name a card that does not meet the specifications of the effect.

**8.5.22** Opt
Opt is a discrete effect. To opt N, the player looks at the top N cards of their deck, then puts any number of those cards on the top or bottom of their deck in any order.

**8.5.22a** If the deck has less than N cards, the player will look at all cards in their deck and put them back in any order.

**8.5.22b** If the deck has no cards in it, the opt effect fails.

**8.5.23** Reload
Reload is an optional discrete effect. To reload a card, if the player's arsenal is empty and they choose to do so, move it from the player's hand to their arsenal face-down.

**8.5.23a** If the player has two or more arsenal zones, all of those arsenal zones must be empty for the player's arsenal to be considered empty.

**8.5.24** Turn
Turn is a discrete effect. To turn a card face-up or face-down, that card becomes public (face-up) or private (face-down) respectively.[3.0.3]

**8.5.24a** If the card already has the specified visibility, the turn effect fails.

**8.5.25** Become / Copy
Become/Copy is a continuous effect. To become/copy a reference, the object loses all existing properties and gets all of the copyable properties of the specified reference.

**8.5.25a** The copyable properties of a card are determined by the printed properties on that card - properties that are derived from printed properties (abilities, type, supertypes, subtypes) are not duplicated (doubled up) on the object. The copyable properties of a token are determined by the properties that token was created with.

**8.5.25b** If the reference has any determined parameters from when it was played, activated, or otherwise created, the object also uses those parameters.

**8.5.25c** After the become/copy effect has been generated, any change to the copyable values of the reference will not change the copied values of the subject.

**8.5.25d** If an object has become the reference, any other effect that would cause the object to become the same reference fails.

**8.5.25e** If the reference has a copyable property with a value of *[1.12.3], the become/copy effect defines the value to be same as the corresponding printed property of the original object, or 0 if the object did not have that property.

**8.5.26** Negate
Negate is a discrete effect. To negate a layer, the layer is cleared from the stack and it does not resolve. Only layers may be targeted.

**8.5.26a** If a layer negates itself while resolving, it does not finish resolving.

**8.5.27** Repeat
Repeat is a discrete effect. To repeat a process, perform the instructions of that process again.

**8.5.27a** If no process is specifically stated, the process to repeat refers to the discrete effects preceding the repeat effect in the same resolution ability.

**8.5.27b** If the instructions would be repeated indefinitely, the repeated process stops when the instructions fail to advance the game state.

**8.5.28** Reroll
Reroll is a replacement effect. To reroll dice, those dice are rolled again and their result is taken as if it were the first time they were rolled.

**8.5.28a** If a die is rerolled, its original result is considered to never have happened.

**8.5.28b** If an event is modified by two or more reroll effects, those reroll effects occur one by one in the order the event was modified.

**8.5.29** Charge
Charge is a discrete effect. To charge a card, move it from the player's hand to their hero's soul.

**8.5.29a** The player that controls the effect is considered to have charged a card, and the card put into their soul is considered to be charged.

**8.5.29b** Moving a card to a hero's soul from a rule or effect other than charge is not considered charging.

**8.5.30** Distribute
Distribute is a discrete effect. To distribute counters, create the counters if they do not exist, and divide and put them on a specified set of objects.

**8.5.31** Pay
Pay is a discrete effect. To pay an asset-cost, the player spends assets of the specified type and amount.[1.14.2]

**8.5.31a** Pay effects are optional and the affected player can refuse to pay the asset-cost.

**8.5.32** Add (defend)
Add is a discrete effect. To add a card to a chain link as a defending card, move it from its current zone onto that chain link as a defending card.[7.0.5]

**8.5.32a** If an effect would prevent a card from defending on the specified chain link, the defend effect fails and the card is not moved.

**8.5.33** Ignore
Ignore is a replacement effect. To ignore an event or part of an event, after it has been completed, it is considered to never have happened.

**8.5.33a** If an effect is conditional or dependent on the result of an event that is ignored, the ignored part of the event is not considered to have happened.

**8.5.33b** If there are two or more identical parts of an event and the ignore effect does not specify all of those parts, only the specified parts are ignored.

**8.5.33c** If an event is modified by both a reroll and ignore effect, the reroll occurs before its results are ignored.

**8.5.34** Freeze
Freeze is a continuous effect. To freeze an object, that object cannot be played and its abilities cannot be activated for the duration of the effect.

**8.5.34a** The player that controls the effect is considered to have frozen an object, and the object is considered to be frozen. The object can be unfrozen by an effect.[8.5.37]

**8.5.34b** If a freeze effect already applies to an object, a new freeze effect that would apply to that object does not fail.

**8.5.35** Gain (control)
Gain is a discrete effect. To gain control of an object, that player is considered to control the object instead of its previous controller.

**8.5.35a** If the object is equipped, the object will be equipped by the new controller as part of the gain event. If the object cannot be equipped this way, the effect fails.

**8.5.36** Transform
Transform is a discrete effect. To transform an object into a permanent, put the object under the permanent.[3.0.14]

**8.5.36a** The object(s) that are put under the permanent are considered to have transformed into the permanent. The permanent is considered to have transformed from the object(s).

**8.5.36b** If the specified object to transform into exists but is not a permanent, it first becomes permanent, and then the object is put under it.

**8.5.36c** If the specified permanent is a token keyword, create that token, then put the transformed objects under it.[8.6]

**8.5.36d** If the transform involves transforming two or more objects into a permanent, all of those objects must exist and be put under the permanent, otherwise the effect fails and no objects are transformed.

**8.5.37** Unfreeze
Unfreeze is a discrete effect. To unfreeze an object, all existing freeze effects no longer apply to that object.[8.5.34]

**8.5.37a** If an object is unfrozen, all existing freeze effects that apply to an object cease to exist. After the unfreeze event has occurred, the object may be frozen again by new freeze effects.

**8.5.37b** If unfreeze applies to an object that is not frozen, the effect fails.

**8.5.38** Attack (with)
Attack (with) is a targeted discrete effect. To attack a target with a card, the card is added to the queue as an attack. Only attackable objects may be targeted.[1.4.5a]

**8.5.38a** A layer on the stack with a resolution ability that can generate an attack (with) effect is an attack-layer.[1.4.4]

**8.5.38b** If the card does not have the attack subtype, instead an attack-proxy is put into the queue with the card as its attack-source.

**8.5.38c** If the card doesn't exist, nothing is put into the queue and the effect fails.

**8.5.39** Contract
Contract is a continuous effect. To contract a player, the player is given a specified set of actions to complete.

**8.5.39a** The contract starts when the contract effect is first generated and ends when the effect ceases to exist. A player is considered to have completed a contract if they have performed the actions specified by the contract while the effect exists. If another player performs the actions specified by the contract, they are not considered to have completed the contract because they are not the player that is contracted.

**8.5.39b** A contract can be completed any number of times while the effect exists.

**8.5.40** Create (card)
Create is a discrete effect. To create a card in a zone, produce the specified card and put it in that zone.

**8.5.40a** The properties of a created card, specified by name (and pitch if any), are defined by the properties printed on that card.

**8.5.40b** A card that is created does not exist before being created. The created card does not have to be included in a player's card-pool to be created.

**8.5.40c** A card is put into the zone as it is created. Effects that trigger from the card entering the zone trigger as though the card was created first, then entered the zone. If an effect applies to the created card as it is created, it applies to it as it enters the zone.

**8.5.41** Equip
Equip is a discrete effect. To equip an object, put the object into an equipment or weapon zone as a permanent and it becomes equipped to that zone.

**8.5.41a** If no zone is specified, the object may be equipped to any zone determined by its subtype.[3][2.10]

**8.5.41b** An object can only be equipped if it has one of the following subtypes: 1H, 2H, Arms, Chest, Heads, Legs, Off-Hand, or Quiver.

**8.5.41c** An object can only be equipped to a zone if the zone is empty and it is not already equipped to a zone of the same type. If a rule or effect requires an object to be equipped to two or more zones, all of those zones must be empty.

**8.5.41d** If the specified object is a token keyword,[8.6] create that token, then equip it. If the token cannot be created or equipped, the effect fails.

**8.5.41e** If an object cannot be equipped, it does not become a permanent.

**8.5.41f** If an equipped object ceases to exist, it is no longer equipped to any zones.

**8.5.42** Move (counter)
Move is a discrete effect. To move a counter, remove the counter from its current object and put it onto the specified object.[8.5.14][8.5.16]

**8.5.42a** If no specified counter exists or can be moved, no counters are removed from any object or put onto the specified object.

**8.5.43** Awaken
Awaken is a discrete effect. To awaken a double-faced card, its back face becomes its active face.[9.1]

**8.5.43a** If an object is not a double-sided card, its back face is already active, or its back face can otherwise not be made active, the awaken effect fails.

**8.5.44** Pitch
Pitch is a discrete effect. To pitch a card, put it into it's owner's pitch zone and the player gains assets equal to its pitch.[2.8]

**8.5.44a** If the effect instructs the player to pitch two or more cards, all of those cards must exist and be pitched, otherwise the pitch effect fails.

**8.5.45** Clash
Clash is a discrete effect. To clash, the clashing players reveal the top card of their respective decks, and then the player that reveals the card with the greatest {p} value wins the clash.

**8.5.45a** The {p} values of the revealed cards are compared and the player that revealed the card with the greatest {p} value is considered to have won the clash by revealing that card.

**8.5.45b** If a player's revealed card does not have the power property, or they do not reveal a card, any other revealed card with the power property is considered to have greater power.[1.8.7]

**8.5.45c** If none of the players reveals a card with power greater than all other revealed cards, no player is considered to have won the clash.

**8.5.45d** If the heroes specified by the clash do not exist or there are less than two clashing heroes, the clash effect fails.

**8.5.46** Wager
Wager is a continuous effect. To wager a prize with another player, when the chain link of the attack resolves, if the attack has hit, the controller wins the prize, otherwise the other player wins the prize.

**8.5.46a** After the effect is generated, the attack of the wager and the player that controls the effect are considered to have wagered. When the trigger of a wager effect resolves the winner of the wager is determined - if the attack has hit, that attack and the player that controls the effect are considered to have won the wager, otherwise the other player is considered to have won the wager.

**8.5.46b** If the prize is a token, the player that wins creates that token under their control. If there is no prize specified by the effect, the player is simply considered to have won the wager.

**8.5.47** Amp
Amp is a continuous effect. To amp N, the next time an event the player controls would deal arcane damage this turn, instead it deals that much arcane damage plus N.

**8.5.48** Transcend
Transcend is a discrete effect. To transcend, the transcend source is put into its owner's hand with its back-face active.

**8.5.48a** The player that controls the effect is considered to have transcended.

**8.5.49** Exchange
Exchange is a discrete effect. To exchange objects, the objects swap their respective zone, visibility, and control with each other.

**8.5.49a** The swap in zone, visibility, and control for both objects happens simultaneously as a move event. If either object cannot complete the move successfully, the effect fails.

**8.5.49b** If an object is equipped, the object that it will be exchanged with will be equipped as part of the move event. If the object cannot be equipped this way, the effect fails.

**8.5.50** Mark
Mark is a discrete effect. To mark a hero, that hero has the marked condition.[9.3]

**8.5.51** Retrieve
Retrieve is a discrete effect. To retrieve a card, the player may pay {r} to equip the card.

**8.5.51a** The card must exist and be able to be equipped for the player to pay {r}. If the player cannot equip the card, they cannot choose to pay {r}.

**8.5.52** Return to the Brood
Return to the Brood is a discrete effect. To return to the brood, existing become/copy effects that apply to the player's hero cease to exist.

**8.5.53** Give
Give is a discrete effect. To give an object to a player, that player gains control the object.

**8.5.53a** The player that controls the effect is considered to have given.

**8.5.53b** If the object is equipped, the object will be equipped by the new controller as part of the give event. If the object cannot be equipped this way, the effect fails.

**8.5.54** Steal
Steal is a discrete effect. To steal a card, the player gains control of the object.

**8.5.54a** The player that controls the effect is considered to have stolen.

**8.5.54b** If the object is equipped, the object will be equipped by the new controller as part of the steal event. If the object cannot be equipped this way, the effect fails.

**8.5.55** Tap
Tap is a discrete effect. To tap a permanent, change the state of the object from untapped to tapped.

**8.5.55a** If the permanent is already tapped, the effect fails.

**8.5.56** Untap
Untap is a discrete effect. To untap a permanent, change the state of the object from tapped to untapped.

**8.5.56a** If the permanent is already untapped, the effect fails.

**8.5.57** The Crowd Cheers / The Crowd Boos
The crowd cheers/boos is a discrete effect. The player that is cheered/booed is considered to be cheered/booed.

**8.5.57a** If a player is cheered and booed, the are considered both cheered and booed. The effects do not cancel each other out.

**8.5.58** Sharpen
Sharpen is a discrete effect and delayed-triggered effect. To sharpen a card, put a +1{p} counter on it, and then at the beginning of the end phase, remove all +1{p} counters from it.

**8.5.58a** The player is considered to sharpened, and the card is considered to be sharpened.

