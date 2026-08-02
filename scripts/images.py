#!/usr/bin/env python3
"""
FAB Card Image Resolver.

Resolves card images from multiple sources, with fallback chain:
  1. Local cache (fab-primer/images/{cardIdentifier}.webp)
  2. Official FAB cardvault API → image URL → download & cache
  3. SVG placeholder (generated on-the-fly, no external deps)

Usage:
  python images.py resolve "Command and Conquer" --pitch red
  python images.py resolve-batch "Kayo" "Pulping" "Wild Ride"
  python images.py download-all --decklist deck.txt
  python images.py placeholder "Codex of Frailty" --pitch yellow

Integration:
  from images import resolve_image, resolve_batch, svg_placeholder
"""

import json
import os
import sys
import base64
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "images"
DATA_DIR = PROJECT_ROOT / "data"
CARDS_FILE = DATA_DIR / "cards.json"
IMAGE_CACHE_INDEX = IMAGES_DIR / "cache_index.json"

# ── Ensure image directory exists ─────────────────────────────────────────────
IMAGES_DIR.mkdir(exist_ok=True)

_cards_data = None


def _load_cards():
    global _cards_data
    if _cards_data is None:
        with open(CARDS_FILE, "r", encoding="utf-8") as f:
            _cards_data = json.load(f)
    return _cards_data


def _find_card(name, pitch=None):
    """Find a card by name, optionally filtered by pitch color."""
    cards = _load_cards()
    name_lower = name.lower().strip()

    # Collect matches
    exact_matches = []
    partial_matches = []

    for c in cards:
        c_name = c["name"].lower()
        if c_name == name_lower:
            exact_matches.append(c)
        elif name_lower in c_name:
            partial_matches.append(c)

    candidates = exact_matches or partial_matches

    if pitch:
        pitch_val = {"red": 1, "yellow": 2, "blue": 3, "r": 1, "y": 2, "b": 3}.get(pitch.lower())
        if pitch_val:
            pitched = [c for c in candidates if c.get("pitch") == pitch_val]
            if pitched:
                candidates = pitched

    return candidates[0] if candidates else None


def _card_identifier(card):
    """Get the unique cardIdentifier from a card dict."""
    return card.get("cardIdentifier", "")


def _local_image_path(identifier):
    """Path to locally cached card image."""
    return IMAGES_DIR / f"{identifier}.webp"


