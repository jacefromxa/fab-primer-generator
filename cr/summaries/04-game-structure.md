---
chapter: 4 Game Structure
slug: 04-game-structure
sections: 6
total_rules: 61
---

# 第四章：游戏结构

## 涉及内容

从游戏开始到结束的完整流程：起始程序、回合三阶段、获胜/失败条件。

## 对策略分析最重要的概念

- **起始程序 (§4.1):** 放英雄 → 选先手 → 选竞技场卡( 装备/武器 )→ 选牌组卡( deck )→ 剩余卡成为 inventory → 洗牌 → 装备进场。"Start of game" 事件触发，效果结算。

- **Start Phase (§4.2):** "Start of turn" 触发。无优先权，直接进入 Action Phase。

- **Action Phase (§4.3):** 回合玩家获得 1 行动点 → 获得优先权。这是游戏的主体——打出卡牌、启动能力、发起攻击。堆叠为空、战斗链关闭、双方 pass → 进入 End Phase。

- **End Phase (§4.4):** **APUD 口诀** —— **A**rsenal ( 放一张去 Arsenal )→ **P**itch ( Pitch 区卡回牌库底 )→ **U**ntap ( 重置永久物 )→ **D**raw ( 抽到智力值 )。第一回合后双方都抽牌。

- **结束游戏 (§4.5):** 英雄生命降到 0 → 输。牌库抽空后尝试抽牌 → 输。双方同时输 → 平局。僵局( deadlock )→ 平局。

## 常见混淆点

- 起始程序期间玩家没有优先权。
- 第一回合后双方都 Draw up to intellect，不只是回合玩家。
- 行动点和资源点不跨回合保留。
- 额外回合在当前回合结束后立即插入。
