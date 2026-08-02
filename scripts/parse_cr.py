#!/usr/bin/env python3
"""
FAB Comprehensive Rules Parser & Slicer.

Parses the official CR text file (en-fab-cr.txt) into:
  1. A structured JSON tree (cr_tree.json)
  2. Level 1 chapter summary stub files (cr/summaries/*.md)
  3. Level 2 atomic rule section files (cr/sections/*.md)
  4. Retrieval indexes (cr/index.json, cr/keyword-map.json)

Usage:
  python parse_cr.py <path-to-en-fab-cr.txt>
  python parse_cr.py --summarize   # also generate LLM-ready summary prompts
"""

import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

# ── Configuration ──────────────────────────────────────────────────────────
PROJECT_ROOT = Path(__file__).resolve().parent.parent  # fab-primer/
CR_DIR = PROJECT_ROOT / "cr"
SUMMARIES_DIR = CR_DIR / "summaries"
SECTIONS_DIR = CR_DIR / "sections"

# Chapter definitions: (heading_text, slug, skip_content)
# heading_text is the exact text at the start of the chapter
CHAPTERS = [
    ("1 Game Concepts",           "01-game-concepts",        False),
    ("1 Glossary",                "01-glossary",             False),  # part of Ch1
    ("2 Object Properties",       "02-object-properties",    False),
    ("2 Acknowledgments",         None,                      True),   # skip credits
    ("3 Zones",                   "03-zones",                False),
    ("4 Game Structure",          "04-game-structure",       False),
    ("5 Layers, Cards, & Abilities", "05-layers-cards-abilities", False),
    ("6 Effects",                 "06-effects",              False),
    ("7 Combat",                  "07-combat",               False),
    ("8 Keywords",                "08-keywords",             False),
    ("9 Additional Rules",        "09-additional-rules",     False),
]

# Non-substantive chapters to exclude from summaries
SKIP_CHAPTERS = {None}

# ── Regex Patterns ─────────────────────────────────────────────────────────
# Chapter heading:  "1 Game Concepts" (number + space + capital letter)
RE_CHAPTER = re.compile(r'^(\d+) ([A-Z][A-Za-z ,&\-]+)$')

# Section heading: "1.0 General", "7.1 Layer Step"
RE_SECTION = re.compile(r'^(\d+)\.(\d+) ([A-Z][A-Za-z ,&\-/\']+)$')

# Rule entry: "1.0.1 The rules...", "1.0.1a If an effect..."
RE_RULE = re.compile(r'^(\d+)\.(\d+)\.(\d+)([a-z]?) (.*)$')

# Glossary entry (special): "1.-1.1 (1H)"
RE_GLOSSARY = re.compile(r'^1\.-1\.(\d+) (.*)$')

# Section references: "[1.2.3]", "[8.5.55a]", "[7.6]", "[3.0.12]"
RE_REF_3 = re.compile(r'\[(\d+)\.(\d+)\.(\d+)([a-z]?)\]')
RE_REF_2 = re.compile(r'\[(\d+)\.(\d+)\]')  # Two-part ref: [7.6]

# Keyword definition pattern: "8.X.Y KeywordName" followed by description
RE_KEYWORD_DEF = re.compile(r'^8\.\d+\.\d+ ([A-Z][A-Za-z /]+)$')


def detect_chapter(line_num, text):
    """Detect if a line is a chapter heading. Returns (slug, skip) or (None, False)."""
    m = RE_CHAPTER.match(text)
    if not m:
        return None, False
    for heading, slug, skip in CHAPTERS:
        if heading == text:
            return slug, skip
    return None, False


