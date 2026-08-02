---
chapter: 6 Effects
slug: 06-effects
sections: 7
total_rules: 89
---

# 第六章：效果

## 涉及内容

四种效果类型及其互动规则。理解效果的层级和冲突解决是理解复杂卡牌互动的关键。

## 对策略分析最重要的概念

- **离散效果 (§6.1):** 一次性生效( 如 "Deal 3 damage" 或 "Draw a card" )。结算完成后不留存。

- **持续效果 (§6.2):** 在一定时长内持续修改游戏状态( 如 "until end of turn"、"while this is in the arena" )。持续效果有层级( layer )系统决定生效顺序。

- **替代效果 (§6.4):** 用 "instead" 替换另一个效果。最重要的规则："一个事件只能被替代一次"。"would" 是替代效果的关键词标志。

- **触发效果 (§6.6):** "When/Whenever [condition], [effect]"。条件满足时创建 triggered-layer 进入堆叠。触发效果在触发后即便来源被移除也会结算。

## 常见混淆点

- 替代效果 vs 触发效果：替代效果用 "instead" 直接修改事件，不进入堆叠。触发效果创建 layer 进入堆叠。
- "Can't" ( 限制 )> "Must" ( 要求 )> "May" ( 允许 )。
- 持续效果在来源被移除后不再生效( 除非效果指定了 duration )。
