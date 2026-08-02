#!/usr/bin/env python3
"""
FAB Primer HTML Generator.

Converts a FAB Primer Markdown file into a rich, visually-styled HTML document
with card images, pitch symbols, and responsive layout.

Usage:
  python generate_html.py <input.md> [--output output.html]
  python generate_html.py output/Arakni-Marionette-Primer.md
  python generate_html.py output/Arakni-Marionette-Primer.md --output primer.html

Features:
  - Embedded CSS (no external dependencies)
  - Card image integration (SVG placeholders by default, local cache if available)
  - Pitch symbol rendering ({r} → 🔴 badge, {p} → ⚡)
  - Responsive layout (mobile + desktop)
  - Print-friendly stylesheet
  - Sidebar table of contents
  - Color-coded deck sections
"""

import json
import os
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = PROJECT_ROOT / "scripts"

# Add scripts dir for imports
sys.path.insert(0, str(SCRIPTS_DIR))
from images import resolve_image, _find_card, _placeholder_svg_data_uri

# ── CSS (embedded in output) ──────────────────────────────────────────────────
CSS = r"""
/* ── Reset & Base ─────────────────────────────────────────────────────── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

:root {
  --bg: #0d1117;
  --bg-card: #161b22;
  --bg-elevated: #1c2129;
  --border: #30363d;
  --text: #e6edf3;
  --text-muted: #8b949e;
  --text-dim: #6e7681;
  --accent: #58a6ff;
  --accent-dim: #1f6feb;
  --red: #e03131;
  --yellow: #f0c040;
  --blue: #339af0;
  --green: #3fb950;
  --orange: #d29922;
  --purple: #a371f7;
  --red-bg: rgba(224,49,49,0.12);
  --yellow-bg: rgba(240,192,64,0.12);
  --blue-bg: rgba(51,154,240,0.12);
  --font: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans SC", "Microsoft YaHei", sans-serif;
  --font-mono: "Cascadia Code", "JetBrains Mono", "Fira Code", "Consolas", monospace;
  --radius: 8px;
  --shadow: 0 1px 3px rgba(0,0,0,0.3);
  --tooltip-shadow: 0 12px 32px rgba(0,0,0,0.6);
  --sidebar-w: 240px;
}

/* ── Light theme (default follows OS / saved preference) ─────────────── */
html[data-theme="light"] {
  --bg: #f6f8fa;
  --bg-card: #ffffff;
  --bg-elevated: #eef1f4;
  --border: #d5dce4;
  --text: #1f2328;
  --text-muted: #57606a;
  --text-dim: #6e7781;
  --accent: #0969da;
  --accent-dim: #1f6feb;
  --red-bg: rgba(224,49,49,0.08);
  --yellow-bg: rgba(210,153,34,0.10);
  --blue-bg: rgba(9,105,218,0.08);
  --shadow: 0 1px 3px rgba(0,0,0,0.15);
  --tooltip-shadow: 0 12px 32px rgba(0,0,0,0.25);
}

html { font-size: 18px; scroll-behavior: smooth; }
body {
  font-family: var(--font);
  background: var(--bg);
  color: var(--text);
  line-height: 1.8;
  display: flex;
  min-height: 100vh;
}

/* ── Sidebar TOC ──────────────────────────────────────────────────────── */
.sidebar {
  position: fixed; top: 0; left: 0; width: var(--sidebar-w); height: 100vh;
  background: var(--bg-card); border-right: 1px solid var(--border);
  overflow-y: auto; padding: 24px 16px; z-index: 10;
  font-size: 0.875rem;
}
.sidebar h3 { color: var(--text-muted); font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 12px; }
.sidebar a { display: block; color: var(--text-muted); text-decoration: none; padding: 4px 8px; border-radius: 4px; margin: 1px 0; transition: all 0.15s; }
.sidebar a:hover, .sidebar a.active { color: var(--text); background: var(--bg-elevated); }
.sidebar .tag { display: inline-block; font-size: 0.65rem; padding: 1px 6px; border-radius: 3px; margin-left: 4px; vertical-align: middle; }
.sidebar .tag.hero { background: var(--purple); color: #fff; }
.sidebar .tag.engine { background: var(--accent-dim); color: #fff; }
.sidebar .tag.matchup { background: var(--orange); color: #000; }

/* ── Main Content ─────────────────────────────────────────────────────── */
.main {
  margin-left: var(--sidebar-w); max-width: 960px; width: 100%;
  padding: 40px 48px 80px;
}
@media (max-width: 900px) {
  .sidebar { display: none; }
  .main { margin-left: 0; padding: 24px 16px; max-width: 100%; }
}

/* ── Hero Header ──────────────────────────────────────────────────────── */
.hero-header {
  display: flex; gap: 28px; align-items: flex-start; margin-bottom: 36px;
  padding: 28px; background: var(--bg-card); border-radius: var(--radius);
  border: 1px solid var(--border);
}
.hero-header .card-img { flex-shrink: 0; width: 180px; border-radius: 10px; overflow: hidden; box-shadow: var(--shadow); }
.hero-header .card-img img { width: 100%; display: block; }
.hero-header .hero-info h1 { font-size: 2rem; margin-bottom: 8px; color: var(--text); }
.hero-header .hero-info .subtitle { color: var(--text-muted); font-size: 1rem; margin-bottom: 12px; }
.hero-header .hero-stats { display: flex; gap: 12px; flex-wrap: wrap; margin-bottom: 16px; }
.hero-header .stat { background: var(--bg-elevated); border: 1px solid var(--border); border-radius: 6px; padding: 8px 14px; text-align: center; min-width: 60px; }
.hero-header .stat .val { font-size: 1.3rem; font-weight: bold; color: var(--text); }
.hero-header .stat .lbl { font-size: 0.7rem; color: var(--text-dim); text-transform: uppercase; letter-spacing: 0.05em; }
.meta-bar {
  display: flex; gap: 16px; flex-wrap: wrap; font-size: 0.85rem; color: var(--text-muted);
  padding: 12px 0; border-bottom: 1px solid var(--border); margin-bottom: 32px;
}
.meta-bar span { display: flex; align-items: center; gap: 4px; }

/* ── Section Headings ─────────────────────────────────────────────────── */
h1 { font-size: 2rem; color: var(--text); margin: 32px 0 12px; padding-bottom: 8px; border-bottom: 1px solid var(--border); }
h2 { font-size: 1.5rem; color: var(--text); margin: 28px 0 10px; }
h3 { font-size: 1.15rem; color: var(--text); margin: 20px 0 8px; }
h4 { font-size: 1rem; color: var(--text-muted); margin: 16px 0 6px; }

/* ── Pitch Badges ─────────────────────────────────────────────────────── */
.pitch { display: inline-block; width: 16px; height: 16px; border-radius: 50%; vertical-align: middle; margin: 0 1px; }
.pitch.red { background: var(--red); box-shadow: 0 0 6px rgba(224,49,49,0.4); }
.pitch.yellow { background: var(--yellow); box-shadow: 0 0 6px rgba(240,192,64,0.4); }
.pitch.blue { background: var(--blue); box-shadow: 0 0 6px rgba(51,154,240,0.4); }
.pitch-badge {
  display: inline-block; padding: 2px 8px; border-radius: 4px; font-size: 0.8rem; font-weight: 600;
  vertical-align: middle;
}
.pitch-badge.red { background: var(--red-bg); color: var(--red); border: 1px solid rgba(224,49,49,0.3); }
.pitch-badge.yellow { background: var(--yellow-bg); color: #d4a81c; border: 1px solid rgba(240,192,64,0.3); }
.pitch-badge.blue { background: var(--blue-bg); color: var(--blue); border: 1px solid rgba(51,154,240,0.3); }

/* ── Card Mentions ────────────────────────────────────────────────────── */
.card-mention {
  display: inline-flex; align-items: center; gap: 4px;
  background: var(--bg-elevated); border: 1px solid var(--border);
  border-radius: 5px; padding: 1px 8px; font-weight: 600; font-size: 0.9em;
  cursor: default; position: relative; white-space: nowrap;
}
.card-mention:hover { border-color: var(--accent); }
.card-mention .pitch-dot { width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0; }
.card-mention .pitch-dot.r { background: var(--red); }
.card-mention .pitch-dot.y { background: var(--yellow); }
.card-mention .pitch-dot.b { background: var(--blue); }

/* Card image tooltip */
.card-tooltip {
  display: none; position: absolute; bottom: calc(100% + 10px); left: 50%;
  transform: translateX(-50%); z-index: 20; width: 350px;
  border-radius: 12px; overflow: hidden; box-shadow: var(--tooltip-shadow);
  border: 2px solid var(--border); background: var(--bg-card);
}
.card-mention:hover .card-tooltip { display: block; }
.card-tooltip img { width: 100%; display: block; }

/* Right-side preview dock: uses the blank right margin on wide screens so the
   preview follows the scroll (position: fixed) and never occludes the body
   text. On narrow screens the script falls back to the floating tooltip. */
.card-preview-dock {
  display: none; position: fixed; right: 20px; top: 50%; z-index: 40;
  width: 340px; transform: translateY(-50%);
  flex-direction: column; align-items: center; gap: 8px;
}
.card-preview-dock.visible { display: flex; }
.card-preview-dock img {
  max-width: 100%; max-height: calc(100vh - 84px); height: auto;
  border-radius: 12px; box-shadow: var(--tooltip-shadow);
  border: 2px solid var(--border); background: var(--bg-card); display: block;
}
.card-preview-dock .card-preview-name {
  color: var(--text-muted); font-size: 0.8rem; text-align: center;
  max-width: 100%; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
}
/* In JS mode the script owns preview display (dock or floating tooltip), so
   suppress the CSS-only hover tooltip (it stays as the no-JS fallback). */
.js .card-mention:hover .card-tooltip { display: none; }

/* ── Card Gallery (clusters of cards) ────────────────────────────────── */
.card-gallery { display: flex; flex-wrap: wrap; gap: 16px; margin: 16px 0; justify-content: center; }
.card-gallery .card-slot { width: 160px; flex-shrink: 0; }
.card-gallery .card-slot img { width: 100%; border-radius: 8px; box-shadow: var(--shadow); }
.card-gallery .card-slot .label { text-align: center; font-size: 0.75rem; color: var(--text-muted); margin-top: 4px; }

/* ── Tables ───────────────────────────────────────────────────────────── */
table { width: 100%; border-collapse: collapse; margin: 16px 0; font-size: 0.9rem; }
thead th {
  background: var(--bg-elevated); color: var(--text-muted); font-weight: 600;
  text-transform: uppercase; font-size: 0.75rem; letter-spacing: 0.05em;
  padding: 10px 14px; text-align: left; border-bottom: 2px solid var(--border);
}
tbody td { padding: 8px 14px; border-bottom: 1px solid var(--border); }
tbody tr:nth-child(even) { background: rgba(255,255,255,0.015); }
tbody tr:hover { background: rgba(88,166,255,0.05); }

/* ── Code / Diagrams ──────────────────────────────────────────────────── */
code {
  font-family: var(--font-mono); font-size: 0.85em;
  background: var(--bg-elevated); padding: 2px 6px; border-radius: 4px;
  border: 1px solid var(--border);
}
pre {
  background: var(--bg-card); border: 1px solid var(--border); border-radius: var(--radius);
  padding: 16px; overflow-x: auto; margin: 16px 0; font-size: 0.85rem;
}
pre code { background: none; padding: 0; border: none; }
/* Code blocks that contain hoverable card mentions must not clip the 350px
   tooltip (overflow: visible lets it escape; :has() = modern browsers — the
   inline JS covers older browsers and every other clipping container). */
pre:has(.card-mention) { overflow: visible; }

/* ── Synergy / Flow diagrams ──────────────────────────────────────────── */
.flow-diagram {
  background: var(--bg-card); border: 1px solid var(--border); border-radius: var(--radius);
  padding: 20px 24px; margin: 16px 0;
}
.flow-diagram .flow-step { display: flex; align-items: flex-start; gap: 12px; margin: 10px 0; }
.flow-diagram .flow-num {
  flex-shrink: 0; width: 28px; height: 28px; border-radius: 50%;
  background: var(--accent-dim); color: #fff; display: flex; align-items: center;
  justify-content: center; font-size: 0.8rem; font-weight: bold;
}
.flow-diagram .arrow { color: var(--text-dim); margin: 2px 0 2px 14px; font-size: 0.85rem; }

/* ── Callouts ─────────────────────────────────────────────────────────── */
.callout {
  border-left: 3px solid var(--accent); background: rgba(88,166,255,0.06);
  padding: 12px 16px; border-radius: 0 var(--radius) var(--radius) 0; margin: 16px 0;
  font-size: 0.9rem;
}
.callout.warn { border-color: var(--orange); background: rgba(210,153,34,0.06); }
.callout.tip { border-color: var(--green); background: rgba(63,185,80,0.06); }
.callout.error { border-color: var(--red); background: var(--red-bg); }

/* ── Winrate badges ───────────────────────────────────────────────────── */
.winrate { display: inline-block; padding: 2px 8px; border-radius: 4px; font-weight: 700; font-size: 0.85rem; }
.winrate.favored { background: rgba(63,185,80,0.15); color: var(--green); }
.winrate.even { background: rgba(210,153,34,0.15); color: var(--orange); }
.winrate.unfavored { background: rgba(224,49,49,0.15); color: var(--red); }

/* ── Footer ───────────────────────────────────────────────────────────── */
.primer-footer {
  margin-top: 48px; padding: 20px 0; border-top: 1px solid var(--border);
  color: var(--text-dim); font-size: 0.8rem;
}
.primer-footer a { color: var(--text-muted); }

/* ── Theme toggle button ──────────────────────────────────────────────── */
.theme-toggle {
  position: fixed; top: 14px; right: 14px; z-index: 100;
  background: var(--bg-card); color: var(--text);
  border: 1px solid var(--border); border-radius: 999px;
  padding: 6px 14px; font-size: 0.85rem; cursor: pointer;
  box-shadow: var(--shadow); font-family: var(--font);
  transition: border-color 0.15s, background 0.2s, color 0.2s;
}
.theme-toggle:hover { border-color: var(--accent); }

/* ── Print Styles ─────────────────────────────────────────────────────── */
@media print {
  .sidebar { display: none; }
  .main { margin-left: 0; max-width: 100%; padding: 0; }
  body { background: #fff; color: #000; font-size: 11pt; }
  .hero-header { background: #f5f5f5; border: 1px solid #ccc; }
  table thead th { background: #eee; color: #333; }
  .card-tooltip { display: none !important; }
  .card-preview-dock { display: none !important; }
  .theme-toggle { display: none; }
  .callout { background: none; }
  a { color: #000; text-decoration: underline; }
}

/* ── Equipment grid ───────────────────────────────────────────────────── */
.equipment-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 12px; margin: 16px 0; }
.equipment-card { display: flex; gap: 12px; background: var(--bg-card); border: 1px solid var(--border); border-radius: var(--radius); padding: 14px; align-items: center; }
.equipment-card .slot-icon { font-size: 1.5rem; width: 40px; text-align: center; }
.equipment-card .eq-info .eq-name { font-weight: 600; color: var(--text); }
.equipment-card .eq-info .eq-desc { font-size: 0.8rem; color: var(--text-muted); margin-top: 2px; }

/* ── Responsive hero header ───────────────────────────────────────────── */
@media (max-width: 640px) {
  .hero-header { flex-direction: column; align-items: center; text-align: center; }
  .hero-header .hero-stats { justify-content: center; }
  .equipment-grid { grid-template-columns: 1fr; }
}
"""

