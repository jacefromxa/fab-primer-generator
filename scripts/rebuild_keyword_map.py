#!/usr/bin/env python3
"""Extend cr/keyword-map.json with every keyword defined in the CR keyword sections.

The keyword-map is hand-curated (parse_cr.py KEYWORD_RULES) and misses newer
keywords (e.g. Suspense, The Crowd Boos, Ambush). This script auto-adds every
"**8.x.y** <KeywordName>" entry from §8.3-§8.6 so the map stays complete. It
only ADDS — existing "related rules" lists are preserved.

Usage:
  python scripts/rebuild_keyword_map.py
"""

import json
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CR_DIR = PROJECT_ROOT / "cr"
SECTIONS_DIR = CR_DIR / "sections"
KEYWORD_MAP = CR_DIR / "keyword-map.json"

# Main keyword definitions look like "**8.3.42** Suspense" — a plain rule id
# (no letter suffix) followed by a short keyword name. Sub-rules like
# "**8.3.42a** When an attack-proxy..." are NOT keyword definitions.
_NAME_RE = re.compile(r'^\*\*(8\.\d+\.\d+)\*\*\s+([A-Za-z][A-Za-z0-9 \-]*?)\s*$', re.M)


def _load_map():
    with open(KEYWORD_MAP, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_map(m):
    with open(KEYWORD_MAP, "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=2)


def main():
    keyword_map = _load_map()
    added = 0
    new_keys = 0
    for path in sorted(SECTIONS_DIR.glob("08-keywords__8-*.md")):
        text = path.read_text(encoding="utf-8")
        for m in _NAME_RE.finditer(text):
            rid = m.group(1)
            name = m.group(2).strip().lower()
            if not (2 <= len(name) <= 32):
                continue
            if name in keyword_map:
                if rid not in keyword_map[name]:
                    keyword_map[name].append(rid)
            else:
                keyword_map[name] = [rid]
                new_keys += 1
            added += 1

    _save_map(keyword_map)
    print(f"keyword-map: ensured {added} keyword→rule mappings, "
          f"{new_keys} new keys, total {len(keyword_map)} keys")


if __name__ == "__main__":
    main()
