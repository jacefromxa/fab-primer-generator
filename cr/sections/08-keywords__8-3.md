---
id: "8.3"
section_title: "8.3 Ability Keywords"
chapter: "08-keywords"
chapter_title: "8 Keywords"
rule_count: 88
---

# 8.3 Ability Keywords

> Chapter: 8 Keywords


## 8.3 Ability Keywords

**8.3.1** Attack
Attack is a static ability. A layer with the attack ability is an attack-proxy.

**8.3.1a** When an attack-proxy resolves on the stack, it and its source move onto the combat chain as a chain link.[7.2.2b]

**8.3.1b** If attack-proxy is added to the stack, the combat chain opens (if it is closed) and the Layer Step of combat begins.[7.1]

**8.3.1c** To add an attack-proxy onto the stack, a legal attackable target must be declared as the target of the attack.[1.4.5a]

**8.3.2** Battleworn
Battleworn is triggered-static ability that means "When the combat chain closes, if this defended, put a -1{d} counter on it."

**8.3.3** Blade Break
Blade Break is a triggered-static ability that means "When the combat chain closes, if this defended, destroy it."

**8.3.4** Dominate
Dominate is a static ability that means "This can't be defended by more than one card from hand."

**8.3.4a** If an attack with dominate is currently defended by a card from hand, an additional card cannot be added as a defending card to the attack's chain link if the card comes from a player's hand.[5.3.2b][8.5.32]

**8.3.4b** If an attack with dominate is currently defended by a card from hand on the activate chain link, defense reaction cards cannot be played from hand.[7.4.2c]

**8.3.4c** If an attack is defended by two or more cards from hand and then the attack gains dominate, no cards are retroactively removed from defending.

**8.3.5** Go again
Go again is a special resolution ability that means "Gain 1 action point."

**8.3.5a** If go again is an ability of a non-attack layer on the stack, the controlling player gains 1 action point after all other resolution abilities have resolved.[5.3.5]

**8.3.5b** If go again is an ability of an attack on the active chain link, the controlling player gains 1 action point at the beginning of the Resolution Step of combat.[7.6.2]

**8.3.5c** An object cannot have more than one "go again" ability. If an effect would give the "go again" ability to an object that already has the "go again" ability, then that part of the effect fails.

**8.3.6** Legendary
Legendary is a meta-static ability that means "You may only have 1 of this in your constructed deck."

**8.3.7** Specialization
Specialization is a meta-static ability. Specialization is written as "[HERO] Specialization" which means "You may only have this in your deck if your hero is [HERO]," where HERO is the moniker of the player's hero card.[2.7.3]

**8.3.8** Arcane Barrier
Arcane Barrier is a static ability. Arcane Barrier is written as "Arcane Barrier N" which means "If you would be dealt arcane damage, you may pay N{r} to prevent N of that damage."

**8.3.9** Boost
Boost is an optional additional-cost play-static ability that means "As an additional cost to play this, you may banish the top card of your deck. If you do, if it's a Mechanologist card, this gets go again."

**8.3.9a** If a player pays the additional cost to play a card with boost, the player is considered to have boosted and the played card is considered to have been boosted, even if the banished card is not a Mechanologist card.

**8.3.9b** A player cannot boost if they cannot pay the additional cost of banishing the top card of their deck.

**8.3.10** Temper
Temper is a triggered-static ability that means "When the combat chain closes, if this defended, put a -1{d} counter on it, then destroy it if it has zero {d}."

**8.3.11** Blood Debt
Blood Debt is a triggered-static ability. Blood debt means "While this is in your banished zone, at the beginning of your end phase, lose 1{h}."

**8.3.11a** Blood debt only triggers if its source is public in the banished zone at the beginning of the owner's end phase.

**8.3.12** Mentor
Note: As of 2022, the mentor ability has been superseded by the Mentor type[8.1.10]

**8.3.13** Phantasm
Phantasm is a triggered-static ability that means "Whenever this is defended by a non-Illusionist attack action card with 6 or more {p}, destroy this."

**8.3.13a** If an attack with Phantasm is being defended by a non-Illusionist attack action card that has the power property with a value of 6 or more, then the state-condition is met and a triggered-layer is put on the stack. When the triggered-layer resolves, if the trigger's event-condition is still met, the attack is destroyed.

**8.3.13b** If an attack is destroyed by phantasm before damage for its chain link has been calculated, the combat chain closes.[7.7.2] If an attack is destroyed by phantasm after damage for its chain link has been calculated, the combat chain does not close.

