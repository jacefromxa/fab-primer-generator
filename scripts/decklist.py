#!/usr/bin/env python3
"""
Decklist Parser for Flesh and Blood TCG.

Accepts decklists from multiple sources and normalizes them
into a structured format consumable by cards.py.

Supports:
  - Fabrary "Copy Deck" format:     2x Pulping (Red)
  - Fabrary compact format:          (2) Pulping (Red)
  - Talishar format:                2 Pulping
  - Generic format:                 Pulping x2
  - Hero/Weapon/Equipment lines:    Kayo, Armed and Dangerous
                                     Mandible Claw
                                     Apex Bonebreaker

Usage:
  python decklist.py "<pasted_text>"
  python decklist.py --file deck.txt
  python decklist.py --url https://fabrary.net/decks/...  (fallback: asks user to paste)
"""

import json
import re
import sys
from pathlib import Path


def parse(text):
    """Parse decklist text into structured format.

    Returns:
        dict with keys: hero, weapons, equipment, main_deck, sideboard, errors
    """
    lines = text.strip().split('\n')
    result = {
        "hero": None,
        "weapons": [],
        "equipment": [],
        "main_deck": [],
        "sideboard": [],
        "errors": [],
    }

    current_section = "main_deck"
    sideboard_markers = {"sideboard", "sb:", "side:", "side deck", "sideboard:", "sb "}
    arena_markers = {"arena cards", "arena:", "equipment & weapons", "equipment and weapons"}
    main_markers = {"deck cards", "deck:", "main deck", "main:", "maindeck:", "deck:"}

    for line in lines:
        line = line.strip()
        if not line:
            continue
        # Skip Fabrary footer lines
        if line.startswith("FaBrary") or line.startswith("查看整个牌组") or line.startswith("View"):
            continue
        if line.startswith("//") or line.startswith("#"):
            continue

        # Parse metadata headers
        line_lower = line.lower()
        if line_lower.startswith("name:") or line_lower.startswith("format:"):
            continue  # Skip name/format headers (decorative)
        if line_lower.startswith("hero:") or line_lower.startswith("hero "):
            hero_name = line.split(":", 1)[-1].strip() if ":" in line else line[5:].strip()
            result["hero"] = {"name": hero_name, "quantity": 1}
            continue

        # Section detection
        line_lower = line.lower().rstrip(':')
        if any(line_lower.startswith(m) for m in sideboard_markers):
            current_section = "sideboard"
            continue
        if any(line_lower.startswith(m) for m in arena_markers):
            current_section = "arena"
            continue
        if any(line_lower.startswith(m) for m in main_markers):
            current_section = "main_deck"
            continue
        # Skip pure section headers (no card data)
        if line_lower in ("equipment", "weapons", "weapon", "armor", "arms") and len(line_lower) < 15:
            continue

        # Parse card entry
        parsed = _parse_line(line)
        if parsed is None:
            result["errors"].append(f"Could not parse: {line}")
            continue

        name, quantity, pitch = parsed

        # Classify
        classification = _classify(name)
        if classification == "hero":
            result["hero"] = {"name": name, "quantity": 1}
        elif classification == "weapon":
            result["weapons"].append({"name": name, "quantity": quantity, "pitch": pitch})
        elif classification == "equipment":
            result["equipment"].append({"name": name, "quantity": quantity, "pitch": pitch})
        elif current_section == "sideboard":
            result["sideboard"].append({"name": name, "quantity": quantity, "pitch": pitch})
        else:
            result["main_deck"].append({"name": name, "quantity": quantity, "pitch": pitch})

    return result


def _parse_line(line):
    """Parse a single decklist line into (name, quantity, pitch).

    Handles these formats:
      "2x Pulping (Red)"        → ("Pulping", 2, "Red")
      "(2) Pulping (Red)"       → ("Pulping", 2, "Red")
      "2 Pulping"               → ("Pulping", 2, None)
      "Pulping x2"              → ("Pulping", 2, None)
      "Kayo, Armed and Dangerous" → ("Kayo, Armed and Dangerous", 1, None)
      "Mandible Claw"           → ("Mandible Claw", 1, None)
      "2 Command and Conquer (R)" → ("Command and Conquer", 2, "Red")
    """
    quantity = 1
    pitch = None
    name = line.strip()

    # Extract pitch: (Red), (red), (Yellow), (Blue), (R), (r), (Y), (B),
    # plus Fabrary abbreviations (yel), (blu).
    pitch_match = re.search(r'\(([RYB]ed|[RYB]|Red|Yellow|Blue|red|yellow|blue|yel|blu|[ryb])\)\s*$', name)
    if pitch_match:
        p = pitch_match.group(1).lower()
        pitch_map = {"red": "Red", "r": "Red",
                     "yellow": "Yellow", "y": "Yellow", "yel": "Yellow",
                     "blue": "Blue", "b": "Blue", "blu": "Blue"}
        pitch = pitch_map.get(p, p.capitalize())
        name = name[:pitch_match.start()].strip()

    # Extract quantity: "2x Card" or "(2) Card"
    qty_match = re.match(r'(\d+)\s*x\s+', name)
    if qty_match:
        quantity = int(qty_match.group(1))
        name = name[qty_match.end():].strip()

    qty_match = re.match(r'\((\d+)\)\s+', name)
    if qty_match:
        quantity = int(qty_match.group(1))
        name = name[qty_match.end():].strip()

    # Extract quantity: "Card x2"
    qty_match = re.search(r'\s*x\s*(\d+)\s*$', name)
    if qty_match:
        quantity = int(qty_match.group(1))
        name = name[:qty_match.start()].strip()

    # Plain leading number: "2 Card"
    qty_match = re.match(r'^(\d+)\s+([A-Z])', name)
    if qty_match and 'x' not in line.lower():
        quantity = int(qty_match.group(1))
        name = name[len(qty_match.group(1)):].strip()

    if not name:
        return None

    return name, quantity, pitch