# ── Inline scripts (injected via .replace(), NOT the f-string — their `{`/`}`
#    braces would be consumed as f-string fields) ───────────────────────────────
THEME_INIT_SCRIPT = r"""
<script>
/* Set theme before first paint: saved preference, else OS preference, else dark. */
(function () {
  var t;
  try { t = localStorage.getItem('fab-primer-theme'); } catch (e) {}
  if (!t) {
    try { t = window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark'; } catch (e) { t = 'dark'; }
  }
  document.documentElement.setAttribute('data-theme', t === 'light' ? 'light' : 'dark');
})();
</script>
"""

PAGE_SCRIPT = r"""
<script>
/* ── Light/dark theme toggle ─────────────────────────────────────────────── */
(function () {
  var btn = document.getElementById('theme-toggle');
  if (!btn) return;
  function label() {
    var dark = document.documentElement.getAttribute('data-theme') !== 'light';
    btn.textContent = dark ? '☀️ 浅色' : '🌙 深色';
  }
  btn.addEventListener('click', function () {
    var dark = document.documentElement.getAttribute('data-theme') !== 'light';
    document.documentElement.setAttribute('data-theme', dark ? 'light' : 'dark');
    try { localStorage.setItem('fab-primer-theme', dark ? 'light' : 'dark'); } catch (e) {}
    label();
  });
  label();
})();

/* ── Card preview: right-side dock with floating-tooltip fallback ─────────
   On wide screens the 350px preview shows in a fixed dock on the right (in the
   page's blank margin), so it follows the scroll and never occludes the body
   text. When there isn't room on the right (narrow screens), it falls back to a
   viewport-clamped floating tooltip near the mention, which can never be
   clipped by an ancestor with overflow (e.g. <pre> code blocks). The pure-CSS
   :hover rule stays as a no-JS fallback. */
(function () {
  'use strict';
  document.documentElement.classList.add('js');  // JS owns preview display
  var mentions = Array.prototype.slice.call(document.querySelectorAll('.card-mention'));
  var openTips = [];
  var dock = document.getElementById('card-preview');
  var dockImg = document.getElementById('card-preview-img');
  var dockName = document.getElementById('card-preview-name');
  var DOCK_W = 340;

  function dockAvailable() {
    if (!dock) return false;
    var main = document.querySelector('.main');
    var mainRight = main ? main.getBoundingClientRect().right : 0;
    return window.innerWidth - mainRight >= DOCK_W + 24;
  }

  function hideTip(tip) {
    tip.style.display = 'none';
    tip.style.visibility = 'hidden';
  }

  function placeFloating(mention, tip) {
    var r = mention.getBoundingClientRect();
    var vw = window.innerWidth, vh = window.innerHeight;
    var tw = Math.min(tip.offsetWidth || 350, vw - 16);
    var th = tip.offsetHeight;
    tip.style.width = tw + 'px';
    var top = r.top - th - 10;
    if (top < 8 && r.bottom + th + 18 < vh) top = r.bottom + 10;   // flip below
    else if (top < 8) top = 8;
    var left = r.left + r.width / 2 - tw / 2;
    left = Math.max(8, Math.min(left, vw - tw - 8));
    tip.style.top = top + 'px';
    tip.style.left = left + 'px';
    tip.style.visibility = 'visible';
  }

  function show(mention) {
    var tip = mention.querySelector('.card-tooltip');
    if (!tip) return;
    var img = tip.querySelector('img');
    if (dockAvailable()) {
      if (img) dockImg.src = img.src;
      dockName.textContent = mention.textContent;
      dock.classList.add('visible');
      hideTip(tip);          // suppress the inline tooltip while dock is used
      return;
    }
    // Floating fallback (narrow screens)
    tip.style.display = 'block';
    tip.style.position = 'fixed';
    tip.style.bottom = 'auto';
    tip.style.right = 'auto';
    tip.style.transform = 'none';
    tip.style.visibility = 'hidden';
    tip.style.left = '-9999px';
    tip.style.top = '-9999px';
    placeFloating(mention, tip);
    if (openTips.indexOf(tip) === -1) openTips.push(tip);
  }

  function hide(mention) {
    var t = mention.querySelector('.card-tooltip');
    if (t) {
      hideTip(t);
      var i = openTips.indexOf(t);
      if (i !== -1) openTips.splice(i, 1);
    }
    if (dock) dock.classList.remove('visible');
  }

  mentions.forEach(function (m) {
    m.addEventListener('mouseenter', function () { show(m); });
    m.addEventListener('mouseleave', function () { hide(m); });
  });

  window.addEventListener('resize', function () {
    openTips.forEach(hideTip);
    openTips = [];
    if (dock) dock.classList.remove('visible');
  });
  window.addEventListener('scroll', function () {
    openTips.forEach(hideTip);
    openTips = [];
  }, true);
  document.querySelectorAll('.card-tooltip img').forEach(function (img) {
    img.addEventListener('load', function () {
      openTips.forEach(function (tip) {
        var parent = tip.parentElement;
        if (parent) placeFloating(parent, tip);
      });
    });
  });
})();
</script>
"""

