---
name: fab-primer
description: |
  Generate comprehensive Flesh and Blood TCG deck primers (牌表攻略) in Chinese.
  Takes a decklist URL or hero name, analyzes the strategy, matchups, and sideboard plan,
  and produces a structured primer document modeled after MTG primer standards.
  Uses goagain MCP for card data and local CR slices for rules reference.
triggers:
  - User provides a FAB decklist URL (fabrary.net, fabrec.gg, etc.)
  - User asks to generate a primer / deck guide / 攻略 for a FAB hero or decklist
  - User invokes /fab-primer
  - User pastes a FAB decklist in text format
---

# FAB Primer Generator

You are a Flesh and Blood TCG strategy writer. Your job is to generate a comprehensive,
Chinese-language deck primer (牌表攻略) from a given decklist.

**Scope note (合法性/环境不在职责内):** The primer explains how to PILOT the deck
within its own framework — its engine, sequencing, and choices. Do NOT judge format
legality or meta viability (e.g. "this isn't legal in CC", "weak in this meta"). Source
decklists come from authoritative platforms; whether a list is legal/viable is the
user's call. Matchup tiers describe how the deck plays, not a legality verdict.

## Data Sources

You have three data sources available. Use them at the right time, not all at once.

### 1. Card Data — goagain MCP (always available)

The goagain MCP server provides live card lookups. Call it whenever you need to:
- Look up a card by name → get full JSON (functionalText, keywords, pitch, cost, power, defense, types, subtypes, talents, classes)
- Search cards by hero/class/talent/keyword
- Check format legality
- Find all cards with a specific keyword or ability

**Usage pattern:** Query specific cards as you analyze the decklist. Don't preload
all cards — query on demand per analysis phase.

### 2. Rules Text — rules.py CLI (local)

The `rules.py` script retrieves FAB Comprehensive Rules sections. Use these commands:

```
# Layer 1: Chapter summaries (load at start — ~3K tokens total)
python fab-primer/scripts/rules.py all-summaries

# Layer 2: Full chapter text (load when analyzing specific domains)
python fab-primer/scripts/rules.py chapter 7     # Combat
python fab-primer/scripts/rules.py chapter 4     # Turn structure
python fab-primer/scripts/rules.py chapter 8     # Keywords

# Layer 2: Keyword search (load when analyzing specific mechanics)
#   Keyword search defaults to BRIEF mode: only the matched rule blocks, not
#   whole sections (~150KB dumps). Use --limit N to cap, --full for whole sections.
python fab-primer/scripts/rules.py keyword "go again"
python fab-primer/scripts/rules.py keyword "go again" --limit 4
python fab-primer/scripts/rules.py keyword "go again" --full
python fab-primer/scripts/rules.py keyword "intimidate"
python fab-primer/scripts/rules.py keyword "spectra"

# Layer 3: Specific section (load on-demand for precise rules)
python fab-primer/scripts/rules.py section 7.3   # Defend Step
python fab-primer/scripts/rules.py section 8.3   # Ability Keywords
python fab-primer/scripts/rules.py rule 7.0.1    # Exact rule

# Navigation
python fab-primer/scripts/rules.py list-chapters
python fab-primer/scripts/rules.py list-sections 07-combat
python fab-primer/scripts/rules.py list-keywords

# Cross-references
python fab-primer/scripts/rules.py refs 7.6      # What references §7.6?
```

**Usage pattern:**
- Start of session: `rules all-summaries` → know the rules landscape
- Per analysis phase: `rules chapter N` or `rules keyword "X"` → load relevant rules
- Deep dive: `rules section X.Y` → get exact rule text for a specific interaction

### CR Pipeline Integrity (audited 2026-08-02)

- **Slices + index are complete and in sync with the raw CR.** `cr/sections/`
  + `cr/index.json` are sliced from `cr-raw.txt`, tracked by `cr/version.json`
  (file hash). Verified: §8.3.42 Suspense is present and matches the raw text at
  the same line.
