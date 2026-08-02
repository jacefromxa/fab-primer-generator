# Primer Accuracy — 整改方案

> 来源：Lyath / Kayo / Tuffnut 三轮对照 + 7 篇 Zero to Eighty 跨文章模式提取
> **状态：✅ 已执行（2026-08-02）**
> 最后更新：2026-08-02（13 项全部落地）

---

## 漏洞清单（按严重程度排序）

### P0 — 机械 Bug，不改会持续出错

**P0-1: 卡牌 pitch 版本错配**

- 发现场景：Kayo 轮。牌表指定 `Wrecker Romp (blu)`，`by_name` 返回 [红,黄,蓝]，我取 `[0]` → 红版 → 按 8攻 2费描述。实际牌表是蓝版（6攻 2费 3防 flex 卡），角色完全不同。
- 连锁影响：Barraging Beatdown（蓝 → 红 +4泵）、Nimby（蓝 → 红 3攻）同样搞错。
- 根因：`generate_html.py` 的 `_build_card_map` 用 `resolve_image(name)` 不传 pitch 参数，默认取第一个匹配。
- **泛化风险**：任何蓝色占比高的牌表（Kayo 44%、Vynnset 18%）都会有多张卡被静默取错版本。
- 修复方向：
  - `_extract_card_names` 提取卡名时**保留 pitch 标记**（`Deathly Wail (yellow)` → `("Deathly Wail", "yellow")`）
  - `_build_card_map` 传 pitch 给 `resolve_image`
  - `_convert_inline` 已做了 pitch 感知替换（上一轮改的），但 `card_map` 的**默认图**也要对应正确 pitch

---

### P1 — 推理步骤缺失，每次都需要手动执行

**P1-1: 双卡 AB 交互遗漏**

- 发现场景：Kayo 轮。Outside Interference（cost=3, power=6, def=0）+ Mandible Claw（"弃过 6+ 攻卡→go again"）= Outside Interference 弃自己 → 触发 Mandible go again。Big Bully（翻倍）+ 英雄大招（基础值→6）= 12 攻基础值。
- 我做了什么：逐张描述了每张卡的效果，但两张卡的交互没推导。
- 根因：缺少"枚举引擎卡对 → 检查数值/关键词碰撞"的步骤。
- 修复方向：Phase 2 加一个"协同遍历"子步骤——对前 10-15 张核心卡两两配对，检查：
  - A 的关键词/触发条件是否被 B 满足（如 A 需要"弃 6+ 攻卡"→ B 的 power ≥ 6？）
  - A 的效果是否改变 B 的数值（如 A "基础值→6"→ B "翻倍" = 12）
  - A 的费用/条件是否被 B 的产品抵消（如 B 造 token → A 需要 token）

**P1-2: 英雄能力/关键卡的双向审视（进攻+防守）**

- 发现场景：Kayo 轮。英雄大招 "{r}{r}{r}{r}: target attacking/defending attack action card base 6{p}" 我只描述了进攻用法，完全没提防守（block 时把低防行动卡抬到 6 防）。
- 根因：读英雄能力时下意识只从"我的回合、我在攻击"的角度读。没有问"对手回合、我在防守时这能力还有用吗？"
- 修复方向：Phase 1 英雄分析增加一条检查："此能力的触发/目标是否限定在己方回合？若不限定，描述其防守/对手回合的用法"

**P1-3: 盲区扫描（对局类型覆盖不全）**

- 发现场景：Lyath 轮完全漏了 Ally 铺场对局。Tuffnut 轮漏了 Earth/Setup 类型（Florian/Verdance）。官方攻略使用"go-wide vs tall"的细分维度（Cindra/Dash = go-wide, Kayo/Victor = tall），不是只用"快攻/中速/控制"。
- 根因：archetype 分类太粗，"快攻"里包含 go-wide（多小攻）和 tall（单大攻）——两种对 Toughness/Clash 防御的效率完全不同。
- 修复方向：盲区扫描的 archetype 从 6 类扩展到 8 类，增加"攻击特征"维度：
  - 快攻(go-wide) / 快攻(tall) / 中速 / 控制 / 疲劳 / Combo(奥术) / 铺场(Ally) / **Setup(Earth: Florian/Verdance)**

**P1-4: 多模式切换遗漏（Plan B）**

