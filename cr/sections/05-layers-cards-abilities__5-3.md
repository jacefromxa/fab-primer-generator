---
id: "5.3"
section_title: "5.3 Resolution Abilities & Resolving Layers"
chapter: "05-layers-cards-abilities"
chapter_title: "5 Layers, Cards, & Abilities"
rule_count: 18
---

# 5.3 Resolution Abilities & Resolving Layers

> Chapter: 5 Layers, Cards, & Abilities


## 5.3 Resolution Abilities & Resolving Layers

**5.3.1** A resolution ability is an ability that generates effects when its source resolves as a layer on the stack. If the stack is not empty and all players pass in succession, the top layer of the stack resolves, except for attacks. When a layer resolves it does so in the following order: Check resolution, Static effects, Layer effects, Go again, Leave stack, Clear.

**5.3.1a** If the top layer of the stack is an attack[1.4] and players pass in succession, instead the attack is moved from the stack to the queue to be resolved through combat. [7]

**5.3.2** Check resolution: First, whether the layer fails to resolve is evaluated. If a layer fails to resolve, the resolution stops, the layer is cleared from the stack, and the turn-player gains priority. A layer fails to resolve in the following situations:

**5.3.2a** If the layer is a triggered-layer created by a triggered effect with a state-trigger condition, the state-trigger condition must be met by the current game state - otherwise, the layer fails to resolve.
Example: An attack with phantasm is defended by an attack action card with 6{p}. Before the phantasm triggered-layer effect resolves, the attacking hero plays Blinding Beam, giving the defending card -2{p}. When the phantasm triggered-layer resolves, the game state condition that caused phantasm to trigger is no longer true, therefore the phantasm triggered-layer fails to resolve and does not generate any effects.

**5.3.2b** If the layer is a defense reaction card and it cannot become a defending card on the current chain link, the layer fails to resolve.

**5.3.3** Static effects: Second, static abilities of the layer become functional.[1.7.4]

**5.3.4** Layer effects: Third, each of the resolution abilities of the layer generates its effects in the order specified (except go again).

**5.3.4a** If the parameters of any effect are undetermined, those parameters are determined before the effect is generated.[1.8.6]

**5.3.4b** If an effect fails, any remaining effects continue to be generated.[1.8.9]

**5.3.4c** If the layer no longer exists after the generation of an effect, the last known information of the layer is used to determine the remainder of the resolution abilities and the effects that are generated.[1.2.3]

**5.3.4d** If the layer is melded[8.3.38] and it is its first time being resolved, only the right-side resolution abilities generate their effects, then resolution stops and the turn-player gains priority; if it is the second time is being resolved, only the left-side resolution abilities generate their effects, then resolution continues.

**5.3.5** Go again: Fourth, if the layer has go again, the controlling player gains 1 action point.[8.3.5]

**5.3.5a** If the layer no longer exists, the last known information of the layer is used to determine whether the layer had go again.[1.2.3]

**5.3.6** Leave stack: Fifth, if a rule or effect would cause the layer to leave the stack, it does so.

**5.3.6a** A card-layer that becomes a permanent is moved to the arena.[8.2.4][8.2.13][8.2.5][8.2.9]

**5.3.6b** A card-layer with the type defense reaction becomes a defending card active chain link.[8.1.3]

**5.3.7** Clear: Sixth and finally, if the layer is still on the stack, it is cleared,[3.0.12] then the turn-player gains priority.