# ── Pitch symbol replacement ──────────────────────────────────────────────────
PITCH_REPLACEMENTS = [
    (r'\{r\}', '<span class="pitch red"></span>'),
    (r'\{y\}', '<span class="pitch yellow"></span>'),
    (r'\{b\}', '<span class="pitch blue"></span>'),
    (r'\{p\}', '<span style="color:#d29922;">⚡</span>'),  # generic resource
]


def _replace_pitch(text):
    """Replace {r}, {y}, {b}, {p} with colored HTML badges."""
    result = text
    for pattern, replacement in PITCH_REPLACEMENTS:
        result = re.sub(pattern, replacement, result)
    return result


# ── Card name detection ────────────────────────────────────────────────────────
def _load_db_names():
    """Load the set of all real card names from the local card database."""
    try:
        from images import _load_cards
        return {c.get("name", "") for c in _load_cards()}
    except Exception:
        return None


def _extract_card_names(text):
    """Extract unique card names from primer text.

    Strategy: collect candidates from multiple heuristics, then KEEP ONLY names
    that exist in the real card database. This eliminates Chinese phrases,
    meta labels, and composite strings being mistaken for card names.

    Candidates:
      1. Bold text: **Card Name**
      2. Full-database match: any card whose name appears as a substring
         (catches names written in sentences/tables without bold markers)
    """
    db_names = _load_db_names()
    if db_names is None:
        return sorted(_extract_card_names_bold_only(text))

    names = set()
    text_lower = text.lower()

    # Candidate 1: bold text — keep only if it's a real card name
    for match in re.finditer(r'\*\*(.+?)\*\*', text):
        name = match.group(1).strip()
        if name in db_names:
            names.add(name)

    # Candidate 2: full-database substring match
    for cname in db_names:
        if len(cname) >= 4 and cname.lower() in text_lower:
            names.add(cname)

    # Drop short names that are substrings of a longer detected card name.
    # Prevents nested/duplicate replacements (e.g. "Hook" inside "Gold-Baited Hook").
    filtered = set()
    names_sorted = sorted(names, key=len, reverse=True)
    for i, name in enumerate(names_sorted):
        if any(name != other and name.lower() in other.lower() for other in names_sorted[:i]):
            continue
        filtered.add(name)

    return sorted(filtered)


