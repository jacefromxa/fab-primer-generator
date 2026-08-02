#!/usr/bin/env python3
"""
FAB Card Image Downloader.

Downloads card images from community CDNs and caches them locally
for use by the HTML primer generator.

Sources (tried in order):
  1. Talishar CDN: https://talishar.net/cardimages/{cardIdentifier}.webp
  2. Fabrary CDN: https://storage.googleapis.com/fabrary/images/cards/{cardIdentifier}.webp
  3. Official FAB API → image URL (requires API access)

Usage:
  python download_images.py                    # Download ALL 4960 cards (slow)
  python download_images.py --decklist deck.txt  # Download cards from a decklist
  python download_images.py --primer output/Arakni-Marionette-Primer.md  # Cards in a primer
  python download_images.py --cards "Command and Conquer" "Pulping"     # Specific cards
  python download_images.py --max 20           # Download first 20 missing
  python download_images.py --list-missing      # Show which cards need images
"""

import json
import os
import sys
import time
import urllib.request
import urllib.error
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "images"
DATA_DIR = PROJECT_ROOT / "data"
CARDS_FILE = DATA_DIR / "cards.json"
CACHE_INDEX = IMAGES_DIR / "cache_index.json"

# Known CDN sources to try
CDN_SOURCES = [
    # Talishar CardImages repo (raw.githubusercontent) — VERIFIED working
    # File naming: cardIdentifier with hyphens → underscores, e.g. command-and-conquer-red → command_and_conquer_red.webp
    "https://raw.githubusercontent.com/Talishar/CardImages/main/media/uploaded/public/cardimages/english/{identifier}.webp",
    # Fallback CDN (keep for future)
    "https://images.talishar.net/public/cardimages/english/{identifier}.webp",
    "https://storage.googleapis.com/fabrary/images/cards/{identifier}.webp",
]

# Hyphens → underscores for the GitHub file naming convention
def _underscored(identifier):
    return identifier.replace("-", "_")

# ── Helpers ───────────────────────────────────────────────────────────────────
def _load_cache_index():
    if CACHE_INDEX.exists():
        with open(CACHE_INDEX, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def _save_cache_index(idx):
    with open(CACHE_INDEX, "w", encoding="utf-8") as f:
        json.dump(idx, f, ensure_ascii=False, indent=2)

def _load_cards():
    with open(CARDS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def _get_identifiers(cards_data):
    """Get all unique card identifiers."""
    seen = set()
    identifiers = []
    for c in cards_data:
        cid = c.get("cardIdentifier", "")
        if cid and cid not in seen:
            seen.add(cid)
            identifiers.append(cid)
    return identifiers

def _resolve_card_identifiers(names):
    """Convert card names to identifiers."""
    cards = _load_cards()
    name_index = {}
    for c in cards:
        name_lower = c["name"].lower()
        if name_lower not in name_index:
            name_index[name_lower] = []
        name_index[name_lower].append(c["cardIdentifier"])

    result = []
    for name in names:
        name_lower = name.lower().strip()
        if name_lower in name_index:
            result.extend(name_index[name_lower])
        else:
            print(f"  [WARN] Card not found: {name}")
    return result

def _extract_names_from_decklist(path):
    """Extract card names from a decklist text file."""
    text = Path(path).read_text(encoding="utf-8")
    from decklist import parse as parse_decklist
    parsed = parse_decklist(text)
    names = []
    if parsed["hero"]:
        names.append(parsed["hero"]["name"])
    for section in ["weapons", "equipment", "main_deck", "sideboard"]:
        for card in parsed[section]:
            if card["name"] not in names:
                names.append(card["name"])
    return names

def _extract_names_from_primer(path):
    """Extract card names from a primer markdown file."""
    text = Path(path).read_text(encoding="utf-8")
    import re
    names = set()
    for match in re.finditer(r'\*\*(.+?)\*\*', text):
        name = match.group(1).strip()
        if len(name) > 3 and not any(kw in name.lower() for kw in
            ['注意','人工','验证','tier','分析','错误','理想','关键','danger','warning',
             'vs','第','回合','步骤','分析：','阶段','适合','不适合','你的','对手',
             '你们','marked','stealth','contract','aggro','guardian','wizard','ranger']):
            if not name[0].isdigit() and '。' not in name and '：' not in name and ':' not in name:
                names.add(name)
    return list(names)

def _try_download(identifier, output_path, timeout=15):
    """Try to download card image from all CDN sources."""
    # GitHub CardImages repo uses underscore naming: command-and-conquer-red → command_and_conquer_red.webp
    url_id = _underscored(identifier)
    for source in CDN_SOURCES:
        url = source.format(identifier=url_id)
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": "Mozilla/5.0 (FAB-Primer-Skill)",
                "Accept": "image/webp,image/*,*/*",
            })
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                if resp.status == 200:
                    data = resp.read()
                    # Validate it's actually an image (WebP starts with RIFF....WEBP)
                    if len(data) > 500 and b"WEBP" in data[:16]:
                        output_path.write_bytes(data)
                        return source
                    elif len(data) > 500 and data[:4] in (b"\x89PNG", b"\xff\xd8\xff"):  # PNG/JPEG fallback
                        output_path.write_bytes(data)
                        return source
        except (urllib.error.URLError, urllib.error.HTTPError, OSError):
            continue
    return None