- 发现场景：Lyath 轮。官方描述了三种可切换模式（Midrange Value / Damage Stacking / Fatigue），我只写了最优爆发线一种。
- 根因：找"最优线"后停止，没问"如果最优线被切断，备选线是什么？"
- 修复方向：Phase 3 游戏模式加一句强制提问："如果核心引擎被对手拆掉，这套牌的 Plan B（替代获胜条件）是什么？"——Plan B 不是"换几张牌"，是**另一个获胜条件**（打血耗光 vs 疲劳 vs combo 终结）

**P1-5: 多功能卡的主次功能排名** 🆕 Tuffnut 轮
- 发现场景：Tuffnut 轮。英雄能力有两个功能：pitch 顶牌（主——绕过 Rok 空手条件）和 Cheer→Toughness（副——奖励）。我写成 Cheer 在前、pitch 在后，主次反了。
- 根因：我对多效果卡不区分"这张卡为什么在 deck 里"和"这张卡还能做什么"。
- 修复方向：Phase 2 单卡分析时，对每张有 ≥2 个功能的卡，加一行"**主功能**（deck 为什么带它）/ **副功能**（额外收益）"

**P1-6: 牌库操作维度遗漏** 🆕 Tuffnut 轮
- 发现场景：Tuffnut 轮。Tough/Vigorous Smashup 的"防时 clash 赢→放回牌库底"= 滤牌工具（把红牌从顶放到底，提高翻出蓝牌的概率）。我完全没提这个维度。
- 根因：clash / opt / banish→return 类的效应，我只看"赢 clash 造 token"的当前收益，不看牌库操作对引擎一致性的长期影响。
- 修复方向：Phase 2 加一条检查："涉及牌库顶/底操作的卡——它对引擎的**一致性**（概率改善）有什么影响？"

**P1-7: 方差量化与一致性评估** 🆕 Tuffnut 轮（跨文章确认）
- 发现场景：Tuffnut 轮。"30 蓝/74 张 = ~40% 概率翻出蓝"——这个算术我做了但没写进 primer。官方攻略对 Puffin、Kayo 也量化了概率。
- 跨文章验证：Puffin 的 cog crank 链、Kayo 的 Scabskin 骰子、Tuffnut 的 pitch 顶牌——所有含随机元素的引擎，官方都**明确标注概率并定性 deck 方差**。
- 根因：我只描述"引擎能做什么"，不描述"引擎有多大可能做到"。
- 修复方向：引擎分析后加**概率标注**："若引擎含随机元素（top-deck / dice roll / 随机弃牌）→ 计算触发概率（约值即可）→ 定性 deck 方差（高/中/低）"

---

### P2 — 设计哲学层面的缺失

**P2-1: "为什么没带 X"的解释**

- （同上，Lyath 轮已入方案）

**P2-2: "隐性备牌"的统一模型**

- （同上，已入方案）

**P2-3: 卡牌角色分类体系** 🆕 跨文章提取
- 7 篇官方攻略使用一致的卡牌分类语言：
  - **Signature Card / 招牌卡**：deck 围绕它构建（Big Bully、What Happens Next?）
  - **Bread and Butter**：每回合稳定产出的卡（Mocking Blow ×9、Saltwater Swell）
  - **Payoff / 终结者**：引擎运转后的致命一击（Conqueror of the High Seas、Oblivion）
  - **Enabler / 启动器**：让引擎转起来的前置件（Cog in the Machine、Numbskull Charm）
  - **Disruption**：打断对手计划的卡（Pummel、Intimidate 系）
  - **Flex Slot**：按对局可换入换出的卡
- 我们的 primer 目前只做"核心单卡分析"——按重要性排列，不按**功能角色**分类。
- 修复方向：Phase 2 单卡分析改为按角色分组展示，而非按重要性排列

**P2-4: 资源引擎的"循环"视角** 🆕 跨文章提取
- 官方攻略把资源生成描述为**循环**（cycle），不是单个 token 的枚举：
  - Kayo："Vigor chain" + "Tunic = pseudo-Vigor that restarts the cycle"
  - Tuffnut："Cheer → Toughness → defend → Cheer" 是闭环
  - Puffin："Cog crank → draw → play → crank again"
- 我们的 primer 描述了 token 效果，但没有把多个 token 来源串成"循环"——资源引擎的"断裂条件"和"重启方法"是两个高价值维度。
- 修复方向：Phase 2 资源分析增加"循环视角"——画闭环（token 从哪来→转化成什么→怎么再生），标注断裂条件