def _extract_card_names_bold_only(text):
    """Fallback extraction (no DB): bold text only, loosely filtered."""
    names = set()
    for match in re.finditer(r'\*\*(.+?)\*\*', text):
        name = match.group(1).strip()
        if len(name) > 3 and not name[0].isdigit() and '。' not in name and '：' not in name:
            names.add(name)
    return names


# Pitch marker immediately following a card name, e.g. "Deathly Wail (yellow)".
PITCH_TOKEN_RE = re.compile(r'\s*[（(]\s*(Red|red|Yellow|yellow|Blue|blue|R|Y|B|红|黄|蓝)\s*[)）]')
_PITCH_NORM = {"red": "red", "r": "red", "红": "red",
               "yellow": "yellow", "y": "yellow", "黄": "yellow",
               "blue": "blue", "b": "blue", "蓝": "blue"}


def _build_card_map(names):
    """Build a map of card name → {default, red, yellow, blue} image infos.

    Multi-pitch cards (e.g. Deathly Wail) have different art per pitch; keeping
    every variant lets a mention like "Deathly Wail (yellow)" show the yellow art.

    The "default" entry prefers the FIRST locally-cached pitch variant (so a deck
    that only downloaded blue Wrecker Romp gets the blue image as default).  Falls
    back to the DB-ordered first match (usually red) when nothing is cached.
    """
    card_map = {}
    for name in names:
        entry = {}
        for p in ["red", "yellow", "blue"]:
            entry[p] = resolve_image(name, pitch=p)
        # Default = first cached variant, else first DB match
        entry["default"] = entry["red"]  # fallback
        for p in ["red", "yellow", "blue"]:
            if entry[p]["source"] == "cache":
                entry["default"] = entry[p]
                break
        card_map[name] = entry
    return card_map