**8.3.14** Spectra
Spectra is a static ability and a triggered-static ability that respectively mean "This can be attacked." and  "When this becomes the target of an attack, destroy this."

**8.3.14a** An object with Spectra can be the target of an attack, even if it is not a living object.[1.4.5a]

**8.3.14b** When an object with Spectra becomes the target of an attack, a triggered-layer is put on the stack. When the triggered-layer resolves, the object with Spectra is destroyed. If there are not other legal attack-targets, the combat chain closes.[7.7.2]

**8.3.15** Spellvoid
Spellvoid is a static ability. Spellvoid is written as "Spellvoid N" which means "If you would be dealt arcane damage, you may destroy this to prevent N of that damage."

**8.3.15a** If the controlling player cannot destroy the object with Spellvoid, they cannot apply the optional prevention effect.

**8.3.16** Essence
Essence is a meta-static ability. Essence is written in the format "Essence of [SUPERTYPES]" which means "You may have [SUPERTYPES] cards in your deck, as though your hero had those supertypes," where SUPERTYPES is a list of one or more supertypes.[2.11]

**8.3.17** Fusion
Fusion is an optional additional-cost play-static ability. Fusion is written as "[SUPERTYPES] Fusion" which means "As an additional cost to play this, you may reveal (a/an) [SUPERTYPES] card(s) from your hand," where SUPERTYPES is a list of one or more supertypes.[2.11]

**8.3.17a** If a player pays the additional cost to play a card with fusion, the player is considered to have fused those supertypes and the played card is considered to have been fused.

**8.3.17b** A player cannot fuse if they cannot pay the additional cost of revealing the card(s) with the specified supertypes from their hand.

**8.3.17c** A player may only reveal up to one card for each of the supertypes listed. A single card may be revealed for one or more different supertypes.

**8.3.17d** If the list specifies "and," the player must reveal cards with all of the supertypes in the list. If the list specifies "and/or," the player must reveal cards with at least one of the supertypes on the list.

**8.3.18** Heave
Heave is a hidden triggered ability. Heave is written as "Heave N" which means "While this is in your hand, at the beginning of your end phase, you may pay N{r} and put this face-up into your arsenal. If you do, create N Seismic Surge tokens."

**8.3.18a** If a player pays the cost to pay the resource point cost and put the card with Heave face-up into their arsenal, the player is considered to have heaved and the card is considered to have been heaved.

**8.3.18b** A player cannot heave if they cannot pay the resource point cost or put the card with Heave face-up into their arsenal.

**8.3.19** Quell
Quell is a static ability. Quell is written as "Quell N" which means "If you would be dealt damage, you may pay N{r} to prevent N of that damage. If you do, destroy this at the beginning of the end phase."

**8.3.20** Ward
Ward is a static ability. Ward is written as "Ward N" which means "If you would be dealt damage, destroy this to prevent N of that damage."

**8.3.21** Ephemeral
Ephemeral is a meta-static ability and a static ability that respectively mean "You can't start the game with this in your deck." and "If this would be put into a graveyard from anywhere, instead it ceases to exist."

**8.3.21a** A player cannot include a card with Ephemeral in their card-pool.[1.1.3]

**8.3.21b** A card that ceases to exist from Ephemeral is removed from the game. A card that is removed from the game has no further interaction with the rules and effects in the game.

**8.3.22** Overpower
Overpower is a static ability that means "This can't be defended by more than one action card."

**8.3.22a** If an attack with overpower is currently defended by an action card, an additional action card cannot be added as a defending card to the attack's chain link..[8.5.32]

**8.3.22b** If an attack is defended by two or more action cards and then the attack gains overpower, no cards are retroactively removed from defending.

**8.3.23** Piercing
Piercing is a static ability. Piercing is written as "Piercing N" which means "If this is defended by an equipment, it gets +N{p}."

**8.3.24** Stealth
Stealth is an ability that means nothing.

**8.3.25** Mirage
Mirage is a triggered-static ability that means "When this is defending a non-Illusionist attack with 6 or more {p}, destroy this."

**8.3.26** Pairs [with OBJECT]
Pairs is a static ability that means "Equip this only with an OBJECT.", where OBJECT is 1 or more object identities.

**8.3.26a** A card with pairs can only be equipped to a zone owned by a player if the player already has an OBJECT equipped, or if an OBJECT is being equipped as part of the same event.

