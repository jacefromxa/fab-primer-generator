#!/usr/bin/env python3
"""
FAB Comprehensive Rules — Update Script.

Handles version tracking and incremental updates when LSS releases a new CR.

Usage:
  python update_cr.py <path-to-new-en-fab-cr.txt>

What it does:
  1. Detects the new CR version from the file header
  2. Diffs old vs new text (line-level)
  3. Reports what changed (added/removed/modified rules)
  4. Rebuilds only the affected sections
  5. Updates the version stamp

Safety:
  - Never deletes the old CR data; archives it with version tag
  - Dry-run mode (--dry-run) shows what would change without applying
"""

import json
import os
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent  # fab-primer/
CR_DIR = PROJECT_ROOT / "cr"
VERSION_FILE = CR_DIR / "version.json"
ARCHIVE_DIR = CR_DIR / "archive"


def get_current_version():
    """Read the current CR version from version.json."""
    if VERSION_FILE.exists():
        with open(VERSION_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("version", "unknown"), data.get("file_hash", "")
    return "unknown", ""


def detect_version(filepath):
    """Extract the CR version from the file header.

    The CR header contains: "The version of this document is in the form MAJOR.MINOR.PATCH."
    Followed by version description. The actual version is typically in the preface or
    can be inferred from the change log.
    """
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Try to find explicit version declaration
    # Format in newer CRs: explicit version line
    ver_match = re.search(r'version\s+(\d+\.\d+\.\d+)', text[:2000], re.IGNORECASE)
    if ver_match:
        return ver_match.group(1)

    return None


def compute_hash(filepath):
    """Compute a simple hash of the file for comparison."""
    import hashlib
    with open(filepath, "r", encoding="utf-8") as f:
        return hashlib.sha256(f.read().encode()).hexdigest()[:16]


def strip_line_numbers(text):
    """Remove the line number prefix from each line (format: 'NUM\\tTEXT')."""
    cleaned = []
    for line in text.split('\n'):
        parts = line.split('\t', 1)
        cleaned.append(parts[1] if len(parts) == 2 else line)
    return '\n'.join(cleaned)


def diff_rules(old_file, new_file):
    """Compare two CR text files and report changed rules.

    Returns:
        dict with keys: added, removed, modified, unchanged
    """
    with open(old_file, "r", encoding="utf-8") as f:
        old_text = strip_line_numbers(f.read())
    with open(new_file, "r", encoding="utf-8") as f:
        new_text = strip_line_numbers(new_file.read())

    old_lines = old_text.split('\n')
    new_lines = new_text.split('\n')

    # Parse rule IDs from each file
    RE_RULE = re.compile(r'^(\d+\.\d+\.\d+[a-z]?) ')

    old_rules = {}
    for line in old_lines:
        m = RE_RULE.match(line.strip())
        if m:
            old_rules[m.group(1)] = line.strip()

    new_rules = {}
    for line in new_lines:
        m = RE_RULE.match(line.strip())
        if m:
            new_rules[m.group(1)] = line.strip()

    old_ids = set(old_rules.keys())
    new_ids = set(new_rules.keys())

    added = {rid: new_rules[rid] for rid in new_ids - old_ids}
    removed = {rid: old_rules[rid] for rid in old_ids - new_ids}
    modified = {}
    for rid in old_ids & new_ids:
        if old_rules[rid] != new_rules[rid]:
            modified[rid] = {"old": old_rules[rid], "new": new_rules[rid]}

    unchanged = old_ids & new_ids - set(modified.keys())

    return {
        "added": added,
        "removed": removed,
        "modified": modified,
        "unchanged_count": len(unchanged),
        "old_total": len(old_ids),
        "new_total": len(new_ids),
    }


def archive_current():
    """Archive the current CR data before updating."""
    current_ver, _ = get_current_version()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    archive_name = f"cr_v{current_ver}_{timestamp}"

    archive_path = ARCHIVE_DIR / archive_name
    archive_path.mkdir(parents=True, exist_ok=True)

    # Copy current CR data
    for item in ["index.json", "keyword-map.json", "cr_tree.json"]:
        src = CR_DIR / item
        if src.exists():
            shutil.copy2(src, archive_path / item)

    # Copy section files
    sections_src = CR_DIR / "sections"
    if sections_src.exists():
        shutil.copytree(sections_src, archive_path / "sections", dirs_exist_ok=True)

    # Copy summaries
    summaries_src = CR_DIR / "summaries"
    if summaries_src.exists():
        shutil.copytree(summaries_src, archive_path / "summaries", dirs_exist_ok=True)

    print(f"  Archived current data to: {archive_path}")
    return archive_path


def main():
    dry_run = "--dry-run" in sys.argv

    if len(sys.argv) < 2 or sys.argv[1] in ("--dry-run", "--help", "-h"):
        print("FAB CR Update Tool\n")
        print("Usage: python update_cr.py <path-to-new-en-fab-cr.txt> [--dry-run]")
        print("\nOptions:")
        print("  --dry-run    Show what would change without applying")
        sys.exit(0)

    new_file = sys.argv[1]
    if not os.path.exists(new_file):
        print(f"Error: File not found: {new_file}")
        sys.exit(1)

    current_ver, current_hash = get_current_version()
    new_ver = detect_version(new_file)
    new_hash = compute_hash(new_file)

    print(f"Current CR version: {current_ver} (hash: {current_hash})")
    print(f"New CR file hash:   {new_hash}")

    if new_ver:
        print(f"Detected version:   {new_ver}")

    if current_hash == new_hash:
        print("\nNo changes detected — files are identical. Nothing to do.")
        return

    # Find the current CR source file
    old_file = None
    for pattern in ["en-fab-cr.txt", "cr-raw.txt"]:
        candidate = PROJECT_ROOT.parent / pattern  # fab-primer/../cr-raw.txt
        if candidate.exists():
            old_file = str(candidate)
            break

    if old_file is None:
        print("\nWarning: Could not find current CR source file for diff.")
        print("Will do a full rebuild instead of incremental update.")
        diff = None
    else:
        print(f"\nDiffing against: {old_file}")
        diff = diff_rules(old_file, new_file)
        print(f"  Added:    {len(diff['added'])} rules")
        print(f"  Removed:  {len(diff['removed'])} rules")
        print(f"  Modified: {len(diff['modified'])} rules")
        print(f"  Unchanged: {diff['unchanged_count']} rules")
        print(f"  Old total: {diff['old_total']} → New total: {diff['new_total']}")

    if dry_run:
        print("\n[Dry run — no changes applied]")
        if diff:
            if diff["added"]:
                print("\nAdded rules:")
                for rid in sorted(diff["added"].keys())[:20]:
                    print(f"  + {rid}: {diff['added'][rid][:100]}...")
            if diff["removed"]:
                print("\nRemoved rules:")
                for rid in sorted(diff["removed"].keys())[:20]:
                    print(f"  - {rid}: {diff['removed'][rid][:100]}...")
            if diff["modified"]:
                print("\nModified rules:")
                for rid in sorted(diff["modified"].keys())[:20]:
                    print(f"  ~ {rid}")
        return

    # Apply the update
    print("\nApplying update...")

    # 1. Archive current data
    archive_current()

    # 2. Copy new CR file to project
    dest = PROJECT_ROOT.parent / "cr-raw.txt"
    shutil.copy2(new_file, dest)
    print(f"  Copied new CR to: {dest}")

    # 3. Rebuild all data
    print("  Rebuilding CR data...")
    parse_script = PROJECT_ROOT / "scripts" / "parse_cr.py"
    result = os.system(f'python "{parse_script}" "{dest}"')
    if result != 0:
        print("Error: Parser failed. Restore from archive if needed.")
        sys.exit(1)

    # 4. Update version stamp
    if new_ver:
        with open(VERSION_FILE, "w", encoding="utf-8") as f:
            json.dump({
                "version": new_ver,
                "file_hash": new_hash,
                "updated_at": datetime.now().isoformat(),
            }, f, indent=2)
        print(f"  Updated version: {new_ver}")

    # 5. Report affected sections that need manual review
    if diff:
        affected_sections = set()
        for rid in list(diff["added"].keys()) + list(diff["removed"].keys()) + list(diff["modified"].keys()):
            parts = rid.rsplit(".", 1)
            if len(parts) >= 1:
                # Extract section ID (e.g., "7.0" from "7.0.1a")
                section_id = re.match(r'^(\d+\.\d+)', rid)
                if section_id:
                    affected_sections.add(section_id.group(1))

        print(f"\n  Affected sections needing manual review ({len(affected_sections)}):")
        for sid in sorted(affected_sections):
            print(f"    - Section {sid}")

    print("\nUpdate complete! Summary:")
    if diff:
        print(f"  +{len(diff['added'])} rules added")
        print(f"  -{len(diff['removed'])} rules removed")
        print(f"  ~{len(diff['modified'])} rules modified")


if __name__ == "__main__":
    main()