def parse_cr(filepath):
    """Parse the CR text file into a structured tree.

    Returns:
        tree: list of chapter dicts, each with {slug, title, sections: [...]}
        flat: list of all rule dicts, each with {id, title, chapter, section, content, refs}
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # Strip line numbers (format: "LINE_NUM\tTEXT")
    cleaned = []
    for line in lines:
        line = line.rstrip('\n\r')
        parts = line.split('\t', 1)
        if len(parts) == 2:
            cleaned.append(parts[1])
        else:
            cleaned.append(line)

    tree = []
    flat = []
    current_chapter = None
    current_section = None
    in_skip = False

    for line_num, raw_line in enumerate(cleaned, start=1):
        text = raw_line.strip()
        if not text:
            continue

        # ── Chapter detection ──
        chapter_slug, skip = detect_chapter(line_num, text)
        if chapter_slug is not None:
            in_skip = skip
            if skip:
                current_chapter = None
                current_section = None
                continue
            current_chapter = {
                "slug": chapter_slug,
                "title": text,
                "number": int(text.split()[0]),
                "line_start": line_num,
                "sections": []
            }
            # Find the main chapter heading (not Glossary)
            # Special handling: Glossary is part of Chapter 1
            if "glossary" in chapter_slug.lower():
                # Attach to existing chapter 1 if present
                existing = next((c for c in tree if c["slug"] == "01-game-concepts"), None)
                if existing:
                    current_chapter = existing
                else:
                    tree.append(current_chapter)
            else:
                tree.append(current_chapter)
            current_section = None
            continue

        if in_skip:
            continue

        # ── Section detection ──
        m_sec = RE_SECTION.match(text)
        if m_sec:
            if current_chapter is None:
                # Orphan section — create a placeholder chapter
                current_chapter = {
                    "slug": f"unknown-{m_sec.group(1)}",
                    "title": f"Chapter {m_sec.group(1)}",
                    "number": int(m_sec.group(1)),
                    "line_start": line_num,
                    "sections": []
                }
                tree.append(current_chapter)

            current_section = {
                "id": f"{m_sec.group(1)}.{m_sec.group(2)}",
                "title": text,
                "chapter": current_chapter["slug"],
                "rules": []
            }
            current_chapter["sections"].append(current_section)
            flat.append({
                "id": current_section["id"],
                "title": text,
                "chapter": current_chapter["slug"],
                "chapter_title": current_chapter["title"],
                "section_id": current_section["id"],
                "section_title": text,
                "content": text,
                "is_section_heading": True,
                "refs": [],
                "line": line_num,
            })
            continue

        # ── Glossary entry detection ──
        m_gloss = RE_GLOSSARY.match(text)
        if m_gloss:
            if current_chapter is None:
                continue
            rule_id = f"1.-1.{m_gloss.group(1)}"
            rule_text = m_gloss.group(2)
            # Glossary entries may span next lines (description follows the title line)
            # We'll collect them in a second pass
            section_slug = current_chapter["slug"]
            entry = {
                "id": rule_id,
                "title": f"Glossary: {rule_text}",
                "chapter": section_slug,
                "chapter_title": current_chapter["title"],
                "section_id": "1.-1",
                "section_title": "Glossary",
                "content": text,
                "is_glossary": True,
                "refs": [],
                "line": line_num,
            }
            flat.append(entry)
            # Add to a special "Glossary" section in the chapter
            gloss_section = next(
                (s for s in current_chapter["sections"] if s["id"] == "1.-1"), None
            )
            if gloss_section is None:
                gloss_section = {"id": "1.-1", "title": "Glossary", "chapter": section_slug, "rules": []}
                current_chapter["sections"].append(gloss_section)
            gloss_section["rules"].append(entry)
            continue

        # ── Rule detection ──
        m_rule = RE_RULE.match(text)
        if m_rule:
            if current_chapter is None:
                continue
            chapter_num = m_rule.group(1)
            section_num = m_rule.group(2)
            rule_num = m_rule.group(3)
            letter = m_rule.group(4)
            rule_text = m_rule.group(5)

            rule_id = f"{chapter_num}.{section_num}.{rule_num}{letter}"
            section_id = f"{chapter_num}.{section_num}"

            # Find or create the section
            if current_section is None or current_section["id"] != section_id:
                # Find existing section or create one
                existing_sec = next(
                    (s for s in current_chapter["sections"] if s["id"] == section_id), None
                )
                if existing_sec:
                    current_section = existing_sec
                else:
                    current_section = {
                        "id": section_id,
                        "title": f"Section {section_id}",
                        "chapter": current_chapter["slug"],
                        "rules": []
                    }
                    current_chapter["sections"].append(current_section)

            # Extract cross-references (both two-part and three-part)
            refs = []
            for m in RE_REF_3.findall(rule_text):
                refs.append(f"{m[0]}.{m[1]}.{m[2]}{m[3]}")
            for m in RE_REF_2.findall(rule_text):
                ref = f"{m[0]}.{m[1]}"
                if ref not in refs:
                    refs.append(ref)

            entry = {
                "id": rule_id,
                "title": f"Rule {rule_id}",
                "chapter": current_chapter["slug"],
                "chapter_title": current_chapter["title"],
                "section_id": section_id,
                "section_title": current_section["title"],
                "content": text,
                "is_rule": True,
                "refs": refs,
                "line": line_num,
            }
            flat.append(entry)
            current_section["rules"].append(entry)
            continue

        # ── Non-matching lines (continuation text, examples, notes) ──
        # Attach to the most recent entry as extra content
        if flat:
            flat[-1]["content"] += "\n" + text

    return tree, flat


def build_indexes(flat):
    """Build index.json and keyword-map.json from flat rule list."""
    # Full index
    index = []
    for entry in flat:
        index.append({
            "id": entry["id"],
            "title": entry["title"],
            "chapter": entry["chapter"],
            "chapter_title": entry.get("chapter_title", ""),
            "section_id": entry.get("section_id", ""),
            "section_title": entry.get("section_title", ""),
            "line": entry.get("line", 0),
            "refs": entry.get("refs", []),
        })

    # Keyword map: maps keywords → relevant rule IDs
    keyword_map = defaultdict(list)

    # Manual keyword → rule mapping for Chapter 8 (Keywords)
    # These are the specific sections that define each keyword
    KEYWORD_RULES = {
        # Type Keywords (8.1)
        "action": ["8.1.1"],
        "attack reaction": ["8.1.2"],
        "defense reaction": ["8.1.3"],
        "equipment": ["8.1.4"],
        "hero": ["8.1.5"],
        "instant": ["8.1.6"],
        "weapon": ["8.1.7"],
        "ally": ["8.1.8"],
        "aura": ["8.1.9"],
        "item": ["8.1.10"],
        "landmark": ["8.1.11"],
        "mentor": ["8.1.12"],
        "resource": ["8.1.13"],

        # Subtype Keywords (8.2)
        "1h": ["8.2.1"],
        "2h": ["8.2.2"],
        "affliction": ["8.2.3"],
        "arrow": ["8.2.4"],
        "ash": ["8.2.5"],
        "attack": ["8.2.6"],
        "bow": ["8.2.7"],
        "construct": ["8.2.8"],
        "dagger": ["8.2.9"],
        "figment": ["8.2.10"],
        "invocation": ["8.2.11"],
        "off-hand": ["8.2.12"],
        "sword": ["8.2.13"],
        "trap": ["8.2.14"],

        # Ability Keywords (8.3)
        "attack ability": ["8.3.1"],
        "battleworn": ["8.3.2"],
        "blade break": ["8.3.3"],
        "blood debt": ["8.3.4"],
        "boost": ["8.3.5"],
        "charge": ["8.3.6"],
        "combo": ["8.3.7"],
        "crush": ["8.3.8"],
        "dominate": ["8.3.9"],
        "go again": ["8.3.10"],
        "intimidate": ["8.3.11"],
        "overpower": ["8.3.12"],
        "phantasm": ["8.3.13"],
        "reprise": ["8.3.14"],
        "spectra": ["8.3.15"],
        "spellvoid": ["8.3.16"],
        "temper": ["8.3.17"],
        "transcend": ["8.3.18"],
        "ward": ["8.3.19"],

        # Effect Keywords (8.5)
        "banish": ["8.5.1"],
        "create": ["8.5.2"],
        "destroy": ["8.5.3"],
        "discard": ["8.5.4"],
        "draw": ["8.5.5"],
        "gain life": ["8.5.6"],
        "heal": ["8.5.7"],
        "hit": ["8.5.8"],
        "mark": ["8.5.50"],
        "pitch": ["8.5.9"],
        "prevent": ["8.5.10"],
        "reveal": ["8.5.11"],
        "search": ["8.5.12"],
        "transform": ["8.5.13"],
        "tribute": ["8.5.14"],
        "fused": ["8.5.15"],
        "clash": ["8.5.16"],
        "contract": ["8.5.17"],
        "decompose": ["8.5.18"],
        "fealty": ["8.5.19"],
        "material": ["8.5.20"],
        "name a card": ["8.5.21"],
        "silver": ["8.5.22"],
        "stealth": ["8.5.23"],
        "target": ["8.5.24"],
    }

    # Map keywords to all rule IDs that mention them
    for entry in flat:
        content_lower = entry["content"].lower()
        entry_id = entry["id"]

        # Add to keyword map if rule ID matches a known keyword rule
        for keyword, rule_ids in KEYWORD_RULES.items():
            if entry_id in rule_ids or any(
                entry_id.startswith(rid) for rid in rule_ids
            ):
                keyword_map[keyword].append(entry_id)

        # Also index general rules that mention keywords in their text
        for keyword in KEYWORD_RULES:
            if keyword in content_lower and entry_id not in keyword_map[keyword]:
                keyword_map[keyword].append(entry_id)

    return index, dict(keyword_map)


def generate_summaries(tree, flat):
    """Generate chapter summary stub files and a prompt for LLM summarization."""
    summaries_prompt = []
    chapter_outlines = {}

    for chapter in tree:
        slug = chapter["slug"]
        title = chapter["title"]

        # Collect all section headings
        sections = []
        for sec in chapter["sections"]:
            sections.append({
                "id": sec["id"],
                "title": sec["title"],
                "rule_count": len(sec.get("rules", [])),
            })

        chapter_outlines[slug] = {
            "title": title,
            "slug": slug,
            "sections": sections,
            "total_rules": sum(s["rule_count"] for s in sections),
        }

        # Build the LLM summarization prompt for this chapter
        section_list = "\n".join(
            f"  - {s['id']} {s['title']} ({s['rule_count']} rules)"
            for s in sections
        )
        prompt_entry = f"""
