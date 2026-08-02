---
id: "6.1"
section_title: "6.1 Discrete Effects"
chapter: "06-effects"
chapter_title: "6 Effects"
rule_count: 4
---

# 6.1 Discrete Effects

> Chapter: 6 Effects


## 6.1 Discrete Effects

**6.1.1** A discrete effect is an effect that changes the game state by producing an event.[1.9] Discrete effects have no duration, and after the completion of their event, they have no further influence to the game state.

**6.1.2** Discrete effects are atomic. If two or more discrete effects would be generated, they are generated and produce their event one at a time.
Example: Sand Sketched Plan has the text "Search your deck for a card, put it into your hand, discard a random card, then shuffle your deck," which is a resolution ability that generates four atomic discrete effects: search[8.5.19], put[8.5.15], discard [8.5.5], and shuffle[8.5.20]. Each effect is generated and produces an event before the next one in order is generated.

**6.1.3** If a discrete effect is conditional,[1.8.4] its condition is evaluated only once, at the time the effect would be generated. If the condition is met, the effect is generated - otherwise, it is not.

