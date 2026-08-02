# FAB Primer Generator（FAB 牌表攻略生成器）

> 从一份 Flesh and Blood TCG 牌表自动生成深度中文攻略——含英雄分析、核心引擎、协同拆解、梦幻回合、对战分析。
>
> Automatically generate in-depth primer documents (in Chinese) from a Flesh and Blood TCG decklist — hero analysis, core engine breakdown, synergy mapping, dream turns, matchup analysis.

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![CR Version](https://img.shields.io/badge/CR-v2.13.0-green.svg)](cr/version.json)

---

## 这是什么？ / What is this?

**FAB Primer Generator** 是一个基于 Claude Code Skill 的分析工具。输入一份 FAB 牌表（Fabrary / Talishar / 纯文本），输出一份图文并茂的 HTML 攻略包——包含英雄分析、核心引擎拆解、关键协同、梦想回合、定性对局分析。

**FAB Primer Generator** is an analysis tool built on Claude Code Skill. Input a FAB decklist (Fabrary / Talishar / plain text), output a richly-formatted HTML primer bundle — hero analysis, core engine breakdown, key synergies, dream turn walkthrough, qualitative matchup analysis.

### 输出效果 / Output

```
output/Dorinthea-Ironsong-20260802-163147/
├── Dorinthea-Ironsong-Primer.html   ← 打开即看 / open and read
├── Dorinthea-Ironsong-Primer.md     ← Markdown 原文
└── images/                          ← 自包含卡图 / self-contained card images
```

HTML 特性：
- 🌓 明暗主题切换（跟随系统 / 手动切换 / 记住选择）
- 🖼️ 右侧固定卡图预览浮窗（宽屏不遮挡正文，窄屏自动回退浮动 tooltip）
- 🃏 所有卡名可悬浮预览 350px 卡图（含代码块、列表、表格内）
- 🔴🟡🔵 Pitch 符号彩色渲染
- 📱 移动端响应式 · 打印优化
- 📋 侧边栏目录导航

---

## 快速开始 / Quick Start

### 前置要求 / Prerequisites

- Python 3.9+
- 卡牌数据库：从 [@flesh-and-blood/cards](https://www.npmjs.com/package/@flesh-and-blood/cards) 下载 `cards.json` 放入 `data/` 目录
- CR 规则切片：已预置在 `cr/` 目录（v2.13.0）
- 卡图缓存：首次运行 `publish.py` 时自动从 Talishar CardImages CDN 下载

### 使用方式 / Usage

在 Claude Code 中加载 `SKILL.md` 作为 Agent Skill，然后直接粘贴牌表即可。

**独立脚本使用：**

```bash
# 1. 下载卡图（可选，publish 会自动做）
python scripts/download_images.py --decklist my_deck.txt

# 2. 发布 primer bundle（含 Markdown → HTML 转换 + 卡图打包）
python scripts/publish.py output/<Hero>-Primer.md

# 3. 仅生成 HTML（不做 bundle）
python scripts/generate_html.py output/<Hero>-Primer.md

# 4. 校验 CR 引用
python scripts/validate_citations.py output/<Hero>-Primer.md

# 5. 查询规则
python scripts/rules.py keyword "go again" --limit 4
python scripts/rules.py section 4.1
```

### 支持的牌表格式 / Supported Decklist Formats

```
# Fabrary "Copy Deck"
2x Pulping (Red)
1x Kayo, Armed and Dangerous

# Talishar
2 Pulping

# 通用
Pulping x2
```

支持的 Pitch 缩写：`(red)` `(yel)` `(blu)` `(R)` `(Y)` `(B)` `（红）` `（黄）` `（蓝）`

---

## 分析管线 / Analysis Pipeline

```
牌表 → 解析 → 英雄/武器/装备查询 → CR 规则加载
     → 逆向验算（资源效率 / 盲区扫描 / 缺失卡分析）
     → AB 卡对交互穷举
     → 约束求解（理论最优链）
     → Primer 写作（13 项规范）
     → §引用校验（硬闸门）
     → HTML 生成 + 卡图打包 → Bundle
```

### 分析规范 / Analysis Spec

13 项写作规范覆盖：AB 交互遍历、英雄能力双向审视、8 类 archetype 盲区扫描、Plan B 替代获胜条件、卡牌主次功能排名、牌库操作维度、方差量化、缺失卡设计意图分析、装备选择理由矩阵、卡牌角色分类、资源循环视角、Bluff 博弈检测、引擎假设验证门禁。

详见 [REMEDIATION_PLAN.md](REMEDIATION_PLAN.md)（整改方案与漏洞收敛历程）。

---

## 当前局限性 / Current Limitations

**我们诚实地列出分析工具的已知边界。欢迎在这些方向上贡献改进。**

We honestly list the known boundaries of this analysis tool. Contributions in these directions are welcome.

### 1. 纯理论分析，无实战数据 / Theory-only — no battle data

本工具分析一副牌的**内在理论最优运作方式**（"这副牌自己能达成的天花板"）。它不依赖、也不使用：
- 对局胜率数据
- 行动序列/决策树统计
- 社区 meta 分布

**This tool analyzes a deck's inherent theoretical optimal operation** ("the ceiling this deck can achieve on its own"). It does not use:
- Matchup win-rate data
- Action-sequence / decision-tree statistics  
- Community meta distributions

### 2. 定性对局分析，非定量 / Qualitative matchup tiers — not quantitative

对局分级使用 **明显有利 / 有利 / 均势 / 劣势 / 明显劣势** 的定性框架，基于资源效率算术和机制匹配推理。**不产出胜率数字。** 对局判断不包含对手的特定反制策略——仅从本牌组自身引擎的角度评估。

Matchup tiers use qualitative labels (Favored / Even / Unfavored) based on resource-efficiency arithmetic and mechanic-compatibility reasoning. **No win-rate percentages are produced.** Matchup assessments do not account for specific opponent counter-strategies — they are evaluated purely from the deck's own engine perspective.

### 3. 单一最优路线偏倚 / Optimal-line bias

分析倾向于找到引擎的**最优展开路线**（"梦幻回合"）。即使已纳入 Plan B 替代获胜条件分析，副线策略的描述深度通常不及主线。疲劳/控制线的分析覆盖弱于快攻/组合线。

Analysis favors the engine's **optimal development line** ("dream turn"). Even with Plan B alternate-win-condition analysis in place, secondary strategy lines typically receive less depth than the primary line. Fatigue/control lines are less covered than aggro/combo lines.

### 4. 卡牌交互的语义盲区 / Semantic blind spots in card interactions

AB 卡对交互检测基于**数值/类型/关键词的文本匹配**。以下交互类型可能被遗漏：
- 需要理解游戏时序的高级交互（"在 X 结算前响应 Y"）
- 隐式协同（两张卡共享同一个资源来源但不直接引用对方）
- 跨回合 setup（"第 3 回合铺的 Aura 为第 5 回合的终结做准备"）

Card-pair interaction detection relies on **numeric/type/keyword text matching**. The following interaction types may be missed:
- Advanced timing interactions ("respond to X with Y before resolution")
- Implicit synergies (two cards sharing a resource source without directly referencing each other)
- Cross-turn setups ("the Aura played on turn 3 sets up the finisher on turn 5")

### 5. CR 规则切片可能滞后 / CR slices may lag behind

CR 规则切片（`cr/`）预置为 v2.13.0。新系列发布后，**新增关键词可能在规则切片中存在但 keyword-map 未收录**。管线已内置全文兜底检索，但最佳实践是在新系列后运行 `rebuild_keyword_map.py` 补全 map。

CR rule slices (`cr/`) are pre-loaded at v2.13.0. After new set releases, **new keywords may exist in slices but be absent from the keyword-map**. The pipeline has a full-text fallback search, but best practice is to run `rebuild_keyword_map.py` after new set releases.

### 6. 中文输出限定 / Chinese-language output only

攻略主体为简体中文。卡牌名和关键词保留英文。HTML 界面包含中英混合。纯英文输出暂不支持。

Primer content is in Simplified Chinese. Card names and keywords are kept in English. The HTML UI contains a mix of Chinese and English. Pure English output is not currently supported.

---

## 目录结构 / Project Structure

```
fab-primer/
├── SKILL.md                  # Claude Code Agent Skill 定义
├── REMEDIATION_PLAN.md       # 整改方案 & 漏洞收敛历程
├── README.md                 # 本文件
├── cr/                       # CR 规则切片 (v2.13.0)
│   ├── sections/             #   原子 section 文件
│   ├── summaries/            #   章节摘要
│   ├── index.json            #   全文索引
│   └── keyword-map.json      #   关键词→规则映射
├── data/
│   └── cards.json            # 卡牌数据库 (4960 cards)
├── scripts/
│   ├── cards.py              #   卡牌查询模块
│   ├── rules.py              #   CR 规则检索模块
│   ├── decklist.py           #   牌表解析器
│   ├── images.py             #   卡图解析器
│   ├── generate_html.py      #   Markdown → HTML 转换器
│   ├── publish.py            #   Bundle 发布器（含 § 引用校验闸门）
│   ├── download_images.py    #   卡图下载器
│   ├── validate_citations.py #   CR § 引用校验器
│   ├── rebuild_keyword_map.py#   keyword-map 自动补全
│   └── parse_cr.py           #   CR raw → 切片构建器
├── images/                   # 卡图缓存（.gitignore）
└── output/                   # 生成的 primer bundle（.gitignore）
```

---

## 致谢 / Acknowledgments

- 卡牌数据来自 [@flesh-and-blood/cards](https://www.npmjs.com/package/@flesh-and-blood/cards) npm 包
- 卡图来自 [Talishar/CardImages](https://github.com/Talishar/CardImages) 公共 CDN
- FAB Comprehensive Rules © Legend Story Studios
- 分析规范的 13 项写作标准源于与官方 Zero to Eighty 系列攻略的多轮对照和差距分析

---

## 许可 / License

MIT License — 详见 [LICENSE](LICENSE)。

本工具为社区粉丝作品，与 Legend Story Studios 无关。卡牌图片版权归 LSS 所有。

This is a fan-made community tool, not affiliated with Legend Story Studios. Card images © Legend Story Studios.