## {title} ({slug})

**Sections:**
{section_list}

**Total rules: {chapter_outlines[slug]['total_rules']}**

Please write a 250-400 word summary of this chapter that:
1. Lists the key concepts a deck strategist needs to know
2. Explains the most important rules for competitive play
3. Notes any rules that frequently cause confusion
4. Uses plain language, not legalese

Write the summary in Chinese (for a Chinese-speaking FAB player audience).
"""
        summaries_prompt.append(prompt_entry)

        # Write a stub summary file
        stub_path = SUMMARIES_DIR / f"{slug}.md"
        stub_content = f"""---
chapter: {title}
slug: {slug}
sections: {len(sections)}
total_rules: {chapter_outlines[slug]['total_rules']}
status: stub  # Replace with LLM-generated summary
---

# {title}

<!-- TODO: Replace this stub with LLM-generated summary -->
<!-- Use the prompt in summaries_prompt.md -->

## Sections

{section_list}

## Summary

*(待 LLM 生成 — 见 summaries_prompt.md)*
"""
        stub_path.write_text(stub_content, encoding="utf-8")

    # Write the full LLM prompt
    prompt_path = CR_DIR / "summaries_prompt.md"
    full_prompt = f"""# FAB Comprehensive Rules — Chapter Summary Generation Prompt

