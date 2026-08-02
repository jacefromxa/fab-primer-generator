---
id: "1.7"
section_title: "1.7 Abilities"
chapter: "01-game-concepts"
chapter_title: "1 Game Concepts"
rule_count: 31
---

# 1.7 Abilities

> Chapter: 1 Game Concepts


## 1.7 Abilities

**1.7.1** An ability is a property of an object that influences the game by generating effects or by creating a layer on the stack that resolves and generates effects. The base abilities of a non-token card are determined by its rules text.[2.12] The base abilities of a token card, macro, or non-card layer are defined by a rule, or the effect or ability that created it.

**1.7.1a** The source of an ability is the card or token that has that ability. The source of an ability of an activated-layer or triggered-layer is the same as the source of the ability that created that layer. Activated-layers and triggered-layers exist independently of their source - if the source of an activated-layer or triggered-layer ceases to exist, it does not prevent the resolution of that layer.

**1.7.1b** The controller of an activated-layer is the player who activated its source. The controller of a triggered-layer is the player who controlled its source when it triggered - if the source has no controller, the controller of the triggered-layer is player who owns the source.

**1.7.2** If an object has an ability as a property, it is considered a card with that ability. If the ability is a base ability, it is considered a card with that base ability.
Example: Torrent of Tempo has the text "When this hits, it gets go again." Torrent of Tempo is not a card with base go again. Until Torrent of Tempo hits, it is not a card with go again - once Torrent of Tempo hits and the triggered-layer resolves, Torrent of Tempo will be a card with go again, but still not a card with base go again.

**1.7.3** There are three categories of abilities: activated abilities, resolution abilities, and static abilities. An ability is categorized based on how it generates effects.

**1.7.3a** Activated abilities can be activated by a player to put an activated-layer on the stack.[5.2]

**1.7.3b** Resolution abilities generate effects when a layer with the ability resolves on the stack.[5.3]

**1.7.3c** Static abilities simply generate effects.[5.4]

**1.7.4** An activated ability can only be activated when it is functional. A resolution or static ability only generates its effects when it is functional. An ability is functional when its source is public and in the arena; otherwise, it is non-functional, with the following exceptions:

**1.7.4a** An ability of a non-permanent defending card[7.0.5] is non-functional unless the ability is an activated ability that specifies it can be activated when the card is defending, a triggered ability with a trigger condition that includes the card defending, or a static ability that is stated as an exception.
Example: Rally the Rearguard has the text "Once per Turn Instant -- Discard a card: This gets +3{d}. Activate this only while this is defending," which is functional when it is a non-permanent defending card because the activated ability states it can only be activated when the card is defending.

**1.7.4b** An activated ability is functional if its cost can only be paid, or it explicitly specifies it can be activated, when the source is private or outside the arena, and the source meets that condition.[5.2.4]
Example: Mighty Windup has the text "Instant -- Discard this: Create a Might token," which is functional when it is in the owner's hand because the cost can only be paid when Mighty Windup is in the owner's hand.
Example: Guardian of the Shadowrealm has the text "Action -- {r}{r}: Return this to your hand. Active this ability only while this card is in your banished zone," which is functional when it is face-up in the owner's banished zone.

**1.7.4c** A resolution ability is functional when its source object resolves as a layer on the stack, otherwise, it is non-functional.[5.3]
Example: Sigil of Solace has the text "Gain 3{h}," which is a resolution ability that is functional as the card resolves as a layer on the stack to produce its effect.

**1.7.4d** A meta-static ability is functional outside the game.[5.4.3]
Example: The Specialization keyword is a meta-static ability that prevents the player from including the card in their deck if the specialization does not match their hero card's first name, which is functional outside the game.

**1.7.4e** A play-static ability is functional when its source is public in any zone and when it is played.[5.4.4]
Example: Ghostly Visit has the text "You may play this from your banished zone," which is a play-static ability that is functional when playing Ghostly Visit, because it affects the rules of how it is allowed to be played.

**1.7.4f** A property-static ability is functional when its source is in any zone or outside the game.[5.4.5]
Example: The {p} and {d} of Mutated Mass are defined by a property-static ability which is functional at all times, based on the current total number of different costed cards in the pitch zone in the current game state.

**1.7.4g** A while-static ability is functional when its while-condition is met.[5.4.7]
Example: Yinti Yanti has the text "While this is defending and you control an aura, this gets +1{d}," which is a while-static ability that is functional when it is a non-permanent defending card because it has a while-condition that is met when the card is defending.

