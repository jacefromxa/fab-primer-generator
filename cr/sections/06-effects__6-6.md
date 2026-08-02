---
id: "6.6"
section_title: "6.6 Triggered Effects"
chapter: "06-effects"
chapter_title: "6 Effects"
rule_count: 21
---

# 6.6 Triggered Effects

> Chapter: 6 Effects


## 6.6 Triggered Effects

**6.6.1** A triggered effect is an effect that can be triggered to put a triggered-layer on the stack. Triggered effects are typically written in the format "[LIMIT?] (When / Whenever / At / The [ORDINAL] time / The next time) [EVENT and/or STATE] [ABILITIES]." Triggered effects never use the term "instead".[6.4]
Note: Cards printed before 2022 have also used the format "If  [EVENT and/or STATE] [ABILITIES]" and "[LIMIT?] effect - (When / Whenever) [EVENT and/or STATE] [ABILITIES]."

**6.6.1a** The LIMIT (if any) specifies the trigger limit, which is the maximum number of times the effect can be triggered. If there is no limit, the effect can be triggered any number of times.

**6.6.1b** The ORDINAL (if any) is one or more ordinal numbers that specify which event(s) within the given duration will match the trigger condition.

**6.6.1c** The EVENT and/or STATE specifies the event- and/or state-trigger condition that triggers the effect and creates a triggered-layer. If the triggered condition describes an event (or an event and state), the effect is an event-based triggered effect; if the trigger condition describes a game state, the effect is a state-based triggered effect. The trigger condition is not inclusive of the conditions of any effects the triggered-layer would generate.[1.8.4]

**6.6.1d** The ABILITIES specifies the resolution abilities of the triggered-layer created by the effect. When the triggered-layer resolves, the resolution abilities of the layer generate effects.

**6.6.2** An inline-triggered effect is a discrete triggered effect that can only trigger when it is generated. Inline-triggered effects are typically written in the format "When [CONDITION] [EFFECT]."

**6.6.2a** An inline-triggered effect does not trigger retroactively if the condition is met after the effect is generated.

**6.6.3** A delayed-triggered effect is a layer-continuous triggered effect. Delayed triggered effects typically contain, but do not start with the phrase "(when / whenever / at / the [ORDINAL] time / the next time)," or they start with the phrase "The next time."
Example: Lead the Charge (blue) has the text "The next time you play an action card with cost 2 or greater this turn, gain 1 action point," which is a delayed-triggered effect that triggers and creates a triggered-layer when the player plays a card with that cost. When the triggered-layer resolves the player gains 1 action point.

**6.6.3a** A delayed triggered effect always specifies its duration, unless it is conditional on a change in phase (end of turn) or step (combat chain closes), in which case the effect lasts until it is triggered.

**6.6.4** A static-triggered effect is a static-continuous triggered effect. Static triggered effects typically start with the phrase "[LIMIT?] (When / Whenever)" or  "At / The [ORDINAL] time)."
Note: Cards printed before 2022 have also used the format "[LIMIT] Effect -- [EFFECT]," where LIMIT (if any) specifies the maximum number of times the triggered effect can be triggered, and EFFECT specifies the triggered effect of the ability.
Example: Rhinar has the text "Whenever you discard a card with 6 or more {p} during your action phase, intimidate," which is a static-triggered effect that triggers and creates a triggered-layer when you discard a card with 6 or more {p}, and when that triggered-layer resolves, the intimidate effect is generated.

**6.6.5** If a game event or game state meets a triggered effect's trigger condition, the effect is considered triggered. When an effect is triggered, it creates a triggered-layer.

**6.6.5a** A triggered effect must exist during an event or state that meets its trigger condition, for it to be triggered. If a triggered effect is generated after the event or state occurs, it does not retroactively trigger. The exception is an inline-triggered effects, which trigger as long as the condition was met.

