#!/usr/bin/env python3
"""Validate every CR citation (e.g. §4.1.4a) in a primer against cr/index.json.

The primer may only cite rules that actually exist in the CR. A made-up or
mis-remembered citation is worse than no citation — this is the mechanical gate
that prevents "self-assumed" rule references from shipping.

Usage:
  python scripts/validate_citations.py output/Lyath-Goldmane-Primer.md
  python scripts/validate_citations.py output/Dorinthea-*/ output/Vynnset-*/
  python scripts/validate_citations.py output/*/              # all bundles

Exits 0 if every citation resolves, 1 if any citation is not in the CR index.
"""

import json
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
INDEX_FILE = PROJECT_ROOT / "cr" / "index.json"

# §4.1.4a, §9.3.3, §1.-1.269 (glossary uses the ".-" separator) ...
CITE_RE = re.compile(r'§([0-9]+(?:[.-]+[0-9A-Za-z]+)*)')


def load_valid_ids():
    """Set of all rule IDs AND section IDs present in the CR index."""
    index = json.load(open(INDEX_FILE, "r", encoding="utf-8"))
    valid = set()
    for e in index:
        if e.get("id"):
            valid.add(e["id"])
        if e.get("section_id"):
            valid.add(e["section_id"])
    return valid


def find_citations(text):
    return CITE_RE.findall(text)


def validate(text, valid_ids):
    """Return (found_citations, invalid_citations)."""
    found = CITE_RE.findall(text)
    invalid = [c for c in found if c not in valid_ids]
    return found, invalid


def main():
    args = [a for a in sys.argv[1:]]
    paths = []
    for a in args:
        p = Path(a)
        if p.is_dir():
            paths.extend(sorted(p.glob("*.md")))
        else:
            paths.append(p)

    if not paths:
        print("Usage: validate_citations.py <primer.md|bundle-dir> ...")
        sys.exit(2)

    valid_ids = load_valid_ids()
    all_invalid = []
    for p in paths:
        if not p.exists():
            print(f"{p.name}: (file not found, skipped)")
            continue
        text = p.read_text(encoding="utf-8")
        found, invalid = validate(text, valid_ids)
        status = "OK" if not invalid else "INVALID: " + ", ".join(f"§{i}" for i in invalid)
        print(f"{p.name}: {len(found)} citation(s) → {status}")
        all_invalid.extend(invalid)

    if all_invalid:
        uniq = sorted(set(all_invalid))
        print(f"\n[FAIL] {len(all_invalid)} invalid citation(s): "
              + ", ".join(f"§{i}" for i in uniq))
        print("Fix or remove them (a wrong citation is worse than none).")
        sys.exit(1)

    print("\n[OK] all citations resolve in the CR index")
    sys.exit(0)


if __name__ == "__main__":
    main()