**1.7.4h** A static ability is functional when its source resolves as a layer on the stack and/or as its source enters the arena.
Example: Conduit of Frostburn has the text "The next card you play this turn with an effect that deals arcane damage gets 'When this deals arcane damage to a hero," which gives a card a static ability that is functional when its source resolves as a layer on the stack.

**1.7.4i** A triggered-static ability with a triggered condition where its source's origin is outside the arena, or a triggered condition which can typically only be met when its source is outside the arena, is functional when that condition is met.
Example: Back Alley Breakline has the text "When an activated ability or action card effect puts this face-up into a zone from your deck, gain 1 action point," which is a triggered-static ability that is functional when an activated ability or action card effect puts it into that zone from the deck.
Example: Unexpected Backhand has the text "When you win a clash revealing this, deal 1 damage to the other hero." which is a triggered-static ability that is functional when a player reveals Unexpected Backhand from their deck and they win clash.

**1.7.4j** A static ability, with a replacement effect with a condition where  its source is moves zones, or a condition which can typically only be met when its source is outside the arena, is functional when that condition is met.
Example: Drone of Brutality has the text "If this would be put into your graveyard from anywhere, instead put it on the bottom of your deck," which is a static ability with a replacement effect that is functional when Drone of Brutality would be moved to the graveyard zone.
Example: Overturn the Results has the text "If you would fail to win a clash revealing this, instead you win the clash and the crowd boos you." which is a static ability with a replacement effect that is functional when a player reveals Overturn the Results their deck and they lose the clash.

**1.7.5** A modal ability is a choice of modes, where each mode is a base ability the source could have. A modal ability typically contains the phrase "choose [X] [CONDITIONS?]; [MODES]" where X is a cardinal number or a description of the number of modes to choose, CONDITIONS (if any) specifies one or more conditions for selecting modes, and MODES is a list of modes that can be selected.

**1.7.5a** Modes of the source are declared as the source is added as a layer on the stack.[5.1.4][6.6.6a]

**1.7.5b** If the modal ability allows the player to select two or more modes, they cannot select the same mode more than once, unless specified by the ability. If the player may select more modes than are available, they can only select a maximum of the available modes. If two or more modes are selected, the order of those modes are determined by the order they are listed by the ability.
Example: Art of War has the text "Choose 2;" followed by four modal options. Because the ability does not state that the player can choose the same option more than once, two distinct modes must be selected.

**1.7.5c** If the same mode is selected more than once, the modes are considered separate and do not create a multi-event.[1.9.2] If the mode contains a targeted effect, the same target(s) may be selected for each time the mode is selected.
Example: Blood on Her Hands has the text "Target 1H weapon gets +1{p} while attacking this turn," which is a mode that can be selected more than once. As a targeted effect, the player may target the same 1H  weapon each time it is chosen as a mode.

**1.7.5d** Once the modes of a modal ability have been selected, those modes determine the base abilities of the source for rules and effects. If no modes for the source have been selected it is considered to not have any of those modes as base abilities.

**1.7.5e** If the number or the availability of modes is affected by a conditional or an undetermined parameter, the conditional or parameter is evaluated at the time the modes are selected.
Example: Sacred Art: Undercurrent Desires has the text "If you've played another blue card this turn, choose 3. Otherwise, choose 1;" The number of modes is determined at the time Sacred Art: Undercurrent Desires is played, and the modes are selected, not when it resolves.

**1.7.6** A connected ability pair is a pair of abilities where the parameters and/or events of one connected ability (leading ability) are specifically referred to by the effect(s) of the other connected ability (following ability).
Example: Reckless Swing has the text "As an additional cost to play this, discard a random card," which is a leading play-static ability that requires the player to discard a card, and "If the discarded card has 6 or more {p}, deal 2 damage to the attacking hero," which is a following resolution ability with an effect that directly refers to the card discarded from the event generated by an effect in the leading ability.

**1.7.6a** An ability can be part of one or more connected ability pairs. An ability can be both a leading and following ability for different connected ability pairs.

**1.7.6b** If a following ability cannot refer to the parameters and/or events of the leading ability, or if there are no parameters and/or events to refer to, the relevant effects of the following ability fail.

**1.7.6c** If an effect adds a connected ability pair (both the leading and following abilities) to an object, they are connected on that object and the added following ability will only refer to the added leading ability. If only one of the abilities is added, or both abilities are added by separate effects, then they are not connected on the object they are added to.

**1.7.7** The abilities of an object can be modified.

