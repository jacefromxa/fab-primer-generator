---
id: "7.2"
section_title: "7.2 Attack Step"
chapter: "07-combat"
chapter_title: "7 Combat"
rule_count: 11
---

# 7.2 Attack Step

> Chapter: 7 Combat


## 7.2 Attack Step

**7.2.1** The Attack Step is a game state where an attack is put on the combat chain as a chain link and becomes attacking before any defending cards are declared.

**7.2.2** First, the next attack moves from the queue onto the combat chain as a chain link.[7.0.3] Attacking objects on a chain link remain attacking until they leave the combat chain.
Note: Attacks with resolution abilities that generate discrete effects printed before 2021 have received an errata that corrects them to be triggered effects that trigger when the attack becomes attacking.

**7.2.2a** If the attack is an attack-card, it moves onto the combat chain as a chain link. The attack-card is the active-attack and becomes attacking.
Example: Head Jab is an attack action card. After the Head Jab resolves, it moves as an attack-card onto the combat chain as a chain link, and it is considered the active-attack.

**7.2.2b** If the attack is an attack-proxy, the attack and its attack-source move onto the combat chain as the chain link. The attack-proxy is the active-attack and the attack-source becomes attacking. If the attack-source was on a previous chain link, the attack-proxy on that chain link ceases to exist.[1.4.3c]
Example: Bone Basher is a one-handed weapon with an attack activated ability. After an attack-proxy of Bone Basher resolves, the attack-proxy and Bone Basher move onto the combat chain as a chain link, and the attack-proxy is considered the active-attack.

**7.2.2c** If (A) the active-attack or attack-source cannot move to the combat chain as a chain link, (B) the active-attack or attack-source cannot become attacking, or (C) the attack does not have any legal attack-targets[1.4.5], instead the attack is cleared from the queue. If there is another attack in the queue, the Attack Step begins again with that attack, otherwise the Close Step begins.[7.7]
Example: Spectra is a keyword that means "This can be attacked" and  "When this becomes the target of an attack, destroy this." If a permanent with Spectra is the only target of an attack, it ceases to exist before the Attack Step and is no longer a legal attack-target, so the attack is cleared from the queue. If there are no other attacks in the queue, the combat chain closes.
Example: Kabuto of Imperial Authority has the text "opponents can't attack with weapons." If the attack is a weapon attack-proxy, its attack-source (the weapon) cannot become attacking, so the attack-proxy is cleared from the queue. If there are no other attacks in the queue, the combat chain closes.

**7.2.3** Third, the "attack" event occurs and effects that trigger from attacking are triggered.
Example: The attack is Dread Triptych. The abilities "When this attacks, if you've played a non-attack action card this turn, create a Runechant token." and "When this attacks, if you've dealt arcane damage this turn, create a Runechant token." trigger and are added as separate triggered-layers on the stack.

**7.2.3a** The controller of the active-attack and their hero become the "attacking hero" until the active chain link resolves or the combat chain closes. If an effect of a source on the chain link refers to the attacking hero, it refers to that hero until the combat chain closes.

**7.2.3b** The controller of the attack-target and their hero become the "defending hero" until the active chain link resolves or the combat chain closes. If an effect of a source on the chain link refers to the defending hero, it refers to that hero until the combat chain closes.
Example: Exude Confidence has the text "If this isn't defended by a card with greater or equal {p}, the defending hero can't play or activate instants and defense reactions," which is an effect that refers to the defending hero of the chain link where Exude Confidence the active-attack. If the next attack has a different attack-target, Exude Confidence's effect will still refer to that hero.

**7.2.4** Fourth, the turn-player gains priority.

**7.2.5** Fifth and finally, when the stack is empty and all players pass in succession, the Attack Step ends and the Defend Step begins.