def _cache_index():
    """Load or create the image cache index."""
    if IMAGE_CACHE_INDEX.exists():
        with open(IMAGE_CACHE_INDEX, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def _save_cache_index(index):
    with open(IMAGE_CACHE_INDEX, "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)


def resolve_image(name, pitch=None, format="url"):
    """Resolve a card image, returning the best available option.

    Args:
        name: Card name
        pitch: Optional pitch filter ("red", "yellow", "blue")
        format: "url" (relative path), "data_uri", "html_img"

    Returns:
        dict with keys: url, source ("cache"|"placeholder"), identifier
    """
    card = _find_card(name, pitch)
    if not card:
        return {
            "url": _placeholder_svg_data_uri("Unknown Card", "", "None"),
            "source": "placeholder",
            "identifier": "unknown",
        }

    identifier = _card_identifier(card)
    local_path = _local_image_path(identifier)

    # 1. Local cache hit (exact identifier)
    if local_path.exists():
        url = str(local_path.relative_to(PROJECT_ROOT)).replace("\\", "/")
        if format == "data_uri":
            with open(local_path, "rb") as f:
                b64 = base64.b64encode(f.read()).decode()
            url = f"data:image/webp;base64,{b64}"
        return {"url": url, "source": "cache", "identifier": identifier}

    # 1b. Local cache hit (any pitch variant, e.g. saltwater-swell-red/blue)
    #     When querying without a pitch filter, match any cached variant by prefix.
    if pitch is None and IMAGES_DIR.exists():
        prefix = identifier.rsplit("-", 1)[0]  # strip -red/-yellow/-blue suffix
        for f in IMAGES_DIR.glob(f"{prefix}-*.webp"):
            url = str(f.relative_to(PROJECT_ROOT)).replace("\\", "/")
            return {"url": url, "source": "cache", "identifier": f.stem}

    # 2. SVG placeholder (no external deps)
    svg = _placeholder_svg_data_uri(
        card["name"],
        card.get("typeText", ""),
        card.get("pitchLabel", ""),
        cost=card.get("cost", ""),
        power=card.get("power", ""),
        defense=card.get("defense", ""),
        keywords=card.get("keywords", []),
    )
    return {"url": svg, "source": "placeholder", "identifier": identifier}


def resolve_batch(names_with_pitch):
    """Batch resolve card images.

    Args:
        names_with_pitch: list of (name, pitch) tuples, or just names

    Returns:
        dict mapping name → image info
    """
    results = {}
    for item in names_with_pitch:
        if isinstance(item, tuple):
            name, pitch = item
        else:
            name, pitch = item, None
        results[name] = resolve_image(name, pitch)
    return results


def _pitch_color(pitch_label):
    """CSS color for pitch."""
    return {"Red": "#e03131", "Yellow": "#f0c040", "Blue": "#339af0"}.get(pitch_label, "#888")


def _pitch_symbol_svg(pitch_label):
    """Small SVG circle for pitch indicator."""
    color = _pitch_color(pitch_label)
    return f'<circle cx="0" cy="0" r="8" fill="{color}" stroke="rgba(255,255,255,0.3)" stroke-width="1"/>'


def _placeholder_svg_data_uri(name, type_text, pitch_label, cost="", power="", defense="", keywords=None):
    """Generate an SVG card placeholder as a data URI.

    Creates a visually appealing card-shaped placeholder that shows
    card name, type, cost, and pitch color band.
    """
    keywords = keywords or []
    color = _pitch_color(pitch_label)
    border_color = color if pitch_label != "None" else "#555"

    # Escape for SVG/XML
    def esc(s):
        return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

    name_esc = esc(name)
    type_esc = esc(type_text) if type_text else ""

    # Truncate long names
    display_name = name if len(name) <= 28 else name[:26] + "…"

    # Build keyword badges
    kw_badges = ""
    for i, kw in enumerate(keywords[:3]):
        y = 170 + i * 20
        kw_badges += f'''
        <rect x="14" y="{y}" rx="3" width="{min(len(kw)*7+16, 140)}" height="16" fill="rgba(255,255,255,0.08)"/>
        <text x="22" y="{y+12}" font-size="9" fill="rgba(255,255,255,0.6)">{esc(kw)}</text>'''

    # Stats row
    stats = ""
    stat_x = 160
    if cost:
        stats += f'<text x="{stat_x}" y="206" font-size="11" fill="#aaa" text-anchor="middle">Cost</text>'
        stats += f'<text x="{stat_x}" y="222" font-size="16" fill="#fff" text-anchor="middle" font-weight="bold">{esc(str(cost))}</text>'
        stat_x += 50
    if power:
        stats += f'<text x="{stat_x}" y="206" font-size="11" fill="#e03131" text-anchor="middle">Power</text>'
        stats += f'<text x="{stat_x}" y="222" font-size="16" fill="#e03131" text-anchor="middle" font-weight="bold">{esc(str(power))}</text>'
        stat_x += 50
    if defense:
        stats += f'<text x="{stat_x}" y="206" font-size="11" fill="#339af0" text-anchor="middle">Def</text>'
        stats += f'<text x="{stat_x}" y="222" font-size="16" fill="#339af0" text-anchor="middle" font-weight="bold">{esc(str(defense))}</text>'

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 250 350" width="250" height="350">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1a1a2e"/>
      <stop offset="100%" stop-color="#16213e"/>
    </linearGradient>
    <linearGradient id="border-grad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{border_color}"/>
      <stop offset="100%" stop-color="{border_color}88"/>
    </linearGradient>
  </defs>
  <!-- Card frame -->
  <rect x="1" y="1" width="248" height="348" rx="12" fill="url(#bg)" stroke="url(#border-grad)" stroke-width="2"/>
  <!-- Top pitch band -->
  <rect x="1" y="1" width="248" height="6" rx="3" fill="{color}" opacity="0.8"/>
  <!-- Type line -->
  <rect x="1" y="135" width="248" height="1" fill="rgba(255,255,255,0.1)"/>
  <!-- Card name -->
  <text x="125" y="38" font-size="16" fill="#fff" text-anchor="middle" font-weight="bold" font-family="sans-serif">{esc(display_name)}</text>
  <!-- Pitch indicator -->
  <circle cx="40" cy="60" r="10" fill="{color}" opacity="0.3" stroke="{color}" stroke-width="1.5"/>
  <text x="40" y="64" font-size="8" fill="{color}" text-anchor="middle">{esc(pitch_label[:1] if pitch_label != "None" else "?")}</text>
  <!-- Type text -->
  <text x="125" y="152" font-size="11" fill="#aaa" text-anchor="middle">{esc(type_esc)}</text>
  <!-- Art area placeholder -->
  <rect x="14" y="64" width="222" height="65" rx="4" fill="rgba(255,255,255,0.03)" stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
  <text x="125" y="102" font-size="24" fill="rgba(255,255,255,0.06)" text-anchor="middle">🎴</text>
  <!-- Keywords -->
  {kw_badges}
  <!-- Stats box -->
  <rect x="14" y="195" width="222" height="36" rx="4" fill="rgba(0,0,0,0.3)"/>
  {stats}
  <!-- Bottom bar -->
  <rect x="1" y="340" width="248" height="8" rx="4" fill="{color}" opacity="0.3"/>
</svg>'''

    b64 = base64.b64encode(svg.encode()).decode()
    return f"data:image/svg+xml;base64,{b64}"


# ── CLI ───────────────────────────────────────────────────────────────────────
def main():
    if len(sys.argv) < 2:
        print("FAB Card Image Resolver\n")
        print("Commands:")
        print("  resolve <name> [--pitch red|yellow|blue]   Get image for one card")
        print("  placeholder <name> [--pitch red|yellow|blue] Generate SVG placeholder")
        print("  batch <name1> <name2> ...                    Batch resolve")
        print("  download-all                                 Download all card images (if API available)")
        sys.exit(0)

    cmd = sys.argv[1]
    args = sys.argv[2:]

    # Parse --pitch flag
    pitch = None
    clean_args = []
    for i, a in enumerate(args):
        if a == "--pitch" and i + 1 < len(args):
            pitch = args[i + 1]
        elif args[i - 1] != "--pitch" if i > 0 else True:
            clean_args.append(a)
    args = [a for a in args if a != "--pitch" and (args.index(a) == 0 or args[args.index(a) - 1] != "--pitch")]

    if cmd == "resolve" and args:
        result = resolve_image(args[0], pitch=pitch)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif cmd == "placeholder" and args:
        card = _find_card(args[0], pitch=pitch)
        if card:
            svg = _placeholder_svg_data_uri(
                card["name"], card.get("typeText", ""), card.get("pitchLabel", ""),
                cost=card.get("cost", ""), power=card.get("power", ""), defense=card.get("defense", ""),
                keywords=card.get("keywords", []),
            )
            print(svg)
        else:
            print(_placeholder_svg_data_uri(args[0], "", "None"))
    elif cmd == "batch":
        results = resolve_batch(args)
        for name, info in results.items():
            print(f"{name}: {info['source']} → {info['url'][:80]}...")
    elif cmd == "download-all":
        print("Image download requires the official FAB cardvault API.")
        print("This feature is not yet implemented (API access restrictions).")
        print("Currently using SVG placeholders for all cards.")
    else:
        print(f"Unknown: {cmd}")


if __name__ == "__main__":
    main()