**P2-5: Pummel/Bluff 的通用战术模式** 🆕 跨文章提取
- 至少两篇官方攻略（Pleiades、Puffin）描述了同一个模式：留 1 手牌 + Tunic 资源 → 对手猜你 arsenal 了还是 hold Pummel。这是 Guardian/Brute/Mechanologist 共用的战术维度。
- 我们的 primer 从未提到 bluff/心理博弈线。
- 修复方向：Phase 3 关键决策增加一条检查："此 deck 是否有可引发对手误判的资源/手牌状态？"

---

## 跨文章提取：7 篇 Zero to Eighty 的共同分析结构

| 官方必有的章节 | 我们的 primer 是否有 | 差距 |
|--------------|-------------------|------|
| **Card Selection Philosophy**（为什么选这些卡、不选那些） | ⚠️ 偶尔有（依赖 P2-1） | 需要固化为固定章节 |
| **Key Power Plays**（2-3 条独立爆发线，含不同场景） | ⚠️ 只有 1 条（最优线） | P1-4 已覆盖 |
| **Resource Cycle**（资源循环 + 断裂 + 重启） | ❌ 没有 | P2-4 新增 |
| **Probability/Consistency**（方差标注） | ❌ 没有 | P1-7 新增 |
| **Bluff Lines**（Pummel/手牌博弈） | ❌ 没有 | P2-5 新增 |
| **Matchup Table with IN/OUT cards**（带数量的换备表） | ⚠️ 有表但没有 IN/OUT | P2-2 已覆盖 |
| **Honest Weaknesses**（明确承认弱点） | ✅ 有 | — |

---

## 整改优先级（更新后）

| 优先级 | 编号 | 改动范围 | 预估成本 |
|--------|------|---------|---------|
| 🔴 P0 | P0-1 pitch 错配 | `generate_html.py` | 1 处代码 |
| 🟡 P1 | P1-1 AB 交互遍历 | SKILL.md Phase 2 | 写作纪律 |
| 🟡 P1 | P1-2 双向审视 | SKILL.md Phase 1 | 写作纪律 |
| 🟡 P1 | P1-3 盲区 8 类（含 go-wide/tall + Earth） | SKILL.md Phase 4 | 写作纪律 |
| 🟡 P1 | P1-4 Plan B（替代 wincon） | SKILL.md Phase 3 | 写作纪律 |
| 🟡 P1 | P1-5 主次功能排名 | SKILL.md Phase 2 | 写作纪律 |
| 🟡 P1 | P1-6 牌库操作维度 | SKILL.md Phase 2 | 写作纪律 |
| 🟡 P1 | P1-7 方差/概率标注 | SKILL.md Phase 2 | 写作纪律 |
| 🟢 P2 | P2-1 差集统计 | 新脚本 + Phase 2 | 1 脚本 + 纪律 |
| 🟢 P2 | P2-2 装备矩阵 | SKILL.md Phase 5 | 写作纪律 |
| 🟢 P2 | P2-3 卡牌角色分类 | SKILL.md Phase 2 | 写作纪律 |
| 🟢 P2 | P2-4 资源循环视角 | SKILL.md Phase 2 | 写作纪律 |
| 🟢 P2 | P2-5 Bluff 博弈检查 | SKILL.md Phase 3 | 写作纪律 |

**当前结论**：P0-1 必须修（机械 bug）。P1 的 7 项是写作步骤——不需要新代码。P2 的 5 项提升分析深度。**三项 P2 新增（P2-3/4/5）来自跨文章模式提取，与单篇对照发现的漏洞互补。**

---

### P3 — 机械化工具，消除手工执行的遗漏（新增，Briar 轮后）

**P3-1: AB 卡对交互穷举脚本**

- 背景：P1-1 作为写作纪律，依赖手工执行——Briar 轮 Arcane Seeds 融合燃料被 P1-1 覆盖但手工遍历漏了。人脑遍历 20+ 张卡的两两配对不可靠。
- 范围：**封闭系统内**——只检测一张卡的文本条件/触发是否被另一张卡的数值/类型/关键词/子类型满足。不依赖 meta 知识、对局数据、或英雄特定理解。
- 过拟合检验：✅ 通过。FAB 的模板语言（`discard a card with 6 or more {p}`、`target Lightning attack`、`if you control 2 or more Draconic chain links`）是游戏的设计语法，与英雄/系列/格式无关。
- 实现方向：
  - 输入：牌表（卡名 + pitch）+ 每张卡的功能文本/类型/子类型/关键词/数值（cost/power/defense/pitch）
  - 两两配对，检测碰撞模式：
    * **数值条件匹配**：A 的文本含"N or more {p}/power/cost" → B 的对应数值 ≥ N
    * **类型/子类型匹配**：A 的文本含"target [Type] attack" → B 的类型 = [Type]
    * **关键词供给**：A 文本含"if you've [done X]" → B 的关键词/效果产生 [X]
    * **资源闭环**：A 消耗 {r} → B 产生 {r}/token→资源
    * **Fusion 经济**：A 含"Earth Fusion" → B 的类型/元素 = Earth（可为 A 提供融合燃料）
  - 输出：匹配对清单，标注匹配类型和匹配字段
