#!/usr/bin/env python3
"""
FAB Comprehensive Rules — Retrieval Module.

Provides fast lookup of CR sections for use by the FAB Primer Skill.
Designed to be called both as a CLI tool and imported as a Python module.

Usage:
  # Level 1: Chapter summaries (lightweight, for initial Skill context)
  rules all-summaries              # All chapter summaries
  rules summary 07-combat          # One chapter summary

  # Level 2: Atomic sections (precise rules text)
  rules section 7.0                # One section by ID
  rules sections 7.0 7.1 7.3      # Multiple sections

  # Keyword search
  rules keyword "go again"         # Find all rules about a keyword
  rules keyword "combat chain"     # Fuzzy match on keyword names

  # Chapter dump (for deep dives)
  rules chapter 7                  # Full text of a chapter (all sections)

  # Cross-reference lookup
  rules refs 1.2.3                 # Rules that reference this rule

  # Search by rule ID
  rules rule 7.0.1                 # Exact rule lookup

  # Index operations
  rules list-chapters              # List all chapter slugs and titles
  rules list-sections <chapter>    # List all sections in a chapter
  rules list-keywords              # List all indexed keywords

Output formats:
  --json         Output as JSON (for programmatic use)
  --markdown     Output as markdown (default, for LLM consumption)
  --compact      Minimal output (rule IDs only, no content)
"""

import json
import os
import re
import sys
from pathlib import Path

# ── Configuration ──────────────────────────────────────────────────────────
PROJECT_ROOT = Path(__file__).resolve().parent.parent  # fab-primer/
CR_DIR = PROJECT_ROOT / "cr"
SECTIONS_DIR = CR_DIR / "sections"
SUMMARIES_DIR = CR_DIR / "summaries"

# ── Lazy-loaded indexes ────────────────────────────────────────────────────
_index = None
_keyword_map = None
_tree = None


def _load_index():
    global _index
    if _index is None:
        with open(CR_DIR / "index.json", "r", encoding="utf-8") as f:
            _index = json.load(f)
    return _index


def _load_keyword_map():
    global _keyword_map
    if _keyword_map is None:
        with open(CR_DIR / "keyword-map.json", "r", encoding="utf-8") as f:
            _keyword_map = json.load(f)
    return _keyword_map


def _load_tree():
    global _tree
    if _tree is None:
        with open(CR_DIR / "cr_tree.json", "r", encoding="utf-8") as f:
            _tree = json.load(f)
    return _tree


# ── Section file resolution ────────────────────────────────────────────────
def _section_filename(section_id):
    """Convert a section ID like '7.0' to its filename."""
    index = _load_index()
    # Find the chapter slug for this section
    for entry in index:
        if entry["id"] == section_id or entry.get("section_id") == section_id:
            chapter_slug = entry["chapter"]
            safe_id = section_id.replace(".", "-")
            return f"{chapter_slug}__{safe_id}.md"
    return None


def _read_section_file(section_id):
    """Read a full atomic section file by section ID."""
    filename = _section_filename(section_id)
    if filename is None:
        return None
    filepath = SECTIONS_DIR / filename
    if filepath.exists():
        return filepath.read_text(encoding="utf-8")
    return None


# ── Search helpers ─────────────────────────────────────────────────────────
def _fuzzy_match_keywords(query):
    """Find keywords that match the query string."""
    keyword_map = _load_keyword_map()
    query_lower = query.lower().strip()

    # Exact match
    if query_lower in keyword_map:
        return [query_lower]

    # Prefix match
    matches = [k for k in keyword_map if k.startswith(query_lower)]

    # Contains match
    if not matches:
        matches = [k for k in keyword_map if query_lower in k]

    # Word-level match (each word in query must appear in keyword)
    if not matches:
        query_words = query_lower.split()
        matches = [
            k for k in keyword_map
            if all(w in k for w in query_words)
        ]

    return matches


# ── Output formatters ──────────────────────────────────────────────────────
def _format_markdown(title, sections):
    """Format retrieval results as clean markdown."""
    lines = [f"# {title}\n"]
    for sec in sections:
        lines.append(sec)
        lines.append("\n---\n")
    return "\n".join(lines)