def _mention_repl(name, entry, full_text, match_end):
    """Mention HTML for a card name, preferring pitch-specific art when the name
    is immediately followed by a pitch marker like (Red) / (红) / (yellow)."""
    info = entry["default"]
    m = PITCH_TOKEN_RE.match(full_text, match_end)
    if m:
        p = _PITCH_NORM.get(m.group(1).lower())
        if p and entry.get(p, {}).get("source") != "placeholder":
            info = entry[p]
    return _card_mention_html(name, info)


# ── Markdown to HTML converter ─────────────────────────────────────────────────
def _escape_html(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _card_mention_html(name, info):
    """HTML for a hoverable card mention (name + 350px preview tooltip)."""
    img_url = info["url"]
    return (f'<span class="card-mention">{_escape_html(name)}'
            f'<span class="card-tooltip"><img src="{img_url}" loading="lazy" '
            f'alt="{_escape_html(name)}"/></span></span>')


def _convert_code_line(line, card_map):
    """Convert a code-block line so card names inside it are hoverable.

    Everything that is NOT a card name is HTML-escaped; card names are wrapped
    in hoverable mention spans (so the 350px preview works inside flow diagrams).
    """
    if not card_map:
        return _escape_html(line)

    # Collect all card-name matches with positions, longest-first to avoid
    # partial overlaps; then sort by start position.
    matches = []
    for name, entry in card_map.items():
        for m in re.finditer(re.escape(name), line):
            matches.append((m.start(), m.end(), name, entry))

    if not matches:
        return _escape_html(line)

    matches.sort(key=lambda m: m[0])
    parts = []
    pos = 0
    last_end = 0
    for start, end, name, entry in matches:
        if start < last_end:  # skip overlapping matches
            continue
        parts.append(_escape_html(line[pos:start]))
        parts.append(_mention_repl(name, entry, line, end))
        pos = end
        last_end = end
    parts.append(_escape_html(line[pos:]))

    return "".join(parts)


def _convert_inline(text, card_map):
    """Convert inline markdown elements to HTML."""
    # Card mentions FIRST (before bold/italic/code), so a card name stays
    # hoverable even when it is bolded, italicized, or backticked in the source.
    for name, entry in card_map.items():
        if name in text and entry["default"]["source"] in ("cache", "placeholder"):
            escaped = re.escape(name)
            text = re.sub(
                rf'(?<!")(?<!>)(?<!\.){escaped}(?!["\w])',
                lambda m, _e=entry: _mention_repl(name, _e, text, m.end()),
                text
            )

    # Pitch symbols
    text = _replace_pitch(text)

    # Bold / Italic / Inline code
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)

    return text


