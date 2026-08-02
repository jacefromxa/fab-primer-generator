---
chapter: 3 Zones
slug: 03-zones
sections: 17
total_rules: 109
---

# 第三章：区域

## 涉及内容

定义游戏中所有卡牌可以存在的位置。16 个命名区域，各有独立的进出规则。

## 对策略分析最重要的概念

- **竞技场 Arena (§3.1):** 英雄、装备、武器的所在。永久物( Permanent )在竞技场内持续存在直到被摧毁或放逐。

- **军械库 Arsenal (§3.3):** 核心策略区域。回合结束时可以从手牌面朝下放一张到空的 Arsenal。Arsenal 中的卡可以像手牌一样被打出，但不可用于 Pitch 或防御。这正是 FAB 最独特的资源管理机制。

- **放逐区 Banished (§3.4):** 被 Intimidate 放逐的卡面朝下放在这里，回合结束时间接回来。其他效果可能永久放逐卡牌。

- **战斗链 Combat Chain (§3.6):** 战斗期间开启，战斗结束后关闭。链环( Chain Link )包含攻击卡 + 防御卡。每个链环只存在一个 active-attack。

- **牌库 Deck (§3.7):** 起始 60 张( CC )或 40 张( Blitz )。牌库抽空 → 不会立刻输，但无法再抽牌。

- **坟场 Graveyard (§3.8):** 被摧毁和弃掉的卡去这里。部分英雄( 如 Levia, Florian )有坟场互动机制。

- **Pitch 区 (§3.14):** 为产生资源而 Pitch 的卡放在这里。回合结束时全部放回牌库底部( 任意顺序 )。

- **堆叠 Stack (§3.15):** LIFO( 后进先出 )结算。行动卡/能力只能在堆叠为空时打出。Instant 卡和 Reaction 卡可以在堆叠不为空时打出。攻击队列( attack queue )是堆叠的子区域。

## 常见混淆点

- Arsenal 不是手牌——不能 Pitch，不能用于防御。但它让你 "多了一张手牌"。
- Combat Chain 开启时，非 Attack 的 Action 卡/能力不能打出( 除 Resolution Step 外 )。
