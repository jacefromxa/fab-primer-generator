---
id: "1.6"
section_title: "1.6 Layers"
chapter: "01-game-concepts"
chapter_title: "1 Game Concepts"
rule_count: 8
---

# 1.6 Layers

> Chapter: 1 Game Concepts


## 1.6 Layers

**1.6.1** A layer is an object on the stack[3.15] that is yet to be resolved. Card-layers, activated-layers, and triggered-layers are layers.

**1.6.1a** The owner of a card-layer is the player who owns the card. The owner of an activated-layer is the player who activated the activated ability. The owner of a triggered-layer is the player who controlled the source of the triggered effect when the triggered-layer was created, or player who owned the source if there was no controller.

**1.6.1b** The controller of a layer is the player that put it on the stack.

**1.6.2** There are 3 categories of layers: card-, activated-, and triggered-layers.

**1.6.2a** A card-layer is a layer represented by a card on the stack.

**1.6.2b** An activated-layer is a layer created by an activated ability. An activated-layer is created on the stack, and then can only exist on the stack.[5.2]
Example: Energy Potion has the text "Instant – Destroy this: Gain {r}{r}," which is an activated ability. When this ability is activated, it creates an activated-layer on the stack with the resolution ability "Gain {r}{r}."

**1.6.2c** A triggered-layer is a layer created by a triggered effect. A triggered-layer is created before it is put on the stack, and then can only exist on the stack.[5.5]
Example: Snatch has the text "When this hits, draw a card," which is a triggered effect. When this effect is triggered, it creates a triggered-layer to be put on the stack with the resolution ability "Draw a card."