You are a Flesh and Blood TCG rules expert. For each chapter below, write a concise
summary (250-400 words) that helps a deck strategist understand the key concepts.

The summaries will be used by an AI Agent (Claude) to know which chapter to search
when answering rules questions during deck primer generation.

Write ALL summaries in **Chinese** (Simplified Chinese / 简体中文).
Keep card names, keywords, and game terms in their original English.

---
{''.join(summaries_prompt)}
"""
    prompt_path.write_text(full_prompt, encoding="utf-8")

    return chapter_outlines


def write_atomic_sections(flat):
    """Write Level 2 atomic rule section files."""
    SECTIONS_DIR.mkdir(parents=True, exist_ok=True)

    # Group by section_id for cohesive files
    by_section = defaultdict(list)
    for entry in flat:
        section_id = entry.get("section_id", "unknown")
        by_section[section_id].append(entry)

    section_count = 0
    for section_id, entries in by_section.items():
        # Determine filename
        chapter_slug = entries[0].get("chapter", "unknown")
        safe_id = section_id.replace(".", "-")

        # For Chapter 8 (Keywords), use keyword names
        if chapter_slug == "08-keywords" and entries:
            # Extract keyword name from the first rule's title
            first_content = entries[0].get("content", "")
            # Try to extract the keyword name
            keyword_name = safe_id  # fallback

        filename = f"{chapter_slug}__{safe_id}.md"
        filepath = SECTIONS_DIR / filename

        # Build frontmatter
        section_title = entries[0].get("section_title", f"Section {section_id}")
        chapter_title = entries[0].get("chapter_title", "")

        frontmatter = f"""---