def _classify(name):
    """Try to classify a card as hero/weapon/equipment/deck-card.

    Prefers the authoritative card database `types` field; only falls back to
    keyword heuristics when the database is unavailable (avoids false positives
    like "blade" matching attack cards such as Blade Flurry or Twinning Blade).
    """
    name_lower = name.lower()

    # 1. Database lookup first (authoritative types)
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from cards import by_name
        results = by_name(name)
        if results:
            types = results[0].get("types", [])
            if "Hero" in types:
                return "hero"
            if "Weapon" in types:
                return "weapon"
            if "Equipment" in types:
                return "equipment"
            # Any other real type (Action, Defense Reaction, Resource, Token, ...)
            # is a main-deck / sideboard card.
            return "deck_card"
    except Exception:
        pass  # DB unavailable → heuristic fallback below

    # 2. Heuristic fallback (only reached when the database lookup failed)
    weapon_keywords = ["claw", "meataxe", "breaker", "basher", "club", "sash",
                       "dagger", "sword", "bow", "flail", "hammer", "axe",
                       "rapier", "katana", "staff", "wand", "pistol",
                       "rifle", "cannon", "gauntlet", "fist", "talon", "fang"]

    equipment_keywords = ["boots", "leggings", "greaves", "treads", "trackers",
                          "gloves", "bracers", "vambraces",
                          "helmet", "helm", "hood", "cap", "crown", "mask",
                          "chest", "tunic", "vest", "plate", "carapace",
                          "shield", "buckler", "barrier", "fortress"]

    for kw in weapon_keywords:
        if kw in name_lower.split():
            return "weapon"

    for kw in equipment_keywords:
        if kw in name_lower.split():
            return "equipment"

    return "deck_card"


def validate(decklist, format_name="Classic Constructed"):
    """Validate a parsed decklist against format rules.

    Returns dict with: valid, issues[], warnings[]
    """
    issues = []
    warnings = []

    if decklist["hero"] is None:
        issues.append("No hero card found")

    main_count = sum(c["quantity"] for c in decklist["main_deck"])
    weapon_count = len(decklist["weapons"])
    equip_count = len(decklist["equipment"])

    if format_name == "Classic Constructed":
        if main_count < 60:
            warnings.append(f"Main deck has {main_count} cards (minimum 60)")
        if main_count > 80:
            warnings.append(f"Main deck has {main_count} cards (maximum ~80 recommended)")
        if equip_count > 6:  # head, chest, arms, legs + 2 weapon zones
            warnings.append(f"Too many equipment cards ({equip_count})")

    elif format_name == "Blitz":
        if main_count < 40:
            warnings.append(f"Main deck has {main_count} cards (minimum 40 for Blitz)")
        if main_count > 52:
            warnings.append(f"Main deck has {main_count} cards (maximum ~52 for Blitz)")

    side_count = sum(c["quantity"] for c in decklist["sideboard"])

    return {
        "valid": len(issues) == 0,
        "issues": issues,
        "warnings": warnings,
        "main_count": main_count,
        "weapon_count": weapon_count,
        "equipment_count": equip_count,
        "sideboard_count": side_count,
    }


def to_cli_args(decklist):
    """Convert parsed decklist to a flat list of card names for cards.py batch."""
    names = []
    for section in ["hero", "weapons", "equipment", "main_deck", "sideboard"]:
        if section == "hero" and decklist["hero"]:
            names.append(decklist["hero"]["name"])
        else:
            for card in decklist[section]:
                for _ in range(card["quantity"]):
                    names.append(card["name"])
    return names


# ── CLI ────────────────────────────────────────────────────────────────────
def main():
    if len(sys.argv) < 2:
        print("FAB Decklist Parser\n")
        print("Usage: python decklist.py '<pasted decklist>'")
        print("       python decklist.py --file deck.txt")
        sys.exit(0)

    if sys.argv[1] == "--file" and len(sys.argv) > 2:
        with open(sys.argv[2], "r", encoding="utf-8") as f:
            text = f.read()
    elif sys.argv[1] == "--url":
        print("Fabrary doesn't expose a public deck API.")
        print("Please use Fabrary's 'Copy Deck' button and paste the text:")
        print("  python decklist.py '<paste>'")
        sys.exit(0)
    else:
        text = " ".join(sys.argv[1:])

    result = parse(text)
    validation = validate(result)

    output = {
        "parsed": result,
        "validation": validation,
    }

    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
