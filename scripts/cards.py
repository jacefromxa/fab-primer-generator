#!/usr/bin/env python3
"""
FAB Card Data Query Module.

Provides fast card lookups from the @flesh-and-blood/cards dataset.
Designed as a drop-in for goagain MCP — same query patterns, local JSON backend.

Usage:
  # Lookup by name
  cards name "Command and Conquer"
  cards name "Kayo" --hero           # hero cards only

  # Search by hero
  cards hero Kayo                    # All cards legal for Kayo
  cards hero Kayo --type Weapon      # Weapons only

  # Search by keyword
  cards keyword "go again"
  cards keyword "intimidate" --class Brute

  # Search by card identifier
  cards id "command-and-conquer-red"

  # Pitch/color filter
  cards hero Kayo --pitch red        # Red pitch only

  # Format legality
  cards legal "Classic Constructed" --hero Kayo

  # Batch lookup (for decklist processing)
  cards batch "Kayo, Armed and Dangerous" "Pulping" "Wild Ride" ...

  # Get card details (full JSON)
  cards detail "Codex of Frailty"

  # List all heroes
  cards heroes
"""

import json
import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent  # fab-primer/
DATA_DIR = PROJECT_ROOT / "data"
CARDS_FILE = DATA_DIR / "cards.json"

_cards = None
_index = None  # name → card mapping


def _load():
    global _cards, _index
    if _cards is None:
        with open(CARDS_FILE, "r", encoding="utf-8") as f:
            _cards = json.load(f)
        # Build name index
        _index = {}
        for c in _cards:
            name_lower = c["name"].lower()
            if name_lower not in _index:
                _index[name_lower] = []
            _index[name_lower].append(c)
            # Also index by cardIdentifier
            _index[c["cardIdentifier"].lower()] = [c]
    return _cards, _index


def _card_summary(c):
    """Minimal card summary for display."""
    pitch = c.get("pitch", "")
    pitch_label = {1: "Red", 2: "Yellow", 3: "Blue"}.get(pitch, "")
    return {
        "name": c["name"],
        "identifier": c["cardIdentifier"],
        "types": c.get("types", []),
        "subtypes": c.get("subtypes", []),
        "classes": c.get("classes", []),
        "talents": c.get("talents", []),
        "cost": c.get("cost", ""),
        "pitch": pitch,
        "pitchLabel": pitch_label,
        "power": c.get("power", ""),
        "defense": c.get("defense", ""),
        "life": c.get("life", ""),
        "intellect": c.get("intellect", ""),
        "keywords": c.get("keywords", []),
        "functionalText": c.get("functionalText", ""),
        "typeText": c.get("typeText", ""),
        "legalHeroes": c.get("legalHeroes", []),
        "legalFormats": c.get("legalFormats", []),
        "sets": c.get("sets", []),
        "rarities": c.get("rarities", []),
    }


def by_name(name, hero_only=False, strict=False):
    """Find cards by name (case-insensitive).

    strict=True requires an EXACT name match: a near-miss name returns [] so the
    caller can flag it `[待核实]` instead of silently resolving to a wrong card
    via partial match. The primer-analysis path MUST use strict=True.
    """
    _, index = _load()
    name_lower = name.lower().strip()

    # Exact match first
    if name_lower in index:
        results = index[name_lower]
        if hero_only:
            results = [c for c in results if "Hero" in c.get("types", [])]
        return [_card_summary(c) for c in results]

    # Partial match (only when strict=False)
    if strict:
        return []
    results = []
    for key, cards in index.items():
        if name_lower in key and key not in results:
            for c in cards:
                if hero_only and "Hero" not in c.get("types", []):
                    continue
                results.append(_card_summary(c))
    return results


def by_hero(hero_name, card_type=None, pitch_color=None):
    """Find all cards legal for a given hero."""
    cards, _ = _load()
    hero_name_lower = hero_name.lower().strip()

    results = []
    for c in cards:
        legal_heroes = [h.lower() for h in c.get("legalHeroes", [])]
        # Match: hero is in legalHeroes list
        matched = any(hero_name_lower in h for h in legal_heroes)
        if not matched:
            continue
        if card_type and card_type not in c.get("types", []):
            continue
        if pitch_color:
            pitch_val = c.get("pitch", "")
            pitch_map = {"red": 1, "yellow": 2, "blue": 3, "r": 1, "y": 2, "b": 3}
            target = pitch_map.get(pitch_color.lower())
            if pitch_val != target:
                continue
        results.append(_card_summary(c))
    return results


def by_keyword(keyword, hero_class=None):
    """Find cards with a specific keyword."""
    cards, _ = _load()
    kw_lower = keyword.lower().strip()
    results = []
    for c in cards:
        kws = [k.lower() for k in c.get("keywords", [])]
        text = (c.get("functionalText", "") or "").lower()
        # Match keyword in keywords array or in functionalText
        if kw_lower in kws or kw_lower in text:
            if hero_class:
                classes = [cl.lower() for cl in c.get("classes", [])]
                if hero_class.lower() not in classes:
                    continue
            results.append(_card_summary(c))
    return results


def by_identifier(identifier):
    """Exact match by cardIdentifier."""
    _, index = _load()
    id_lower = identifier.lower().strip()
    if id_lower in index:
        return _card_summary(index[id_lower][0])
    return None