- 执行位置：`scripts/detect_interactions.py`，在 Phase 2 分析前运行，输出作为 AB 交互遍历的**辅助输入**（不是替代——脚本负责机械枚举，LLM 负责语义判断）
- 预估成本：约 80 行 Python。每次运行 <2 秒，零 token。

**P3-2: 约束求解器（资源可达状态空间）**

- 背景：目前"梦想回合"手工构造——可能漏掉理论上的更优链路，也可能构造出资源不合法的假想链。
- 范围：**封闭系统内**——给定手牌数、卡牌费用、pitch 值、go again 条件、英雄特定约束（如"only if hand is empty"），求在资源约束下可达的**状态空间**。不内置"最长链=最优"的假设——只输出所有合法链路及各自的伤害/产出总和。
- 过拟合检验：✅ 通过。FAB 的行动点/资源点系统（1 AP/回合 + go again 补充 + pitch→{r}）是游戏的**数学基础结构**——不依赖英雄/系列。约束条件（空手、only first action、fused cost 等）从英雄/卡牌文本提取——求解器不假设约束是什么。
- 关键设计原则：**只求解"能实现什么"，不判断"应该选哪个"**。对 Tuffnut 输入"手牌 3 张，Rok 条件=空手"，输出"合法路径：蓝pitch(3{r})→3费黄卡(3{r})→手牌空→Rok(3{r}, need 额外资源)"——不强制加链环。
- 实现方向：
  - 输入：手牌数、每张卡的 (费用, pitch值, 是否有go again, 是否有额外约束)
  - 状态节点：(当前手牌, 资源池, AP剩余, 行动计数)
  - 状态转移：play卡(扣手牌, 扣资源, +/-AP) → pitch(扣手牌, +资源) → 武器攻击(扣资源, -AP)
  - 输出：所有合法终结状态（手牌空/资源耗尽/无可用AP）的伤害总和 + 链环序列
- 执行位置：`scripts/solve_chain.py`，在 Phase 2 "梦想回合"构造前运行，输出作为手算链路的**交叉验证**——脚本提供"理论上界"，LLM 选择最具代表性的链路作展示
- 预估成本：约 120 行 Python。每次运行 <3 秒，零 token。

---

## 更新后的整改优先级

| 优先级 | 编号 | 改动范围 | 类型 |
|--------|------|---------|------|
| 🔴 P0 | P0-1 pitch 错配 | `generate_html.py` | ✅ 已执行 |
| 🟡 P1 | P1-1~P1-7 | SKILL.md Phase 1-4 | ✅ 已执行 |
| 🟢 P2 | P2-1~P2-5 | SKILL.md Phase 2-5 | ✅ 已执行 |
| 🔵 P3 | **P3-1 AB 交互脚本** | `scripts/detect_interactions.py` | 📋 待执行 |
| 🔵 P3 | **P3-2 约束求解器** | `scripts/solve_chain.py` | 📋 待执行 |

---

## 三轮对照 + 跨文章提取的漏洞收敛趋势

```
Lyath 轮: 6 个漏洞（P1-3, P1-4, P2-1, P2-2 + 推理惯性 ×2）
Kayo 轮:  4 个漏洞（P0-1, P1-1, P1-2 + P1-3/4 增强）
Tuffnut 轮: 3 个新漏洞（P1-5, P1-6, P1-7）—— 零 P0 错误
跨文章:   3 个新漏洞（P2-3, P2-4, P2-5）—— 结构层面缺失
────────────────────────────────────────────
总计: 13 项整改
```

**收敛判断**：P0 级（事实错误）在 Kayo 轮发现后未再出现——Tuffnut 轮全部 pitch 正确。P1 级（推理步骤）收敛缓慢——每轮仍有 1-3 个新维度被官方攻略揭示。P2 级（结构深度）依赖跨文章对比才能发现——单篇对照看不出"所有攻略都有的但我们没有的"。
