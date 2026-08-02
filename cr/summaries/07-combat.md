---
chapter: 7 Combat
slug: 07-combat
sections: 8
total_rules: 81
---

# 第七章：战斗

## 涉及内容

FAB 最复杂也最核心的系统——战斗链的完整生命周期。从攻击宣告到链环结算的 7 个步骤。

## 战斗链 7 步骤

| 步骤 | 编号 | 核心内容 |
|------|------|----------|
| **Layer Step** | §7.1 | 攻击层在堆叠上结算。"On play" 和 Spectra 触发。 |
| **Attack Step** | §7.2 | 攻击进入战斗链成为链环。攻击代理创建。"When this attacks" 触发。 |
| **Defend Step** | §7.3 | 防御方从手牌宣告防御卡。防御卡进入链环。Dominate 限制只能防御 1 张。 |
| **Reaction Step** | §7.4 | 攻击方打出 Attack Reaction → 防御方打出 Defense Reaction → 交替优先权直到双方 pass。 |
| **Damage Step** | §7.5 | 伤害 = 攻击值 − 防御值。至少 1 点伤害 → 算 "hit"。"When this hits" 触发。 |
| **Resolution Step** | §7.6 | "Go Again" 检查：攻击是否 hit？是否有 Go Again 能力？→ 给行动点。此时可以继续战斗链( 打下一个攻击 )或关闭。 |
| **Close Step** | §7.7 | 战斗链关闭。所有链环上的卡牌移动到对应区域( 坟场/放逐/牌库底等 )。 |

## 对策略分析最重要的概念

- **链环 ( Chain Link ):** 每个链环包含一个 active-attack + 防御卡。新链环创建时，之前的链环被替代( 但仍会被结算 )。
- **攻击目标:** 必须选择一个 "活着的对象"( living object，通常是对手的英雄 )作为攻击目标。Spectra 能力使自身成为合法目标。
- **防御方:** 防御反应的结算方式：卡牌先作为层结算 → 然后成为防御卡进入链环。防御反应 "defend alone"( 单独防御，区别于同时宣告的防御卡 )。
- **Overpower:** 攻击不能被超过 1 张 Action 卡防御。
- **Dominate:** 防御方只能从手牌用 1 张卡防御。
- **Reprise:** 当对手用手牌防御时触发——反制手牌防御的关键词。

## 常见混淆点

- 攻击队列：当堆叠为空且有攻击在等待，跳过优先权直接进入 Attack Step。
- 战斗链开启时不能打出非 Attack 的 Action 卡( 除 Resolution Step 外 )。
- Defense Reaction 结算后成为防御卡——这是一个两步过程。