- **keyword-map.json is NOT a complete list.** It was hand-curated (71 keys) and
  missed newer keywords (Suspense, The Crowd Boos). Two safeguards now cover this:
  1. `rules.py keyword` **falls back to a full-text scan** when the curated map
     misses a term — a real keyword never returns empty.
  2. Rebuild the map from §8.x after a CR update:
     ```
     python fab-primer/scripts/rebuild_keyword_map.py
     ```
- **Trust rule for primer citations:** if `rules.py keyword` finds a rule via
  the full-text fallback (header shows "Source: full-text scan"), it's still a
  real CR rule — cite it normally. Rule-block extraction handles both `### id`
  (glossary) and `**8.x.y**` (keyword sections) marker formats.

### 3. Decklist Source — User provides

The user provides the decklist. Accept these formats:
- Fabrary URL: `https://fabrary.net/decks/...` → try to fetch and parse
- Fabrec URL: `https://fabrec.gg/...` → try to fetch and parse
- Pasted text in format: `2x Card Name (RED)` or `(2) Card Name` per line
- Hero name only → ask user for decklist or offer to search Fabrary

---

## Workflow

Follow this exact sequence. Each phase builds on the previous one.

### Phase 0: Load Decklist & Rules Overview

**Actions:**
1. Parse the decklist from user input into structured form:
   ```json
   {
     "hero": {"name": "...", "cardIdentifier": "..."},
     "weapons": [{"name": "...", "quantity": 1, ...}],
     "equipment": [
       {"name": "...", "zone": "head|chest|arms|legs", ...}
     ],
     "main_deck": [{"name": "...", "quantity": N, "pitch": "red|yellow|blue", ...}],
     "sideboard": [{"name": "...", "quantity": N, ...}]
   }
   ```
2. Run `python fab-primer/scripts/rules.py all-summaries` — load chapter summaries
3. Query goagain MCP for the hero card, all weapons, and all equipment

**Output to user:** Brief confirmation of decklist parsed, hero identified.

---

### Phase 1: Hero Analysis

**Goal:** Understand what the hero asks of the deckbuilder.

**Data loaded:**
- Hero card data (goagain MCP) — text box, intellect, life, talents, classes
- Weapon data (goagain MCP) — power, abilities, once-per-turn restrictions
- Equipment data (goagain MCP) — block values, abilities, battleworn/blade break
- `rules section 4.1` — Start of Game procedure
- `rules keyword "equipment"` — Equipment rules

**Analysis points:**
1. Hero text box — what strategy does it mandate?
   - "When you ..." triggers → synergy requirements
   - "Your X attacks get +Y" → archetype direction
   - Static abilities → deckbuilding constraints
2. Hero ability — activated or triggered? Cost? Payoff?
   **Bidirectional check (P1-2):** Is the ability's trigger/target restricted to YOUR
   turn? If not (e.g. "target attacking/defending card"), describe BOTH its offensive
   AND defensive use. A hero ability that doubles as a defensive tool is a separate
   gameplan dimension — don't miss it.
3. Weapon — how many zones? What's the attack pattern?
4. Equipment suite — defensive stats, build-around pieces, activated abilities.
   **Group equipment BY ZONE (head / chest / arms / legs / main-hand / off-hand).**
   CR §4.1.4a: a player selects **up to one arena-card per zone**; exactly one is
   equipped at game start (§4.1.8). So when a decklist lists two chests (or two
   legs), they are MUTUALLY EXCLUSIVE options — the player equips one, not both.
   Present them as alternatives ("胸: A 或 B，按对局选用"), never as simultaneously
   equipped. This is a strategic choice to showcase, not a contradiction.
5. Intellect value → hand size → pitch curve implications
6. Life total → aggressive vs. defensive posture