# ── Main commands ─────────────────────────────────────────────────────────────
def download_missing(identifiers, max_download=None, dry_run=False):
    """Download missing card images."""
    cache = _load_cache_index()
    images_dir = IMAGES_DIR
    images_dir.mkdir(exist_ok=True)

    missing = [i for i in identifiers if i not in cache or not (images_dir / f"{i}.webp").exists()]

    print(f"Total identifiers: {len(identifiers)}")
    print(f"Cached: {len(identifiers) - len(missing)}")
    print(f"Missing: {len(missing)}")

    if dry_run:
        if missing:
            print("\nMissing cards (first 20):")
            for m in missing[:20]:
                print(f"  - {m}")
            if len(missing) > 20:
                print(f"  ... and {len(missing) - 20} more")
        return

    if max_download:
        missing = missing[:max_download]

    downloaded = 0
    failed = 0

    for i, identifier in enumerate(missing):
        output_path = images_dir / f"{identifier}.webp"
        print(f"  [{i+1}/{len(missing)}] {identifier:50s} ... ", end="", flush=True)

        source = _try_download(identifier, output_path)

        if source:
            cache[identifier] = {"source": source, "downloaded_at": int(time.time())}
            print(f"OK ({source.split('/')[2]})")
            downloaded += 1
        else:
            print("FAILED")
            failed += 1

        # Save cache index periodically
        if downloaded % 10 == 0:
            _save_cache_index(cache)

        # Rate limiting
        if source:
            time.sleep(0.3)

    _save_cache_index(cache)
    print(f"\nDone: {downloaded} downloaded, {failed} failed")


def list_missing():
    """List cards without cached images."""
    cards = _load_cards()
    cache = _load_cache_index()
    images_dir = IMAGES_DIR

    missing = []
    for c in cards:
        cid = c.get("cardIdentifier", "")
        if cid not in cache and not (images_dir / f"{cid}.webp").exists():
            missing.append(cid)

    print(f"Missing images: {len(missing)} / {len(cards)}")
    if missing:
        print("\nSample (first 30):")
        for m in missing[:30]:
            print(f"  - {m}")


# ── CLI ───────────────────────────────────────────────────────────────────────
def main():
    if len(sys.argv) < 2:
        print("FAB Card Image Downloader\n")
        print("Usage:")
        print("  python download_images.py --all [--max N] [--dry-run]")
        print("  python download_images.py --decklist deck.txt")
        print("  python download_images.py --primer primer.md")
        print("  python download_images.py --cards 'Card Name 1' 'Card Name 2'")
        print("  python download_images.py --list-missing")
        sys.exit(0)

    args = sys.argv[1:]
    dry_run = "--dry-run" in args
    max_download = None

    for i, a in enumerate(args):
        if a == "--max" and i + 1 < len(args):
            max_download = int(args[i+1])

    identifiers = None

    if "--list-missing" in args:
        list_missing()
        return

    if "--all" in args:
        cards = _load_cards()
        identifiers = _get_identifiers(cards)
        print(f"Downloading all {len(identifiers)} card images...")

    elif "--decklist" in args:
        i = args.index("--decklist")
        path = args[i + 1] if i + 1 < len(args) else None
        if not path:
            print("Error: --decklist requires a file path")
            sys.exit(1)
        names = _extract_names_from_decklist(path)
        print(f"Found {len(names)} cards in decklist")
        identifiers = _resolve_card_identifiers(names)

    elif "--primer" in args:
        i = args.index("--primer")
        path = args[i + 1] if i + 1 < len(args) else None
        if not path:
            print("Error: --primer requires a file path")
            sys.exit(1)
        names = _extract_names_from_primer(path)
        print(f"Found {len(names)} cards in primer")
        identifiers = _resolve_card_identifiers(names)

    elif "--cards" in args:
        i = args.index("--cards")
        names = args[i + 1:]
        if not names:
            print("Error: --cards requires at least one card name")
            sys.exit(1)
        print(f"Looking up {len(names)} cards...")
        identifiers = _resolve_card_identifiers(names)

    else:
        print("Error: Specify --all, --decklist, --primer, --cards, or --list-missing")
        sys.exit(1)

    if identifiers:
        download_missing(identifiers, max_download=max_download, dry_run=dry_run)
    else:
        print("No card identifiers to download.")


if __name__ == "__main__":
    main()
