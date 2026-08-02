---
id: "7.7"
section_title: "7.7 Close Step"
chapter: "07-combat"
chapter_title: "7 Combat"
rule_count: 12
---

# 7.7 Close Step

> Chapter: 7 Combat


## 7.7 Close Step

**7.7.1** The Close Step is a game state where the combat chain closes and combat ends. Players do not get priority during the Close Step.

**7.7.2** If a rule or effect causes the combat chain to close, the current step (if any) ends and the Close Step begins. The combat chain closes in the following situations:

**7.7.2a** If, during the Resolution Step, all players pass in succession when the stack is empty and there are no more attacks in the queue , the Close Step begins.[7.6.4]

**7.7.2b** If, at the beginning of the Attack Step, (A) the active-attack or attack-source cannot become a chain link, (B) they cannot become attacking or (C) there are no legal attack-targets; and there are no more attacks in the queue, the Close Step begins.[7.2.2c]

**7.7.2c** If, before damage is calculated during the Damage Step,[7.5.2] the active-attack ceases to exist and there are no more attacks in the queue, the Close Step begins as a game state action.[1.10.2]
Example: Luminaris has the text "… Illusionist auras you control are weapons with 1{p} and "Once per Turn Action -- 0: Attack"." If a Spectral Shield token is activated to attack the opponent, and the token is destroyed before the Damage Step, the activated attack will also cease to exist, and the Close Step will begin.

**7.7.2d** If an effect closes the combat chain, the Close Step begins as a game state action.[1.10.2]

**7.7.3** First, the "combat chain closes" event occurs and effects that trigger from the combat chain closing are triggered. All attacks, attack-layers, and reactions are cleared from the stack and queue.

**7.7.4** Second, layers on the stack resolve and game state actions are performed as if all players are passing priority in succession.[1.10.2]

**7.7.5** Third, when the stack is empty, all permanents remaining on the combat chain return to their respective zones - equipped permanents return to their respective equipped zones. Any other permanent returns to the permanent zone.

**7.7.6** Fourth, all remaining objects on the combat chain are cleared.[3.0.12]

**7.7.7** Fifth and finally, the combat chain closes. Effects that last for "the/this combat chain" end. The Close Step ends and the Action Phase continues.