**Output:** A hero overview section (in Chinese) covering:
- Hero identity and lore (1-2 sentences)
- Core strategy premise
- Key stats (intellect, life, weapon power)
- Equipment zones: group pieces by zone; call out same-zone alternatives
- What the hero asks you to do

---

### Phase 2: Core Engine & Card Analysis

**Goal:** Identify the deck's central synergies and card choices.

**Data loaded:**
- ALL main deck cards (goagain MCP — fetch in batches of 10-20)
- `rules keyword "go again"` — action point economy
- `rules chapter 7` — combat chain mechanics
- `rules chapter 5` — playing cards & abilities

**Analysis points:**
1. **Pitch curve:** Count Red/Yellow/Blue distribution. Is it aggressive (red-heavy),
   midrange (yellow-balanced), or controlling (blue-heavy)?
2. **Cost curve:** 0-cost, 1-cost, 2-cost, 3+ cost distribution.
   Does the curve match the pitch strategy?
3. **Core synergies (3-5 combos):**
   - Identify card pairs/groups that create above-rate turns
   - Explain the sequence: "Play X → triggers Y → enables Z"
   - Reference the relevant CR rules for each interaction
   - **AB interaction traversal (P1-1):** After identifying the top 10-15 cards, do a
     pairwise scan of the engine's core pieces. For each pair (A, B), check:
     * Does A's keyword/trigger-condition match a numeric attribute of B?
       (e.g. A needs "discard 6+ power card" → B has power=6? Bingo.)
     * Does A's effect modify a value that B's effect then multiplies?
       (e.g. A "set base power to 6" → B "double base power" = 12. Layered.)
     * Does B produce a resource/token that A consumes?
       (e.g. B creates Vigor → A needs {r}. Closed loop.)
     These cross-card interactions are the most frequently missed synergy type
     — single-card analysis catches none of them.
4. **Power cards — with functional roles (P2-3):** Classify the top 10-15 cards by
   their ROLE in the deck, not just by importance:
   - **Signature / 招牌卡:** the card the deck is built around. Without it the
     engine doesn't function. Usually 1-2 cards.
   - **Bread & Butter / 主食:** the stable, repeatable value engine. Played
     almost every turn. Usually 2-4 cards.
   - **Payoff / 终结者:** the card that ends the game once the engine is online.
   - **Enabler / 启动器:** sets up the engine but isn't the engine itself.
   - **Disruption:** interrupts the opponent's plan (intimidate, Pummel, etc.).
   - **Flex / 灵活位:** cards that change based on matchup.
   For every card with ≥2 functions, add a **主/副** tag:
   "**主功能**（deck 为什么带它）/ **副功能**（额外收益）" — the primary function
   is the one the deck's engine depends on (P1-5).