def markdown_to_html(md_text, card_map):
    """Convert primer markdown to HTML body content."""
    lines = md_text.split('\n')
    html_lines = []
    i = 0
    in_code_block = False
    in_table = False
    in_flow = False
    table_rows = []

    def flush_table():
        nonlocal table_rows
        if not table_rows:
            return ""
        html = '<table>\n'
        for ri, row in enumerate(table_rows):
            tag = 'th' if ri == 0 else 'td'
            html += '<tr>\n'
            for cell in row:
                html += f'<{tag}>{_convert_inline(cell, card_map)}</{tag}>\n'
            html += '</tr>\n'
        html += '</table>\n'
        table_rows = []
        return html

    def flush_flow():
        nonlocal in_flow
        in_flow = False
        return '</div>\n'

    while i < len(lines):
        line = lines[i]

        # Code blocks
        if line.strip().startswith('```'):
            if in_code_block:
                html_lines.append('</code></pre>\n')
                in_code_block = False
            else:
                html_lines.append('<pre><code>\n')
                in_code_block = True
            i += 1
            continue

        if in_code_block:
            html_lines.append(_convert_code_line(line, card_map) + '\n')
            i += 1
            continue

        # Flush table if non-table line
        if in_table and not line.strip().startswith('|'):
            html_lines.append(flush_table())
            in_table = False

        # Flush flow if non-flow line
        if in_flow and not (line.strip().startswith('```') or line.strip().startswith('步骤') or line.strip().startswith('→') or line.strip().startswith('-')):
            html_lines.append(flush_flow())

        # Skip separators
        if line.strip() in ('---', '***', '___'):
            html_lines.append('<hr>\n')
            i += 1
            continue

        # Metadata line
        if line.strip().startswith('> **'):
            content = line.strip()[2:]  # Remove "> "
            html_lines.append(f'<div class="meta-item">{_convert_inline(content, card_map)}</div>\n')
            i += 1
            continue
        if line.strip().startswith('>'):
            content = line.strip()[1:].strip()
            html_lines.append(f'<div class="meta-item">{_convert_inline(content, card_map)}</div>\n')
            i += 1
            continue

        # Table
        if line.strip().startswith('|') and line.strip().endswith('|'):
            if not in_table:
                in_table = True
            # Skip separator rows (|---|---|)
            if re.match(r'^\|[\s\-:|]+\|$', line.strip()):
                i += 1
                continue
            cells = [c.strip() for c in line.strip()[1:-1].split('|')]
            table_rows.append(cells)
            i += 1
            continue

        # Flow diagram
        if line.strip().startswith('```') and i + 1 < len(lines):
            next_line = lines[i + 1].strip() if i + 1 < len(lines) else ''
            if next_line.startswith('步骤'):
                html_lines.append('<div class="flow-diagram">\n')
                in_flow = True
                i += 1
                continue
            elif next_line.startswith('协同链示例'):
                html_lines.append('<div class="flow-diagram">\n')
                in_flow = True
                i += 1
                continue

        # Flow step
        if in_flow and (line.strip().startswith('步骤') or line.strip().startswith('→')):
            content = _convert_inline(line.strip(), card_map)
            # Wrap step numbers in flow-num
            content = re.sub(r'(步骤\s*\d+)', r'<span class="flow-num">\1</span>', content)
            html_lines.append(f'<div class="flow-step">{content}</div>\n')
            i += 1
            continue

        # Checkmark/Cross lists
        if re.match(r'^\s*[-•]\s+[✅❌⚠️✔✘]', line):
            content = _convert_inline(line.strip(), card_map)
            html_lines.append(f'<li class="check-item">{content[1:].strip()}</li>\n')
            i += 1
            continue

        # Headings
        h1_match = re.match(r'^#\s+(.+)$', line)
        if h1_match:
            text = _convert_inline(h1_match.group(1), card_map)
            slug = re.sub(r'[^\w]', '-', h1_match.group(1).lower())[:40]
            html_lines.append(f'<h1 id="{slug}">{text}</h1>\n')
            i += 1
            continue

        h2_match = re.match(r'^##\s+(.+)$', line)
        if h2_match:
            text = _convert_inline(h2_match.group(1), card_map)
            slug = re.sub(r'[^\w]', '-', h2_match.group(1).lower())[:40]
            html_lines.append(f'<h2 id="{slug}">{text}</h2>\n')
            i += 1
            continue

        h3_match = re.match(r'^###\s+(.+)$', line)
        if h3_match:
            text = _convert_inline(h3_match.group(1), card_map)
            slug = re.sub(r'[^\w]', '-', h3_match.group(1).lower())[:40]
            html_lines.append(f'<h3 id="{slug}">{text}</h3>\n')
            i += 1
            continue

        h4_match = re.match(r'^####\s+(.+)$', line)
        if h4_match:
            text = _convert_inline(h4_match.group(1), card_map)
            slug = re.sub(r'[^\w]', '-', h4_match.group(1).lower())[:40]
            html_lines.append(f'<h4 id="{slug}">{text}</h4>\n')
            i += 1
            continue

        # Blockquote / callout
        if line.strip().startswith('>') and not line.strip().startswith('> **'):
            content = line.strip()[1:].strip()
            callout_class = ''
            if '⚠️' in content or '警告' in content.lower():
                callout_class = ' warn'
            elif '❌' in content or '注意' in content:
                callout_class = ' error'
            elif '✅' in content or '推荐' in content:
                callout_class = ' tip'
            html_lines.append(f'<div class="callout{callout_class}">{_convert_inline(content, card_map)}</div>\n')
            i += 1
            continue

        # List items
        if re.match(r'^\s*[-•]\s+', line):
            content = _convert_inline(line.strip()[1:].strip(), card_map)
            html_lines.append(f'<li>{content}</li>\n')
            i += 1
            continue

        # Numbered list
        num_match = re.match(r'^(\d+)\.\s+(.+)$', line)
        if num_match:
            content = _convert_inline(num_match.group(2), card_map)
            html_lines.append(f'<li value="{num_match.group(1)}">{content}</li>\n')
            i += 1
            continue

        # Empty line
        if not line.strip():
            html_lines.append('\n')
            i += 1
            continue

        # Regular paragraph
        html_lines.append(f'<p>{_convert_inline(line.strip(), card_map)}</p>\n')
        i += 1

    # Flush any remaining state
    if in_table:
        html_lines.append(flush_table())
    if in_flow:
        html_lines.append(flush_flow())
    if in_code_block:
        html_lines.append('</code></pre>\n')

    return '\n'.join(html_lines)