**8.3.27** Rune Gate
Rune Gate is a play-static ability that means "If you control Runechants equal to or greater than this's {r} cost, you may play it from your banished zone without paying its {r} cost."

**8.3.27a** If a player plays a card from their banished zone using rune gate, they are considered to have rune gated, and the card is considered to be rune gated.

**8.3.28** Ambush
Ambush is a while-static ability that means "While this is in your arsenal, you may defend with it."

**8.3.29** Crank
Crank is a static ability that means "As this enters the arena, you may remove a steam counter from it. If you do, gain an action point."

**8.3.29a** If a player removes a steam counter using crank, they are considered to have cranked, and the card is considered to be cranked.

**8.3.30** Modular
Modular is a static ability that means "This may be equipped to any of your equipment zones. It has the subtype of the zone it's equipped to."

**8.3.30a** The equipment zones are Arms, Chest, Head, and Legs.

**8.3.30b** A card can only be equipped to its owner's equipment zones with Modular.

**8.3.30c** A card with modular does not have any of the equipment subtypes until it is equipped to a zone.

**8.3.31** Protect
Protect is a static ability that means "You may defend any hero attacked by an opponent with this."

**8.3.31a** If a player defends with a card with protect, they and the card are considered to have protected.

**8.3.32** Scrap
Scrap is a play-static ability that means "As an additional cost to play this, you may banish an item or equipment from your graveyard."

**8.3.32a** If a player pays the additional cost to play a card with scrap, the player is considered to have scrapped, and the banished card is considered to have been scrapped.

**8.3.32b** A player cannot scrap if they cannot pay the additional cost of banishing an item or equipment from their graveyard.

**8.3.33** Beat Chest
Beat Chest is a play-static ability that means "As an additional cost to play this, you may discard a card with 6 or more {p}."

**8.3.33a** If a player pays the additional cost to play a card with beat chest, the player is considered to have beaten chest.

**8.3.33b** A player cannot beat chest if they cannot pay the additional cost of discarding a card with 6 or more {p}.

**8.3.34** Guardwell
Guardwell is a static ability that means "When the combat chain closes, if this defended, put -1{d} counters on it equal to its {d}."

**8.3.35** Universal
Universal is a while-static ability that means "While in any zone, it is the same class as your hero."

**8.3.36** Cloaked
Cloaked is a static ability that means "Equip this face-down."

**8.3.37** Arcane Shelter
Arcane Shelter is a static ability. Arcane Shelter is written as "Arcane Shelter N" which means "If you would be dealt arcane damage, destroy this to prevent N of that damage."

**8.3.38** Meld
Meld is a static ability that means "You may pay twice the base cost of this to play both halves of this."

**8.3.38a** If a player chooses to pay the alternative cost to play a card with meld, the player is considered to have melded and the card is melded. The card remains melded until it ceases to exist.

**8.3.38b** Meld sets the asset-cost of a card before increases and decreases are applied. ([5.1.6])

**8.3.38c** A melded card has the properties of both of its sides on a split-card[9.2]: both names, and the combination of its abilities, supertypes, types, and subtypes. If melded card is not a split-card, it is unaffected by meld.

**8.3.39** Perched
Perched is a static ability that means "This can be equipped in addition to a 2H weapon. This can't be attacked while it's equipped."

**8.3.39a** A card with perched may be equipped to, and occupy, a weapon zone that a two-hander weapon is already equipped to but does not occupy; otherwise, a card with perched cannot be equipped if the player does not have an empty zone to equip to.

**8.3.39b** A card with perched cannot be equipped unless it has a subtype that allows it to be equipped to a specific zone.

**8.3.39c** A equipped card with perched cannot be the target of an attack, but it may be the target of other non-attack effects.

**8.3.40** Unlimited
Unlimited is a meta-static ability that means "You may have any number of this card in your deck."

**8.3.41** Watery Grave
Watery Grave is a triggered-static ability that means "When this is put into your graveyard from the arena, turn it face-down."

**8.3.42** Suspense
Suspense is a static ability and two triggered-static abilities that means "This enters the arena with 2 suspense counters," "At the start of your turn, remove a suspense counter from this," and "When this has no suspense counters, destroy it."

**8.3.43** Fragment
Fragment is a triggered-static ability that means "Whenever a card with 2 or more {d} defends this, this gets -2{p}."

