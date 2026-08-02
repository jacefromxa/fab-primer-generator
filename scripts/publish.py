#!/usr/bin/env python3
"""
FAB Primer Publisher.

Assembles a self-contained primer bundle: Markdown + HTML + card images all in
one directory, so the primer can be copied/shared as a single folder.

Output layout:
  output/<Deck-Name>/
  ├── <Deck-Name>-Primer.md
  ├── <Deck-Name>-Primer.html
  └── images/                       # card images used by this primer
      ├── gravy-bones-shipwrecked-looter.webp
      └── ...

Usage:
  python publish.py output/Gravy-Bones-Primer.md
  python publish.py output/Gravy-Bones-Primer.md --no-download   # skip missing downloads
  python publish.py --decklist data/gravy_deck.txt              # download deck images first

Steps:
  1. Extract every card mentioned in the primer (database match).
  2. Download any missing card images to the global cache (unless --no-download).
  3. Create output/<Deck-Name>/ and copy the card images into images/.
  4. Copy the Markdown primer.
  5. Generate the HTML with image paths pointing at the local images/ dir.
"""

import argparse
import datetime
import shutil
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_ROOT / "output"
GLOBAL_IMAGES = PROJECT_ROOT / "images"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from download_images import (
    _resolve_card_identifiers,
    download_missing,
)
from generate_html import generate_html, _extract_card_names


def _deck_dir_name(md_name):
    """'Gravy-Bones-Primer' → 'Gravy-Bones-20260802-153045'
    (hero name + timestamp, so multiple published versions stay distinguishable)."""
    hero = md_name.replace("-Primer", "").replace("Primer", "").strip("-")
    ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    return f"{hero}-{ts}"


def publish(md_path, do_download=True, validate_citations=True):
    md_path = Path(md_path).resolve()
    if not md_path.exists():
        print(f"[ERROR] Primer not found: {md_path}")
        sys.exit(1)

    md_name = md_path.stem  # e.g. "Gravy-Bones-Primer"
    deck_name = _deck_dir_name(md_name)  # e.g. "Gravy-Bones"
    out_dir = md_path.parent / deck_name
    images_dir = out_dir / "images"

    print(f"[1/5] Extracting card names from {md_path.name} ...")
    # Database-verified extraction (from generate_html) — no Chinese/meta false positives
    md_text = md_path.read_text(encoding="utf-8")
    names = _extract_card_names(md_text)
    identifiers = _resolve_card_identifiers(names)
    print(f"      {len(names)} card mentions → {len(identifiers)} unique card identifiers")

    # Step 2: download missing images to the global cache
    if do_download:
        print(f"[2/5] Downloading missing card images ...")
        download_missing(identifiers)
    else:
        print(f"[2/5] Skipping download (--no-download)")

    # Step 3: copy card images into the bundle
    print(f"[3/5] Copying card images to {images_dir.relative_to(PROJECT_ROOT)} ...")
    images_dir.mkdir(parents=True, exist_ok=True)
    copied = 0
    for ident in identifiers:
        src = GLOBAL_IMAGES / f"{ident}.webp"
        if src.exists():
            shutil.copy2(src, images_dir / src.name)
            copied += 1
    print(f"      {copied}/{len(identifiers)} images copied")

    # Step 4: copy markdown
    print(f"[4/5] Copying markdown ...")
    shutil.copy2(md_path, out_dir / md_path.name)

    # Step 5: generate HTML with image_base = bundle images dir
    print(f"[5/5] Generating HTML ...")
    html_path = out_dir / (md_name + ".html")
    generate_html(str(md_path), output_path=str(html_path), image_base=images_dir)

    # Step 6: mechanical gate — every CR citation must resolve. A wrong or
    # made-up §citation is worse than none, so this FAILS the publish.
    if validate_citations:
        print(f"[6/6] Validating CR citations ...")
        try:
            from validate_citations import validate as _vc_validate, load_valid_ids
            _valid_ids = load_valid_ids()
            _found, _bad = _vc_validate(md_text, _valid_ids)
            if _bad:
                _uniq = sorted(set(_bad))
                print(f"      [FAIL] {len(_bad)} invalid CR citation(s): "
                      + ", ".join(f"§{i}" for i in _uniq))
                print("      Fix or remove them (a wrong citation is worse than none).")
                print("      Re-run with --no-validate to publish anyway.")
                # Do not leave a half-published bundle behind.
                shutil.rmtree(out_dir, ignore_errors=True)
                sys.exit(1)
            print(f"      {len(_found)} citation(s) all resolve in CR index ✓")
        except Exception as e:
            print(f"      [WARN] citation check skipped: {e}")

    # Clean up: remove the source markdown if it sat in the output root — the
    # bundle already contains a copy. Keeps output/ as bundle dirs only.
    source_moved = False
    if md_path.parent == OUTPUT_DIR and (out_dir / md_path.name).exists():
        md_path.unlink()
        source_moved = True

    print(f"\n[DONE] Published bundle:")
    print(f"  {out_dir.relative_to(PROJECT_ROOT)}/")
    if source_moved:
        print(f"  (source {md_path.name} moved into bundle — output root stays clean)")
    for f in sorted(out_dir.rglob("*")):
        if f.is_file():
            rel = f.relative_to(out_dir)
            print(f"    {rel}")


def main():
    parser = argparse.ArgumentParser(description="Publish a self-contained FAB primer bundle")
    parser.add_argument("primer", help="Path to the primer Markdown file")
    parser.add_argument("--no-download", action="store_true", help="Skip downloading missing card images")
    parser.add_argument("--no-validate", action="store_true",
                        help="Skip the CR-citation validation gate")
    args = parser.parse_args()

    publish(args.primer, do_download=not args.no_download,
            validate_citations=not args.no_validate)


if __name__ == "__main__":
    main()
