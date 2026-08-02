---
id: "1.2"
section_title: "1.2 Objects"
chapter: "01-game-concepts"
chapter_title: "1 Game Concepts"
rule_count: 19
---

# 1.2 Objects

> Chapter: 1 Game Concepts


## 1.2 Objects

**1.2.1** An object is an element of the game with properties[2] and located in a zone[3] or a player's inventory.[4.1.6] Cards, attacks, macros, and layers are objects.

**1.2.1a** The owner of an object is the same as the card, macro, or layer that represents it, otherwise it has no owner.

**1.2.1b** The controller of an object is the same as the card, macro, or layer that represents it. An object does not have a controller if it is not in the arena or on the stack.

**1.2.2** An object has one or more object identities that can be referred to. Rules in this document and effects typically describe objects using their object identity as the noun.
Example: Lunging Press has the text "Target attack action card gets +1{p}," which identifies the target of the effect, using the "card" object identity as the noun.

**1.2.2a** An object has the object identity "object."

**1.2.2b** An object with a name property and/or moniker has the object identity of that name and/or moniker.[2.7]
Example: Vow of Vengeance has the text "… Mark target Arakni," which identifies an object using the name "Arakni" as an object identity.

**1.2.2c** A card has the object identity of its traits, types, and subtypes, except for the subtype attack.
Example: Ironsong Determination has the text "Target weapon gets +1{p} and dominate until end of turn," which identifies an object using the type "weapon" as an object identity.

**1.2.2d** An attack-card, attack-proxy, or attack-layer has the object identity "attack."[1.4]
Example: Oath of the Arknight has the text "Your next Runeblade attack this turn gets +3{p}," which identifies either a Runeblade attack action card on the stack, or attack-proxy created by a Runeblade source, or an attacking Runeblade object; using "attack" as an object identity.

**1.2.2e** A card has the object identity "card."

**1.2.2f** A permanent has the object identity "permanent."[1.3.3]

**1.2.2g** An activated-layer has the object identity "activated ability."

**1.2.2h** A triggered-layer has the object identity "triggered effect."

**1.2.3** Last known information about an object is a snapshot of the state of an object immediately before it ceased to exist.

**1.2.3a** If a rule or effect requires information about a specific object that no longer exists, instead it uses last known information about that object to fulfil that requirement. Otherwise, if a rule or effect does not specifically refer to that object, last known information is not used.
Example: Midas Touch has the text "Destroy target ally. Its controller creates Gold tokens equal to its cost." If  the ally is destroyed by Midas Touch, or  the ally ceases to exist before Midas Touch resolves, last known information about the targeted ally is used to determine the player that controlled the ally and the ally's cost. In both cases the controller creates gold equal to the cost.
Example: Endless Arrow has the text "When this hits, put it into its owner's hand." If Endless Arrow is put into the player's hand, the chain link of Endless Arrow then holds the last known information about the card. If the card had go again before it was put into hand, the player would still gain an action point when the chain link resolves.

**1.2.3b** Last known information about an object includes its state, counters, parameters, history, and effects applied to that object at the time immediately before it ceased to exist.
Example: Auric Shards has the text "When this enters the arena, up to 1 target attack with fragment gets +1{p}. If this has a holo counter, instead the attack gets +4{p}." If Auric Shards with a holo counter ceases to exist before the triggered-layer resolves, it will still met the condition for the effect as last known information is used to determine that it had a holo counter on it.

**1.2.3c** Last known information about an object is immutable - it cannot be altered. Rules and effects that would modify the object that no longer exists do not modify the last known information about an object; this may cause effects to fail.
Example: Luminaris has the text "If there is a yellow card in your pitch zone, your Illusionist attacks get go again." If you controlled an Illusionist attack as a chain link on the combat chain, but it was removed, and then you put a yellow card in your pitch zone to meet Luminaris' condition, the chain link does not have go again because the last known information about the attack cannot be altered.

**1.2.3d** Last known information about an object is not an object itself - it is not a legal target for rules and effects.

**1.2.4** Card and macro objects are the source of abilities, effects, non-card layers, and attack-proxies.
Example: Oasis Respite has the text "Prevent the next 4 damage that would be dealt to target hero this turn by a source of your choice." Only cards or macros can be declared as the source for Oasis Respite's effect. Any damage that would be dealt by the chosen source may be subject to the prevention effect.