def _format_compact(title, items):
    """Minimal output: just IDs and titles."""
    lines = [f"# {title}"]
    for item in items:
        if isinstance(item, dict):
            lines.append(f"- {item.get('id', '?')}: {item.get('title', '?')}")
        else:
            lines.append(f"- {item}")
    return "\n".join(lines)


# ── Query functions ────────────────────────────────────────────────────────

def all_summaries():
    """Return all chapter summaries (Level 1 context)."""
    tree = _load_tree()
    parts = []
    for chapter in tree:
        slug = chapter["slug"]
        summary_path = SUMMARIES_DIR / f"{slug}.md"
        if summary_path.exists():
            parts.append(summary_path.read_text(encoding="utf-8"))
    return "\n\n---\n\n".join(parts)


def chapter_summary(slug):
    """Return one chapter summary."""
    summary_path = SUMMARIES_DIR / f"{slug}.md"
    if summary_path.exists():
        return summary_path.read_text(encoding="utf-8")
    return f"# Summary not found: {slug}"


def section(section_id):
    """Return one atomic section by ID (e.g., '7.0', '3.1')."""
    content = _read_section_file(section_id)
    if content:
        return content
    # Try looking up by exact rule ID
    index = _load_index()
    for entry in index:
        if entry["id"] == section_id:
            # Found as a rule — return its parent section
            parent_id = entry.get("section_id")
            if parent_id:
                return _read_section_file(parent_id)
    return f"# Section not found: {section_id}"


def sections(*section_ids):
    """Return multiple atomic sections."""
    parts = []
    for sid in section_ids:
        content = section(sid)
        if content and not content.startswith("# Section not found"):
            parts.append(content)
    return "\n\n---\n\n".join(parts) if parts else "# No sections found"


def _find_next_rule_start(content, start):
    """Index of the next rule marker after `start`.

    The slices use two marker styles: "### <id>" (glossary) and "**<id>**"
    (keyword/effect sections §8.3-§8.6). Handles both.
    """
    positions = [content.find("\n### ", start)]
    for m in re.finditer(r'\n\*\*(\d+(?:\.\d+)*)', content[start:]):
        positions.append(start + m.start())
    positions = [p for p in positions if p != -1]
    return min(positions) if positions else -1


def _extract_rule_block(rule_id):
    """Extract a single rule block for `rule_id` from its parent section.

    Cheap alternative to dumping whole sections: returning only the matched rule
    blocks keeps output tiny (tokens cheap). Handles both marker formats used by
    the slices — "### <id>" (glossary) and "**<id>**" (§8.3-8.6 keyword sections).
    """
    index = _load_index()
    entry = next((e for e in index if e["id"] == rule_id), None)
    if not entry:
        return None
    parent = entry.get("section_id")
    if not parent:
        return None
    content = _read_section_file(parent)
    if not content:
        return None
    for marker in (f"### {rule_id}\n", f"**{rule_id}**"):
        idx = content.find(marker)
        if idx != -1:
            end = _find_next_rule_start(content, idx + len(marker))
            block = content[idx:end].rstrip() if end != -1 else content[idx:].rstrip()
            return f"[{entry.get('section_title', parent)}]\n{block}"
    return None


def _rule_sort_key(rule_id):
    """Natural sort for dotted rule IDs (1.9.3 < 1.15.1 < 2.1)."""
    return [int(p) if p.isdigit() else 0 for p in rule_id.split(".")]


def _fulltext_match_rule_ids(query):
    """Find rule IDs whose block text mentions the query (case-insensitive).

    Fallback for keywords missing from the hand-curated keyword-map (e.g.
    Suspense, The Crowd Boos). Scans the section files — cheap, the whole CR
    is only a few hundred KB.
    """
    q = query.lower().strip()
    index = _load_index()
    section_ids = sorted({e["section_id"] for e in index if e.get("section_id")})
    found = set()
    for sid in section_ids:
        content = _read_section_file(sid)
        if not content or q not in content.lower():
            continue
        for entry in index:
            if entry.get("section_id") != sid:
                continue
            block = _extract_rule_block(entry["id"])
            if block and q in block.lower():
                found.add(entry["id"])
    return found