def batch(*names):
    """Batch lookup multiple cards by name."""
    results = []
    for name in names:
        found = by_name(name)
        if found:
            # Take the first match (most relevant)
            results.append(found[0])
        else:
            results.append({"name": name, "error": "not found"})
    return results


def detail(name):
    """Full card detail (all fields)."""
    _, index = _load()
    name_lower = name.lower().strip()
    if name_lower in index:
        return index[name_lower][0]
    # Partial match
    for key, cards in index.items():
        if name_lower in key:
            return cards[0]
    return None


def list_heroes():
    """List all hero cards."""
    cards, _ = _load()
    heroes = [c for c in cards if "Hero" in c.get("types", [])]
    results = []
    for h in heroes:
        young = "Young" if h.get("young") else "Adult"
        results.append({
            "name": h["name"],
            "identifier": h["cardIdentifier"],
            "classes": h.get("classes", []),
            "talents": h.get("talents", []),
            "life": h.get("life", ""),
            "intellect": h.get("intellect", ""),
            "age": young,
            "sets": h.get("sets", []),
        })
    return sorted(results, key=lambda x: x["name"])


def filter_legal(format_name, hero_name=None):
    """Filter cards legal in a format, optionally for a hero."""
    cards, _ = _load()
    fmt_lower = format_name.lower().strip()
    results = []
    for c in cards:
        legal = [f.lower() for f in c.get("legalFormats", [])]
        if fmt_lower not in legal:
            continue
        if hero_name:
            legal_heroes = [h.lower() for h in c.get("legalHeroes", [])]
            if hero_name.lower() not in legal_heroes:
                continue
        results.append(_card_summary(c))
    return results


def decklist_summary(names):
    """Process a decklist: given card names, return summary stats."""
    results = batch(*names)
    pitch_count = {"Red": 0, "Yellow": 0, "Blue": 0, "None": 0}
    type_count = {}
    total_cost = 0
    cost_count = 0

    for r in results:
        pl = r.get("pitchLabel", "None")
        pitch_count[pl] = pitch_count.get(pl, 0) + 1

        for t in r.get("types", []):
            type_count[t] = type_count.get(t, 0) + 1

        cost = r.get("cost", "")
        if isinstance(cost, (int, float)):
            total_cost += cost
            cost_count += 1

    return {
        "cards": results,
        "total": len(results),
        "pitchDistribution": pitch_count,
        "typeDistribution": type_count,
        "averageCost": round(total_cost / cost_count, 1) if cost_count else 0,
    }


# ── CLI ────────────────────────────────────────────────────────────────────
COMMANDS = {
    "name": (by_name, "Search cards by name"),
    "hero": (by_hero, "List cards legal for a hero"),
    "keyword": (by_keyword, "Search cards by keyword"),
    "id": (by_identifier, "Lookup by cardIdentifier"),
    "batch": (batch, "Batch lookup multiple cards"),
    "detail": (detail, "Full card detail"),
    "heroes": (list_heroes, "List all heroes"),
    "legal": (filter_legal, "Filter cards by format legality"),
    "decklist": (decklist_summary, "Process decklist names → stats"),
}


def main():
    if len(sys.argv) < 2:
        print("FAB Card Query Module\n")
        for cmd, (fn, desc) in COMMANDS.items():
            print(f"  cards {cmd:<12} {desc}")
        print("\nOptions: --json (JSON output), --compact (minimal)")
        sys.exit(0)

    cmd = sys.argv[1]
    output_json = "--json" in sys.argv
    compact = "--compact" in sys.argv

    # Parse flags and args
    flags = {"--hero": False, "--class": None, "--type": None, "--pitch": None}
    args = []
    for arg in sys.argv[2:]:
        if arg == "--json" or arg == "--compact":
            continue
        elif arg == "--hero":
            flags["--hero"] = True
        elif arg.startswith("--class="):
            flags["--class"] = arg.split("=", 1)[1]
        elif arg.startswith("--type="):
            flags["--type"] = arg.split("=", 1)[1]
        elif arg.startswith("--pitch="):
            flags["--pitch"] = arg.split("=", 1)[1]
        else:
            args.append(arg)

    if cmd not in COMMANDS:
        print(f"Unknown: {cmd}. Available: {', '.join(COMMANDS)}")
        sys.exit(1)

    fn, _ = COMMANDS[cmd]

    try:
        if cmd == "name":
            result = fn(args[0], hero_only=flags["--hero"]) if args else []
        elif cmd == "hero":
            result = fn(args[0], card_type=flags["--type"], pitch_color=flags["--pitch"]) if args else []
        elif cmd == "keyword":
            result = fn(args[0], hero_class=flags["--class"]) if args else []
        elif cmd == "id":
            result = fn(args[0]) if args else None
        elif cmd == "batch":
            result = fn(*args)
        elif cmd == "detail":
            result = fn(args[0]) if args else None
        elif cmd == "decklist":
            result = fn(args)
        elif cmd == "legal":
            result = fn(args[0], hero_name=args[1] if len(args) > 1 else None)
        else:
            result = fn()
    except (IndexError, TypeError) as e:
        print(f"Error: {e}")
        print(f"Usage: cards {cmd} <required args> [--flags]")
        sys.exit(1)

    if result is None:
        print("(not found)")
    elif output_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif compact:
        if isinstance(result, list):
            print(f"Count: {len(result)}")
            for r in result[:30]:
                print(f"  {r.get('name', r)}")
            if len(result) > 30:
                print(f"  ... +{len(result) - 30} more")
        else:
            print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        if isinstance(result, list):
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