# ── Sidebar TOC generator ─────────────────────────────────────────────────────
def _build_toc(html_body):
    """Extract headings from HTML body to build table of contents."""
    headings = []
    for match in re.finditer(r'<h([12])\s+id="([^"]+)"[^>]*>(.+?)</h\1>', html_body):
        level = int(match.group(1))
        slug = match.group(2)
        title = match.group(3)
        # Strip HTML tags from title
        title_clean = re.sub(r'<[^>]+>', '', title)
        headings.append((level, slug, title_clean))

    if not headings:
        return ""

    toc = '<nav class="sidebar">\n<h3>📋 目录</h3>\n'
    for level, slug, title in headings:
        indent = '  ' if level == 2 else ''
        toc += f'{indent}<a href="#{slug}">{title}</a>\n'
    toc += '</nav>'
    return toc


# ── Hero header extraction ─────────────────────────────────────────────────────
def _rebase_image_url(info, out_dir, image_base=None):
    """Convert a cached image path to one relative to the HTML output directory.

    info['url'] is relative to image_base (default: PROJECT_ROOT, i.e. the global
    cache at fab-primer/images/). When publishing a self-contained primer, image_base
    is the primer's own images/ dir so paths resolve to "images/x.webp".
    Data-URI placeholders pass through unchanged.
    """
    if info.get("source") != "cache" or info["url"].startswith("data:"):
        return info["url"]
    image_base = image_base or PROJECT_ROOT.resolve()
    # info['url'] looks like "images/x.webp"; take the basename against image_base
    abs_img = (image_base.resolve() / Path(info["url"]).name).resolve()
    try:
        return os.path.relpath(abs_img, out_dir).replace("\\", "/")
    except ValueError:  # cross-drive (rare on Windows)
        return abs_img.as_uri()


def _build_hero_header(md_text, card_map, hero_img_url):
    """Try to extract hero info and build a hero header block."""
    hero_name = None
    hero_stats = {}

    # Try to find hero name from first h1 or bold text in first paragraph
    for line in md_text.split('\n')[:30]:
        h1 = re.match(r'^#\s+(.+?)(?:\s+—|$)', line)
        if h1:
            hero_name = h1.group(1).strip()
            break
        bold = re.search(r'\*\*(Arakni.*?|Kayo.*?|Bravo.*?|Fai.*?|Kano.*?|Azalea.*?|Prism.*?|Dromai.*?|Viserai.*?|Uzuri.*?|Zen.*?)\*\*', line)
        if bold:
            hero_name = bold.group(1).strip()
            break

    if not hero_name:
        return ""

    # Try to parse stats like "40 生命 / 4 智力"
    stats_match = re.search(r'(\d+)\s*生命.*?(\d+)\s*智', md_text[:1000])
    life = stats_match.group(1) if stats_match else "?"
    intellect = stats_match.group(2) if stats_match else "?"

    # Try to find class/talent
    class_match = re.search(r'(?:是|英雄[,，]?\s*)((?:Chaos|Shadow|Draconic|Light|Ice|Earth|Lightning|Brute|Guardian|Ninja|Wizard|Ranger|Runeblade|Warrior|Assassin|Mechanologist|Illusionist)\s*)*(?:Assassin|Brute|Guardian|Ninja|Wizard|Ranger|Runeblade|Warrior|Mechanologist|Illusionist)', md_text[:1000])
    hero_class = class_match.group(1).strip() if class_match else ""

    meta_matches = list(re.finditer(r'> \*\*(.+?):\*\*\s*(.+)$', md_text[:800], re.MULTILINE))
    meta_html = ""
    if meta_matches:
        meta_html = '<div class="meta-bar">'
        for m in meta_matches:
            key = m.group(1)
            val = m.group(2)
            meta_html += f'<span><strong>{key}:</strong> {val}</span>'
        meta_html += '</div>'

    header = f'''<div class="hero-header">
  <div class="card-img"><img src="{hero_img_url}" alt="{hero_name}" loading="eager"/></div>
  <div class="hero-info">
    <h1>{hero_name}</h1>
    <div class="subtitle">{hero_class}</div>
    <div class="hero-stats">
      <div class="stat"><div class="val">{life}</div><div class="lbl">Life</div></div>
      <div class="stat"><div class="val">{intellect}</div><div class="lbl">Intellect</div></div>
    </div>
  </div>
</div>
{meta_html}'''

    return header


