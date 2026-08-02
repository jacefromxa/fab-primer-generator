---
id: "1.9"
section_title: "1.9 Events"
chapter: "01-game-concepts"
chapter_title: "1 Game Concepts"
rule_count: 12
---

# 1.9 Events

> Chapter: 1 Game Concepts


## 1.9 Events

**1.9.1** An event is a change in the game state produced by the resolution of a layer, the result of an effect, a transition of turn phase or combat step, or an action taken by a player. An event may involve physically changing the game state through one or more instructions - it can be modified by replacement effects[6.4] and can trigger triggered effects.[5.5]

**1.9.1a** If an event comprises an instruction that involves elements outside the game, that event cannot be modified by replacement effects or trigger triggered effects within the game, unless the event directly interacts with the game.
Example: Go Bananas has the text "Open and reveal a booster pack of Flesh and Blood and put all cards with the chosen name into your hand," which creates a 'reveal' event and a 'put' event as part of its resolution. The 'reveal' event only operates outside of the game, so any replacement effects and triggered effects within the game do not interact with it.  The 'put' event directly interacts with the game by putting an object into a game zone, so replacement effects and triggered effects within the game may interact with it.

**1.9.1b** If an event comprises an instruction to do nothing, the event does not occur. It cannot be modified by replacement effects and does not trigger effects.
Example: Blazing Aether has the text "Deal X arcane damage to target hero, where X is the amount of arcane damage you have dealt to that hero this turn." If the player has dealt 0 arcane damage this turn, the resolution of Blazing Aether produces an event that deals 0 arcane damage. Because dealing 0 arcane damage is an instruction to do nothing, it simply does not occur. It cannot be modified to deal more arcane damage by replacement effects, and it does not trigger effects for dealing arcane damage.

**1.9.1c** If an event comprises an instruction where failure cannot be verified by an opponent based on the current game state, that player may choose to fail to complete that instruction. If they do, the event simply fails as if that instruction cannot be completed.
Example: Moon Wish has the text "When this hits, search your deck for a card named Sun Kiss." The opponent cannot verify that a Sun Kiss is in the player's because the deck is private to the player, so the player may choose to fail to find a card named Sun Kiss even if there is one in their deck.

**1.9.2** A multi-event is a collection of two or more individual events that involve performing the same or similar instructions.
Example: Tome of Harvests has the text "Draw 3 cards," which is an effect that produces a multi-event that involves drawing a card three times. Each draw is performed as an individual event: draw a card, draw a card, draw a card.
Example: Trounce has the text "If a hero wins both clashes, they create a Gold, Might, and Vigor token," which is a multi-event that involves creating 3 tokens. Each creation is performed as an individual event: create a Gold token, create a Might token, create a Vigor token.

**1.9.2a** If a triggered effect triggers from a multi-event, it does not trigger again for any of the individual events of that multi-event.
Example: Valda Brightaxe, has the text "Whenever an opponent draws 1 or more cards," which is a triggered effect that would trigger once on a multi-event of drawing one or more cards, but would not then trigger on each individual event of drawing a single card from that multi-event.

**1.9.2b** If a replacement effect replaces a multi-event, it does not replace any of the individual events of that multi-event.
Example: Mordred Tide has the text "Until end of turn, if you would create one or more Runechant tokens, instead create that many plus 1," which replaces the multi-event that creates X Runechant tokens with a multi-event that creates X+1 Runechant tokens. It does not then replace each of the X individual "create a Runechant token" event with "create 2 Runechant tokens."

**1.9.2c** If an event involves two or more players performing an instruction, it is a multi-event where each player performs that instruction in clockwise order as an individual event, starting with the turn-player.[1.1.6] If the event was produced by an effect, each player performs that instruction starting with the controller of the effect instead.
Example: This Round's on Me has the text "Each hero draws a card," which when resolved produces a multi-event that instructs each player to draw a card. This starts with the player who controls This Round's on Me as it resolves on the stack.

**1.9.3** A named-event is a event or collection of events which is named according to the keyword effect that produced it.[8.5]
Example: Discard is a named-event which is otherwise identical to a move event - moving a card from the player's hand to their graveyard.

**1.9.3a** If a replacement effect modifies an event as part of a named-event, but it does not modify the named-event as a whole, the named-event retains its name.
Example: Mark of the Beast has the text "If this would be put into your graveyard from anywhere, instead banish it." If Mark of the Beast would be discarded, the replacement effect modifies the move event to become a banish event, but it does not affect the named-event as a whole. Mark of the Beast would leave the hand and be put into the banished zone as a discard and a banish, triggering any effects that are conditional on those respective events occurring.

**1.9.3b** If a named-event cannot occur, then none of the events that comprise the named-event occur. If the events that comprise the named-event cannot occur, then named-event is not considered to have occurred.
Example: Opt 1 is a named-event for collection of two other events: look at the top card of the deck, and put the top card on the top or bottom of the deck. If there are no cards in a player's deck, both the look and put events fail to occur, so the opt named-event as a whole fails to occur.