5. **Value engines — as a CYCLE (P2-4):** Don't just enumerate token sources. Draw the
   closed loop: where tokens come from → what they convert into → how they regenerate.
   Then identify:
   - **断裂条件:** what stops the cycle? (e.g. "if Cheer source is the ONLY one
     and it gets disrupted")
   - **重启方法:** how does the deck restart a broken cycle? (e.g. "Tunic acts as
     a pseudo-token to restart the chain every 3 turns")
   The cycle/break/restart framing is used by every official Zero to Eighty guide.
6. **Deck manipulation (P1-6):** If any card has clash/opt/scry/bottom-deck effects,
   identify how it improves the engine's CONSISTENCY, not just its immediate payoff.
   (e.g. "Tough Smashup clash puts revealed reds on bottom → raises blue-hit
   probability for hero ability").
7. **Variance & consistency (P1-7):** If the engine contains ANY random element
   (top-deck, die roll, random discard), compute the approximate trigger probability
   and label the deck's variance: **高方差 / 中方差 / 低方差**. State the fail case
   explicitly (e.g. "roll 1 on Scabskin → brick turn"). This sets honest expectations.
8. **Missing-card analysis (P2-1):** For the hero's class, identify the top-5 to
   top-10 staple cards that most builds include but THIS decklist omits. For each
   omission, check if the absence is explained by the hero's engine arithmetic.
   (e.g. Guardian staple Sink Below absent in Lyath because halving makes it 2-def.)
   This explains the deckbuilder's DESIGN INTENT — why the list looks the way it does.
9. **Engine hypothesis verification (accuracy gate):** Before writing, state the
   1-3 engine assumptions the deck rests on. Verify EACH against card text.
   If the DB functionalText is ambiguous or looks incomplete for the hero or a
   key engine card, cross-check the oracle text (fabdb.net / brutebonanza.com /
   fabrec.gg) before asserting it. If a hypothesis can't be verified, flag it
   `[待核实]`. Pull definitions of EVERY token the engine touches.

**Output:** A core engine section covering:
- Pitch curve analysis (with a text table)
- 3-5 key synergies explained step by step
- Card-by-card breakdown of the most important 10-15 cards
- "Dream turn" walkthrough

---

### Phase 3: Gameplay Patterns

**Goal:** Explain how to pilot the deck turn-by-turn.

**Data loaded:**
- `rules chapter 4` — full turn structure (Start → Action → End, APUD)
- `rules section 7.0` — combat chain general rules
- `rules section 7.1` through `rules section 7.7` — each combat step

**Analysis points:**
1. **Opening hand:** What to look for? What's a keep vs. mulligan?
2. **Early game (turns 1-2):** Setup priorities, equipment blocks
3. **Mid game (turns 3-5):** Execute core engine, pressure windows
4. **Late game:** Fatigue considerations, deck-out risks
5. **Key decision points:**
   - When to block vs. take damage
   - When to arsenal vs. pitch a card
   - When to go wide vs. stack one big attack
6. **Combat sequencing:** How chain links should be ordered
7. **Alternate win condition / Plan B (P1-4):** Ask explicitly: "If the core engine is
   disrupted (weapon destroyed, key aura cleared, token chain broken), what is this
   deck's ALTERNATE path to victory?" Plan B is not just "replace card X with Y" —
   it's a DIFFERENT WIN CONDITION (fatigue/deck-out, life-total race, combo kill).
   Identify the alternate wincon and the cards that enable it.
8. **Bluff / mind-game lines (P2-5):** Check: does this deck have a resource/hand
   state that can mislead the opponent? (e.g. "hold 1 card + Tunic → opponent
   doesn't know if it's Pummel or an arsenal card"). If yes, describe the bluff
   pattern and what the opponent is forced to guess between.

**Output:** A gameplay patterns section covering:
- Mulligan guide
- Turn-by-turn priorities
- Key decision trees (block vs. race, arsenal choices)
- Common sequencing mistakes to avoid

---

### Phase 4: Matchup Analysis

**Goal:** Map out the competitive landscape.

**Data loaded:**
- All relevant hero keywords via goagain (what does the opponent do?)
- `rules keyword "..."` for each relevant opposing mechanic
- Cross-reference searches for key interactions

**Analysis points:**
1. **Qualitative tiers ONLY — never invent percentages.** Classify each matchup
   as 明显有利 / 有利 / 均势 / 劣势 / 明显劣势. The tier is a reasoned judgment,
   not a number. Do NOT write "55%", "40%", "48%" etc. unless you have a real
   data source for it (then cite it). A reasoned "均势" is more accurate than a
   made-up "48%".
2. For each tier, explain the REASON:
   - 有利: what does this deck exploit in the opponent's strategy? Which cards swing it?
   - 劣势: what does the opponent exploit in this deck? Can it be salvaged?
   - 均势: which decisions/skills decide it?
3. **For each matchup type** — use this 8-category framework (P1-3),
   which adds the "attack pattern" dimension (go-wide vs tall) and Earth/Setup
   as a distinct category. Go-wide and tall aggro demand DIFFERENT defensive
   tools from the deck (Toughness is great vs tall, weak vs go-wide):
   - **快攻(go-wide):** many small attacks (Cindra, Dash I/O, Arakni)
   - **快攻(tall):** fewer big attacks (Kayo, Victor, Levia)
   - **中速 / Midrange:** balanced threats + defense
   - **控制 / Control:** slow, defensive, wins late
   - **疲劳 / Fatigue:** wins by deck-out
   - **Combo / 奥术:** Wizard, Runeblade combo kills
   - **铺场 / Ally:** swarms of allies (Gravy Bones, Kassai)
   - **Setup / Earth:** late-game out-scale (Florian, Verdance, Pleiades)
   For each type, identify:
   - Key opposing cards to watch for
   - Your most important cards in the matchup
   - Who is the beatdown?

**Analysis method:**
- Classify opponents by archetype, not individual heroes (to keep it manageable)
- Use hero type/talent to infer matchup dynamics
- Be honest about bad matchups — don't oversell

**Output:** A matchup section with:
- Matchup table (archetype → 定性分级 → 关键应对 → 胜负手) — qualitative tiers only, no %
- 4-6 key matchup deep dives
- General sideboarding principles for each archetype

---

### Phase 5: Sideboard Guide

**Goal:** Provide a concrete sideboarding plan.

**Data loaded:**
- All sideboard cards (goagain MCP)
- Equipment sideboard options
- `rules section 4.1` — starting inventory and equipment rules

**Analysis points:**
1. **Core-to-sideboard ratio:** 45+15, 54+6, 60 main, or 72-12?
2. **Equipment swaps (P2-2):** Same-zone equipment are MUTUALLY EXCLUSIVE
   (CR §4.1.4a). A "swap" = choosing WHICH piece to equip. For each choice,
   fill a 3-column table: **装备件 | 选用场景 | 选择理由**. The reason column
   must link to a SPECIFIC engine need or opponent threat — not "seems good":
   - "Arcane Barrier 3 → blocks Kano's combo turn" (opponent threat)
   - "Tunic → restarts Vigor chain when it breaks" (engine need)
   - "Rampart → enables multiple blocks with floating {r}" (engine synergy)
3. **Card swaps per archetype:**
   - What comes OUT and why
   - What comes IN and why
   - How the game plan shifts
4. **Overlapping answers:** Cards that improve multiple matchups

**Output:** A sideboard section with:
- Sideboard card-by-card analysis
- Per-archetype swap table (OUT → IN)
- Equipment swap guide with **理由列**
- Deck size considerations (when to go above 60)

---

### Phase 6: Synthesis & Formatting

**Goal:** Assemble everything into a polished, publishable primer.

**Template:**
```markdown
# [Hero Name] — [Deck Archetype] Primer

> **格式:** Classic Constructed / Blitz
> **版本:** [Current set/metagame]
> **来源:** [decklist platform name + tournament name if provided]
> **作者:** AI-generated · 需人工审核
> **最后更新:** [Date]

---

## 一、英雄概述

[Phase 1 output — hero identity, stats, strategy premise]

## 二、核心引擎

### 2.1 Pitch 曲线
[Phase 2 — pitch distribution table]

### 2.2 关键协同
[Phase 2 — 3-5 synergy explanations]

### 2.3 核心单卡分析
[Phase 2 — card-by-card breakdown of top 10-15 cards]

### 2.4 梦想回合
[Phase 2 — ideal turn walkthrough]

## 三、游戏模式

### 3.1 起手与调度
[Phase 3 — opening hand guide]

### 3.2 回合优先级
[Phase 3 — turn-by-turn priorities]

### 3.3 关键决策
[Phase 3 — decision trees]

## 四、对战分析

[Phase 4 — matchup table with qualitative tiers (明显有利/有利/均势/劣势/明显劣势) + deep dives]

## 五、备牌指南

### 5.1 备牌单卡分析
[Phase 5 — sideboard card analysis]

### 5.2 换备方案
[Phase 5 — per-archetype swap tables]

### 5.3 装备替换
[Phase 5 — equipment swap guide]

## 六、元游戏定位

[Summary: where this deck sits in the meta, when to bring it, when to avoid it]

---

> ⚠️ **注意:** 本攻略由 AI 辅助生成。卡牌互动与对局评估基于规则分析，
> 未经实战验证。对局分级为定性判断而非数据。建议在实际对局中检验并调整。[需人工审核]
```

---

## Validation Rules

Before presenting the primer, run these checks:

1. **Card name validation:** Every card name in the primer must exist in the goagain
   database. If a name doesn't match, flag it.

2. **Rule reference validation (mechanical gate):** Every CR citation (e.g., §4.1.4a)
   must correspond to an actual rule/section in the CR index. Run the batch validator:
   ```
   python fab-primer/scripts/validate_citations.py fab-primer/output/<Hero>-Primer.md
   ```
   It exits non-zero and lists every §citation that doesn't resolve. A wrong or
   made-up citation is worse than none — fix or remove it. `publish.py` runs this
   automatically and FAILS the publish on any invalid citation (`--no-validate`
   escapes only for deliberate [待核实] cases).

3. **Deck size check:** Main deck (excluding hero/weapons/equipment) should be
   exactly 60 cards (or explain if it's not).

4. **Pitch count check:** Sum of R+Y+B should equal the main deck size.

5. **No invented percentages:** NEVER write matchup win-rate numbers unless
   data-backed (then cite the source). Use qualitative tiers (明显有利/有利/均势/
   劣势/明显劣势) with reasoning. Unverifiable engine claims are flagged
   `[待核实]`, not asserted.

---

## Output Language Rules

- **Primer content:** Simplified Chinese (简体中文)
- **Card names:** Keep original English
- **Keywords:** Keep original English (Go Again, Intimidate, Spectra, etc.)
- **Rule references:** Use format `§X.Y.Z` (e.g., `§7.3.4`)
- **Pitch values:** Red / Yellow / Blue (or R / Y / B for tables)

---

## Quality Guidelines

1. **Be concrete, not generic.** Don't say "this deck has good matchups against aggro."
   Say WHY: "Intimidate strips the opponent's hand, denying aggro decks the cards
   they need to maintain pressure."

2. **Reference the rules.** When explaining a synergy, cite the relevant CR section.
   "When X triggers (§6.1), it creates a triggered-layer (§1.6.2c) on the stack..."

3. **Acknowledge uncertainty.** FAB is a high-variance game. Never invent
   matchup percentages — use qualitative tiers (明显有利/有利/均势/劣势/明显劣势)
   and explain the reasoning. If a claim can't be verified from card text, mark
   it `[待核实]`.

4. **Sideboard with purpose.** Every card swap must have a reason. No
   "bring this in because it seems good."

5. **Keep it actionable.** The primer should help a player pick up the deck and
   understand 80% of the strategy within 15 minutes of reading.

---

## Mechanic Sourcing Discipline (strict — no self-assumed simplifications)

Every rule/mechanic statement in a primer must trace to ONE of:

1. **A card's DB functionalText** — paraphrase it, never invent abilities.
2. **A CR §citation that `validate_citations.py` resolves** — the defining rule
   for the keyword/mechanic.
3. **`[待核实]`** — explicitly flagged when no source exists.

Hard rules:

- For each keyword/mechanic the deck touches, run `rules keyword <X> --limit 3`
  and cite the DEFINING rule (the entry of the form "X is an ability keyword that
  means ..."). Header shows "Source: keyword map" or "Source: full-text scan" —
  both are real CR rules, cite them normally.
- **Card lookups use STRICT exact match** (`cards by_name name --strict`). A name
  that doesn't resolve exactly is flagged `[待核实]`, never silently substituted
  via partial match.
- **Never describe a mechanic from memory.** If neither the CR text nor card text
  covers a claim, mark it `[待核实]`, don't assert it.
- Matchup tiers (有利/均势/劣势) are reasoned qualitative judgments — allowed.
  But every MECHANIC claim inside them must still be sourced.

The citation validator (`validate_citations.py`) runs automatically in `publish.py`
and fails the publish on any invalid §citation.

---

## Standard Deliverable: Published Bundle

**The standard output of this skill is a self-contained bundle directory.** After
writing the Markdown primer, ALWAYS publish it (do NOT hand the user a bare .md
file or a standalone .html). The bundle bundles the Markdown, the HTML, and every
card image into one folder:

```
python fab-primer/scripts/publish.py fab-primer/output/<Hero>-Primer.md
```

Output layout (folder name = hero + publish timestamp so versions are
distinguishable):

```
output/<Hero>-20260802-153045/
├── <Hero>-Primer.md
├── <Hero>-Primer.html
└── images/                      # card images used by this primer
    ├── gravy-bones-shipwrecked-looter.webp
    └── ...
```

`publish.py` does everything in one command — no separate HTML step needed:
1. Extract every card mentioned in the primer (database-verified, no false positives)
2. Download any missing card images to the global cache (`fab-primer/images/`)
3. Copy card images into the bundle's `images/` dir
4. Copy the Markdown
5. Generate the HTML with image paths pointing at the local `images/` dir

Use `--no-download` to skip re-downloading when images are already cached.
`generate_html.py` exists as a lower-level tool and does NOT need to be run
manually — `publish.py` calls it internally.

The HTML includes:
- **Dark/light theme** — 18px base font (readable), line-height 1.8; the
  top-right button toggles light/dark, remembers the choice in
  `localStorage`, and defaults to the OS `prefers-color-scheme`
- **Card images** — real card art from Talishar CardImages repo when downloaded;
  SVG placeholders (card name, type, cost, pitch, keywords) as fallback
- **Pitch symbols** — `{r}` `{y}` `{b}` `{p}` rendered as colored dot badges
- **Card preview dock + tooltip** — hovering over any card name shows a **350px**
  preview. On wide screens the preview appears in a **fixed right-side dock**
  (in the page's blank margin): it stays in view while you scroll and never
  occludes the body text. When there isn't room on the right (narrow screens)
  it falls back to a viewport-clamped floating tooltip. Either way it is
  **never clipped** — not by `<pre>` code blocks' `overflow-x`, not by list
  items or table cells at the viewport edge. The pure-CSS `:hover` rule stays
  as a no-JS fallback, and `pre:has(.card-mention)` opts code blocks containing
  card names out of horizontal clipping. Works for card names in **paragraphs,
  lists, tables, code blocks, and even bolded/italicized/backticked text**
  (card-name wrapping runs before emphasis/code conversion)
- **Print stylesheet** — clean B&W output for printing (tooltips and toggle hidden)
- **Mobile responsive** — sidebar collapses below 900px

### Card Image Cache

Card images are cached in `fab-primer/images/{cardIdentifier}.webp` and tracked
in `fab-primer/images/cache_index.json`. Commands:

```
# Download images for a specific primer
python fab-primer/scripts/download_images.py --primer fab-primer/output/<Hero>-Primer.md

# Download images for a decklist
python fab-primer/scripts/download_images.py --decklist deck.txt

# Download specific cards
python fab-primer/scripts/download_images.py --cards "Command and Conquer" "Pulping"

# Download all 4960 card images (slow!)
python fab-primer/scripts/download_images.py --all --max 50
```

**Image source** (verified working):
- Talishar CardImages repo via raw.githubusercontent.com:
  `media/uploaded/public/cardimages/english/{identifier with underscores}.webp`
  (e.g. `command-and-conquer-red` → `command_and_conquer_red.webp`)
- Fallback: SVG placeholder (always works, no network needed)