def keyword_search(query, brief=False, limit=None):
    """Search for rules matching a keyword.

    brief=True (the CLI default) returns ONLY the matched rule blocks instead of
    dumping whole sections — typically 10-50x smaller output. limit caps the
    number of blocks returned. Pass brief=False (--full) to get whole sections.

    Looks up the keyword-map first; if the hand-curated map has no entry for the
    term, falls back to a full-text scan of the section files so new keywords
    still resolve.
    """
    matched_keywords = _fuzzy_match_keywords(query)
    keyword_map = _load_keyword_map()
    all_rule_ids = set()
    for kw in matched_keywords:
        all_rule_ids.update(keyword_map.get(kw, []))

    source = "keyword map"
    if not all_rule_ids:
        all_rule_ids = _fulltext_match_rule_ids(query)
        source = "full-text scan"
        if not all_rule_ids:
            return f"# No rules found matching: {query} (keyword map + full-text scan)"
    if not matched_keywords:
        matched_keywords = [query]

    header = f"# Keyword Search: {query}"
    header += f"\nMatched keywords: {', '.join(matched_keywords)}"
    header += f"\nSource: {source} · Found {len(all_rule_ids)} rules"
    if brief:
        header += " (brief mode - per-rule blocks; use --full for whole sections)"
    if limit:
        header += f", showing up to {limit}"
    header += "\n"

    if brief:
        blocks = []
        for rid in sorted(all_rule_ids, key=_rule_sort_key):
            b = _extract_rule_block(rid)
            if b:
                blocks.append(b)  # block already carries its own "### <rid>" marker
            if limit and len(blocks) >= limit:
                break
        if not blocks:
            return header + "\n(no individual rule text available - try --full)"
        return header + "\n\n" + "\n\n".join(blocks)

    # Full mode: whole sections containing matched rules
    section_ids = set()
    index = _load_index()
    for entry in index:
        if entry["id"] in all_rule_ids:
            sid = entry.get("section_id")
            if sid:
                section_ids.add(sid)

    parts = []
    for sid in sorted(section_ids):
        content = _read_section_file(sid)
        if content:
            parts.append(content)

    header += f"across {len(parts)} sections\n"
    return header + "\n\n---\n\n".join(parts)


def chapter_full(chapter_num):
    """Return the full text of an entire chapter."""
    index = _load_index()
    chapter_num = str(chapter_num)

    # Find chapter slug
    chapter_slug = None
    chapter_title = None
    for entry in index:
        cid = entry.get("chapter", "")
        # chapter slug format: "07-combat"
        if cid.startswith(f"{int(chapter_num):02d}-"):
            chapter_slug = cid
            chapter_title = entry.get("chapter_title", "")
            break

    if chapter_slug is None:
        return f"# Chapter not found: {chapter_num}"

    # Collect all unique section IDs
    section_ids = set()
    for entry in index:
        if entry.get("chapter") == chapter_slug:
            sid = entry.get("section_id")
            if sid:
                section_ids.add(sid)

    # Read all section files
    parts = []
    for sid in sorted(section_ids):
        content = _read_section_file(sid)
        if content:
            parts.append(content)

    header = f"# {chapter_title}\n\n"
    return header + "\n\n---\n\n".join(parts)


def rule_by_id(rule_id):
    """Look up a specific rule by its ID (e.g., '7.0.1', '1.2.3a')."""
    index = _load_index()
    for entry in index:
        if entry["id"] == rule_id:
            # Return the parent section, highlighting the rule
            parent_id = entry.get("section_id")
            if parent_id:
                content = _read_section_file(parent_id)
                if content:
                    return f"# Rule {rule_id} (in section {parent_id})\n\n{content}"
    return f"# Rule not found: {rule_id}"


def refs(rule_id):
    """Find all rules that reference a specific rule ID (cross-references).

    Supports both two-part (e.g., '7.6') and three-part (e.g., '1.2.3') references.
    """
    index = _load_index()
    referencing = []

    for entry in index:
        refs_list = entry.get("refs", [])
        if rule_id in refs_list:
            referencing.append(entry)

    if not referencing:
        return f"# No rules reference: {rule_id}"

    # Group by section
    section_ids = set()
    for entry in referencing:
        sid = entry.get("section_id")
        if sid:
            section_ids.add(sid)

    parts = []
    for sid in sorted(section_ids):
        content = _read_section_file(sid)
        if content:
            parts.append(content)

    header = f"# Rules referencing {rule_id}\n"
    header += f"{len(referencing)} rules across {len(parts)} sections\n\n"

    return header + "\n\n---\n\n".join(parts)


