---
id: "4.4"
section_title: "4.4 End Phase"
chapter: "04-game-structure"
chapter_title: "4 Game Structure"
rule_count: 11
---

# 4.4 End Phase

> Chapter: 4 Game Structure


## 4.4 End Phase

**4.4.1** Players do not get priority during the End Phase.

**4.4.2** First, the "beginning of the end phase" event occurs and effects that trigger at the beginning of the end phase are triggered. Layers on the stack resolve and game state actions are performed as if all players are passing priority in succession until the stack is empty..[1.10.2]

**4.4.3** Second, the end-of-turn procedure occurs. After each step in the end-of-turn procedure, if a triggered effect has triggered, the triggered-layers are added to the stack; then layers on the stack resolve and game state actions are performed as if all players are passing priority in succession until the stack is empty. The end-of-turn procedure happens in the following order:

**4.4.3a** All allies' life totals are reset to their base life, modified by any counters on the object.

**4.4.3b** The turn-player may put a card from their hand face-down into an empty arsenal zone they own.

**4.4.3c** Each player puts all cards in their pitch zone (if any) on the bottom of their deck in any order.[8.5.15] The order cards are put on the bottom of the deck this way is hidden information.

**4.4.3d** The turn-player untaps all permanents they control. [1.3.3b][8.5.56]

**4.4.3e** All players lose all action points and resource points.

**4.4.3f** The turn-player draws cards until the number of cards in their hand is equal to their hero's intellect {i}. If it is the first turn of the game, all other players draw cards until the number of cards in their hand is equal to their hero's intellect {i}. If a player already has at least that many cards in their hand, they do not draw any cards this way.[8.5.6]

**4.4.4** Third and finally, the turn ends. Effects that last until the "until end of turn" and "this turn" end. The next player in clockwise order becomes the new turn-player.[1.1.6] The new turn-player begins their Start Phase.

