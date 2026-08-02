---
id: "1.10"
section_title: "1.10 Game State"
chapter: "01-game-concepts"
chapter_title: "1 Game Concepts"
rule_count: 12
---

# 1.10 Game State

> Chapter: 1 Game Concepts


## 1.10 Game State

**1.10.1** A game state is a moment in the game. The game transitions between states when an event occurs.[1.9] A priority state is a game state where a player would typically receive priority.

**1.10.2** When the game transitions to a new priority state, the following game state actions are performed first:

**1.10.2a** First, if one or more heroes have died, their player loses the game (or the game ends in a draw).[4.5]

**1.10.2b** Second, if one or more living objects in the arena have 0 life total, they are cleared simultaneously as a single event. Living objects that cease to exist are considered to have died.[2.5.1a][3.0.12]

**1.10.2c** Third, if a continuous effect allows a player to look at a card based on location, they may start looking at that card until it is no longer in that location.[8.5.11]

**1.10.2d** Fourth, if the state-condition of a state-based triggered effect is met, the effect triggers. Then, if any triggered-layers have been created, but have not been added to the stack, they are added to the stack. If two or more triggered-layers have been created, then each player in clockwise-order adds their own triggered-layers to the stack, starting with a player chosen by the turn-player.[6.6.6b]

**1.10.2e** Fifth and finally, if the combat chain is open and a rule or effect has closed the combat chain, the Close Step of combat begins.[7.7.2]

**1.10.3** If a player makes an illegal action, or starts to make an action that becomes illegal to complete, the game state is reversed to the legal state before that action started.

**1.10.3a** Triggered effects do not trigger as a result of the action being reversed.

**1.10.3b** Replacement effects cannot replace any event as a result of the action being reversed.

**1.10.3c** If the game state cannot be reversed, as much as possible about the state is reversed and the game continues as though it were the last legal state before the reversal.