def list_chapters():
    """List all chapter slugs and titles."""
    tree = _load_tree()
    lines = ["# Chapters"]
    for ch in tree:
        total = sum(s["rule_count"] for s in ch["sections"])
        lines.append(f"- **{ch['slug']}**: {ch['title']} ({len(ch['sections'])} sections, {total} rules)")
    return "\n".join(lines)


def list_sections(chapter_slug):
    """List all sections in a chapter."""
    tree = _load_tree()
    for ch in tree:
        if ch["slug"] == chapter_slug:
            lines = [f"# Sections in {ch['title']}"]
            for sec in ch["sections"]:
                lines.append(f"- **{sec['id']}**: {sec['title']} ({sec['rule_count']} rules)")
            return "\n".join(lines)
    return f"# Chapter not found: {chapter_slug}"


def list_keywords():
    """List all indexed keywords with rule counts."""
    keyword_map = _load_keyword_map()
    lines = ["# Indexed Keywords"]
    for kw in sorted(keyword_map.keys()):
        count = len(keyword_map[kw])
        lines.append(f"- **{kw}**: {count} rule references")
    return "\n".join(lines)


# ── CLI Interface ──────────────────────────────────────────────────────────
COMMANDS = {
    "all-summaries": (all_summaries, "Return all chapter summaries"),
    "summary": (chapter_summary, "Return one chapter summary"),
    "section": (section, "Return one atomic section"),
    "sections": (sections, "Return multiple sections"),
    "keyword": (keyword_search, "Search by keyword"),
    "chapter": (chapter_full, "Return full chapter text"),
    "rule": (rule_by_id, "Look up exact rule by ID"),
    "refs": (refs, "Find cross-references to a rule"),
    "list-chapters": (list_chapters, "List all chapters"),
    "list-sections": (list_sections, "List sections in a chapter"),
    "list-keywords": (list_keywords, "List all indexed keywords"),
}


def main():
    if len(sys.argv) < 2:
        print("FAB CR Retrieval Module\n")
        print("Usage: rules.py <command> [args...]\n")
        print("Commands:")
        for cmd, (fn, desc) in COMMANDS.items():
            print(f"  {cmd:<20} {desc}")
        print("\nOptions:")
        print("  --json        Output as JSON")
        print("  --compact     Minimal output (IDs only)")
        sys.exit(0)

    cmd = sys.argv[1]
    output_mode = "markdown"
    full = False
    limit = None
    args = []

    i = 2
    while i < len(sys.argv):
        arg = sys.argv[i]
        if arg == "--json":
            output_mode = "json"
        elif arg == "--compact":
            output_mode = "compact"
        elif arg == "--full":
            full = True
        elif arg == "--limit" and i + 1 < len(sys.argv):
            try:
                limit = max(1, int(sys.argv[i + 1]))
                i += 1
            except ValueError:
                pass
        else:
            args.append(arg)
        i += 1

    if cmd not in COMMANDS:
        print(f"Unknown command: {cmd}")
        print(f"Available: {', '.join(COMMANDS.keys())}")
        sys.exit(1)

    fn, _ = COMMANDS[cmd]

    try:
        if cmd == "sections":
            result = fn(*args)
        elif cmd == "keyword" and args:
            # Default to brief mode (only matched rule blocks) to avoid dumping
            # whole sections; pass --full for full section context.
            result = fn(" ".join(args), brief=(not full), limit=limit)
        else:
            result = fn(*args) if args else fn()
    except TypeError as e:
        print(f"Error: {e}")
        print(f"Usage: rules.py {cmd} <args>")
        sys.exit(1)

    if result is None:
        print("(no results)")
    else:
        # Handle Windows GBK encoding issues
        try:
            print(result)
        except UnicodeEncodeError:
            sys.stdout.buffer.write((result + '\n').encode('utf-8'))


# ── Python API ─────────────────────────────────────────────────────────────
# These functions are also importable:
#   from rules import section, keyword_search, all_summaries, chapter_summary

if __name__ == "__main__":
    main()