# ── Main generator ─────────────────────────────────────────────────────────────
def generate_html(md_path, output_path=None, image_base=None):
    """Convert a primer markdown file to rich HTML.

    Args:
        md_path: Path to the markdown primer file
        output_path: Optional output path (default: same name with .html extension)
        image_base: Optional directory containing the card images (default: the
            global cache at fab-primer/images/). Used when publishing a
            self-contained primer bundle.

    Returns:
        Path to the generated HTML file
    """
    md_path = Path(md_path)
    if not md_path.exists():
        print(f"Error: File not found: {md_path}")
        sys.exit(1)

    if output_path is None:
        output_path = md_path.with_suffix('.html')
    else:
        output_path = Path(output_path)
    if image_base is not None:
        image_base = Path(image_base)

    md_text = md_path.read_text(encoding="utf-8")

    print(f"[READ] {md_path}")
    print(f"   {len(md_text)} chars, {len(md_text.split(chr(10)))} lines")

    # Extract card names and build image map
    card_names = _extract_card_names(md_text)
    print(f"[CARDS] Detected {len(card_names)} card references")
    card_map = _build_card_map(card_names)
    cache_hits = sum(1 for e in card_map.values() if e["default"]["source"] == "cache")
    print(f"   {cache_hits} from cache, {len(card_names) - cache_hits} SVG placeholders")

    # Rebase cached image paths relative to the HTML output directory.
    # Card images resolve relative to PROJECT_ROOT (e.g. "images/x.webp") but the
    # HTML lives in output/, so we need "../images/x.webp". When image_base is
    # given (self-contained bundle), images live beside the HTML and resolve to
    # "images/x.webp".
    out_dir = output_path.resolve().parent
    for name, entry in card_map.items():
        for _key, info in entry.items():
            info["url"] = _rebase_image_url(info, out_dir, image_base)

    # Build hero header (must be done before markdown conversion to avoid
    # duplicate rendering of the hero section)
    hero_name_guess = re.match(r'^#\s+(.+?)(?:\s+—|$)', md_text, re.MULTILINE)
    hero_img_info = resolve_image(hero_name_guess.group(1).strip()) if hero_name_guess else {}
    hero_img_url = _rebase_image_url(hero_img_info, out_dir, image_base) if hero_img_info else ""
    hero_header = _build_hero_header(md_text, card_map, hero_img_url)

    # Convert main body
    body_html = markdown_to_html(md_text, card_map)

    # Build sidebar TOC
    toc = _build_toc(body_html)

    # Get primer title
    title_match = re.search(r'^#\s+(.+)$', md_text, re.MULTILINE)
    title = title_match.group(1).strip() if title_match else "FAB Primer"

    # Clean title for HTML
    title_clean = re.sub(r'<[^>]+>', '', title)

    # Assemble full HTML
    full_html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{_escape_html(title_clean)} — FAB Primer</title>
<style>
{CSS}
</style>
</head>
<body>
<button id="theme-toggle" class="theme-toggle" type="button" aria-label="切换明暗主题">☀️ 浅色</button>
<div id="card-preview" class="card-preview-dock">
  <img id="card-preview-img" alt=""/>
  <div id="card-preview-name" class="card-preview-name"></div>
</div>
{toc}
<main class="main">
{hero_header}
{body_html}
<footer class="primer-footer">
  <p>🃏 Generated by <strong>FAB Primer Skill</strong> v0.1 · CR v2.13.0 · 4960 cards</p>
  <p>⚠️ AI-assisted analysis — not battle-tested. Verify matchups and card interactions before tournament use.</p>
  <p>Card images © Legend Story Studios. This is a fan-made tool not affiliated with LSS.</p>
</footer>
</main>
</body>
</html>'''

    # Inject inline scripts via .replace() — the script bodies contain `{`/`}`
    # braces that would be consumed as f-string fields if inlined above.
    full_html = full_html.replace("</head>", THEME_INIT_SCRIPT + "\n</head>")
    full_html = full_html.replace("</body>", PAGE_SCRIPT + "\n</body>")

    output_path.write_text(full_html, encoding="utf-8")
    print(f"[DONE] Generated: {output_path}")
    print(f"   {len(full_html)} chars, {full_html.count(chr(10))} lines")

    return output_path


# ── CLI ────────────────────────────────────────────────────────────────────────
def main():
    if len(sys.argv) < 2:
        print("FAB Primer HTML Generator\n")
        print("Usage: python generate_html.py <primer.md> [--output output.html]")
        print("       python generate_html.py output/Arakni-Marionette-Primer.md")
        sys.exit(0)

    md_path = sys.argv[1]
    output_path = None
    image_base = None

    for i, arg in enumerate(sys.argv[2:], 2):
        if arg == "--output" and i + 1 < len(sys.argv):
            output_path = sys.argv[i + 1]
        elif arg == "--image-dir" and i + 1 < len(sys.argv):
            image_base = sys.argv[i + 1]

    generate_html(md_path, output_path, image_base=image_base)


if __name__ == "__main__":
    main()