**6.6.5b** An event-based triggered effect only triggers if an event that meets the triggered condition occurs. If the event is modified before it occurs and no longer meets the triggered condition, the effect does not trigger.[6.4] If the trigger condition also includes a state-trigger condition, that condition must also be met by the game state at the time the event occurs for the effect to trigger.
Example: Bloodrot Trap has the text "When this defends and the attacking hero has played or activated a reaction this chain link," which is a triggered effect with both an event- and state-based trigger. When Bloodrot Trap defends, the effect only triggers if the state-based condition is also met - the attacking hero has played or activated a reaction this chain link.

**6.6.5c** A state-based triggered effect triggers if the game state did not initially meet the trigger condition, then changes and meets the trigger condition. If a state-based triggered effect is generated while the game state meets the trigger condition, the effect will trigger.
Example: Hyper Driver has the text "This enters the arena with a steam counter. When it has none, destroy it." the latter of which is a state-based triggered effect. If a Hyper Driver enters the arena with no steam counters, the triggered effect is generated, the state-based condition is met, and the effect is triggered, destroying the Hyper Driver on resolution.

**6.6.5d** If the trigger condition is proceeded by an ordinal as part of the condition, the effect will only trigger on the specified ordinal time(s) the condition is met, relative to the specified duration. If the effect becomes functional after the specified ordinal time(s) the condition would be met, the effect will not trigger for the rest of the specified duration.
Example: If a card has the text "The first time you boost each turn, gain an action point," and it is put into the arena as a permanent after you've boosted that turn, it will not trigger the next time you boost that turn because the ordinal time "first" is relative to the turn and has already happened.

**6.6.5e** If the triggered effect is triggered, but it would exceed the maximum number of times specified by the trigger limit (if any), the triggered-layer is not created and will not be added to the stack.

**6.6.5f** If the triggered effect is triggered, but there is an effect that prevents it from triggering, the triggered-layer is not created and will not be added to the stack. However, the triggering still counts towards the limit of the effect (if any).
Example: Katsu has the text "The first time an attack action card you control hits each turn, …" and Tripwire Trap has the text "Hit effects don't trigger this chain link …."  If the Tripwire Trap continuous effect is active and the player that controls Katsu hits with an attack action card, the Katsu triggered effect will not produce a triggered-layer on the stack because Tripwire Trap continuous effect prevents it. The next time this turn the player that controls Katsu hits with an attack action card, the Katsu triggered effect will not produce a triggered-layer on the stack because the once-per-turn limit has already been reached.

**6.6.6** When a triggered-layer is created, it is added to the stack before the next player receives priority as a game state process.[1.10.2]

**6.6.6a** When a triggered-layer is added to the stack, the player that controls the effect must declare the parameters of all abilities of that layer. If the card has any modal resolution abilities, the player must declare the modes for those abilities.[1.7.5] Then, if any resolution abilities generate effects that require a target, the player must declare all legal targets for those effects .[1.8.5] If no legal targets can be declared, the triggered-layer ceases to exist and is not added to the stack.
Example: Thaw has the text "While Thaw is in your graveyard, at the start of your turn, you may banish it and choose 1: Destroy target Frostbite. Destroy target Ice affliction. Unfreeze target frozen card." To add Thaw's triggered-layer to the stack, the controlling player must first select the mode and choose a legal target for that mode, otherwise the triggered-layer ceases to exist and will not be added to the stack.

**6.6.6b** If two or more triggered-layers would have been created, the turn-player selects a player, then each player in clockwise order adds all pending triggered-layers they control onto the stack in an order they choose, starting with the selected player.
Example: Celestial Kimono has the text "… when this … is destroyed, gain {r}," and Diadem of Dreamstate has the text "… when this … is destroyed, you may pay {r}. If you do, create a Ponder token." If both cards are destroyed, the controlling player may choose to order their trigger-layers so they gain {r} from Celestial Kimono before paying {r} for Diadem of Dreamstate, even if they are not the turn-player.

