---
chapter: 5 Layers, Cards, & Abilities
slug: 05-layers-cards-abilities
sections: 5
total_rules: 78
---

# 第五章：层、卡牌与能力

## 涉及内容

卡牌如何被打出、能力如何被启动、层如何在堆叠上结算。这是理解 "一张卡打出后发生了什么" 的核心章节。

## 对策略分析最重要的概念

- **打出卡牌 (§5.1):** 完整流程：宣告 → 选择模式/目标 → 确定费用 → 支付费用( Pitch + 行动点 )→ 卡牌成为层( layer )进入堆叠。如果无法完成任何一步 → 回滚。

- **启动式能力 (§5.2):** "Action -- {cost}: Effect" 格式。在堆叠为空时作为层 1 启动。启动流程类似打出卡牌。武器和装备的 "Once per Turn Action" 是典型例子。

- **结算层 (§5.3):** 层在堆叠顶层时结算。结算顺序：先结算所有 resolution abilities → 如果是卡牌层，卡牌进入对应区域。Go Again 在结算后生效（给行动点）。

- **静态能力 (§5.4):** 不需要启动或结算——持续生效。包括元静态能力( meta-static，影响牌组构建/起始程序 ) 和游戏静态能力( play-static，影响游戏状态，如 "Your attacks get +1" )。

## 常见混淆点

- Action 卡/能力在堆叠不为空时不能打出/启动( 除非是 Instant 或在 Resolution Step )。
- 当一个层结算时，如果它进入的区域不是堆叠，它不再被视为 layer。
- 静态能力 "always on"——不需要触发也不需要启动。