id: "{section_id}"
section_title: "{section_title}"
chapter: "{chapter_slug}"
chapter_title: "{chapter_title}"
rule_count: {len(entries)}
---

# {section_title}

> Chapter: {chapter_title}

"""
        content = frontmatter
        for entry in entries:
            if entry.get("is_section_heading"):
                content += f"\n## {entry['title']}\n\n"
            else:
                rule_id = entry["id"]
                rule_content = entry.get("content", "")
                # Strip leading rule number prefix (e.g., "7.0.1 ", "1.0.1a ") for clean display
                # Pattern: optional "Chapter.Section.RuleLetter " at the beginning
                prefix_pattern = re.match(
                    r'^' + re.escape(rule_id) + r'\s+',
                    rule_content
                )
                if prefix_pattern:
                    rule_content = rule_content[prefix_pattern.end():]
                if entry.get("is_glossary"):
                    content += f"### {rule_id}\n\n{rule_content}\n\n"
                else:
                    content += f"**{rule_id}** {rule_content}\n\n"

        filepath.write_text(content, encoding="utf-8")
        section_count += 1

    return section_count


def main():
    if len(sys.argv) < 2:
        print("Usage: python parse_cr.py <path-to-en-fab-cr.txt> [--summarize]")
        sys.exit(1)

    filepath = sys.argv[1]
    do_summarize = "--summarize" in sys.argv

    if not os.path.exists(filepath):
        print(f"Error: File not found: {filepath}")
        sys.exit(1)

    print(f"Parsing: {filepath}")

    # Step 1: Parse
    tree, flat = parse_cr(filepath)
    print(f"  Parsed {len(tree)} chapters, {len(flat)} rule entries")

    # Step 2: Build indexes
    index, keyword_map = build_indexes(flat)

    index_path = CR_DIR / "index.json"
    with open(index_path, 'w', encoding='utf-8') as f:
        json.dump(index, f, ensure_ascii=False, indent=2)
    print(f"  Wrote index: {index_path} ({len(index)} entries)")

    kw_path = CR_DIR / "keyword-map.json"
    with open(kw_path, 'w', encoding='utf-8') as f:
        json.dump(keyword_map, f, ensure_ascii=False, indent=2)
    print(f"  Wrote keyword map: {kw_path} ({len(keyword_map)} keywords)")

    # Step 3: Save tree
    tree_path = CR_DIR / "cr_tree.json"
    # Simplify tree for JSON (remove raw content)
    simple_tree = []
    for ch in tree:
        simple_ch = {
            "slug": ch["slug"],
            "title": ch["title"],
            "number": ch["number"],
            "sections": []
        }
        for sec in ch["sections"]:
            simple_sec = {
                "id": sec["id"],
                "title": sec["title"],
                "rule_count": len(sec.get("rules", [])),
                "rule_ids": [r["id"] for r in sec.get("rules", [])]
            }
            simple_ch["sections"].append(simple_sec)
        simple_tree.append(simple_ch)

    with open(tree_path, 'w', encoding='utf-8') as f:
        json.dump(simple_tree, f, ensure_ascii=False, indent=2)
    print(f"  Wrote tree: {tree_path}")

    # Step 4: Generate summaries
    chapter_outlines = generate_summaries(tree, flat)
    print(f"  Wrote {len(chapter_outlines)} chapter summary stubs to {SUMMARIES_DIR}")

    # Step 5: Write atomic sections
    section_count = write_atomic_sections(flat)
    print(f"  Wrote {section_count} atomic section files to {SECTIONS_DIR}")

    if do_summarize:
        prompt_path = CR_DIR / "summaries_prompt.md"
        print(f"\n[SUMMARIZE] Prompt ready: {prompt_path}")
        print("   Feed this to Claude to generate chapter summaries in Chinese.")
    else:
        print(f"\n[DONE] Parsing complete. Run with --summarize to generate LLM summary prompt.")

    # Print chapter stats
    print("\n── Chapter Breakdown ──")
    for ch in simple_tree:
        total = sum(s["rule_count"] for s in ch["sections"])
        print(f"  {ch['title']}: {len(ch['sections'])} sections, {total} rules")


if __name__ == "__main__":
    main()
