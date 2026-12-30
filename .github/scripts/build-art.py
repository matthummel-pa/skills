#!/usr/bin/env python3
"""Build the README graphics: the hero, link buttons, icon tiles and social preview.

GitHub strips CSS from README markup and blocks web fonts in images, so type is drawn
as outlines. The look is navy on white, square corners, hairline rules, and lime for
signals only. You only need this to change the art or add an icon.

    pip install fonttools brotli uharfbuzz
    npm pack @fontsource/inter @fontsource/ibm-plex-sans @fontsource/ibm-plex-mono
    # unpack, then copy the four .woff2 files named in FONT_FILES into one folder
    FONT_DIR=/path/to/that/folder python3 .github/scripts/build-art.py

The social preview is written as SVG. Convert it to PNG with:
    rsvg-convert assets/social-preview.svg -o assets/social-preview.png
"""

from __future__ import annotations

import html
import io
import os
from functools import lru_cache
from pathlib import Path

import uharfbuzz as hb
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "ui"
FONT_DIR = Path(os.environ.get("FONT_DIR", ROOT / ".fonts"))
FONT_FILES = {
    "display": "inter-latin-800-normal.woff2",
    "label": "inter-latin-700-normal.woff2",
    "body": "ibm-plex-sans-latin-400-normal.woff2",
    "mono": "ibm-plex-mono-latin-500-normal.woff2",
}

# Lime is never a fill behind text and never carries meaning alone.
NAVY = "#0a192f"
WHITE = "#ffffff"
RULE = "#dadde0"  # navy at 15% on white
LIME = "#b6ff00"

# Keep counts and skill names out of the art, so a new skill never makes it stale.
KICKER = "Skill hub"
TITLE_LINES = ["Claude skills", "for WordPress", "and web work"]
TAGLINE_LINES = [
    "Free, plain-text instructions that show Claude how",
    "to do a job well. Install one, or take them all.",
]
TICKER = ["MIT licensed", "Plain Markdown", "No sign-up", "New skills on the way"]


@lru_cache(maxsize=None)
def load_font(name: str) -> hb.Font:
    font = TTFont(FONT_DIR / FONT_FILES[name])
    font.flavor = None  # WOFF2 to plain sfnt, which HarfBuzz reads
    buf = io.BytesIO()
    font.save(buf)
    return hb.Font(hb.Face(buf.getvalue()))


def outline(text: str, font_name: str, size: float, x: float, y: float, tracking: float = 0.0) -> tuple[str, float]:
    """Shape text with kerning and return (path data, advance width). Tracking is in em."""
    font = load_font(font_name)
    scale = size / font.face.upem
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": False})
    out: list[str] = []
    pen_x = x

    def pt(px: float, py: float) -> str:
        return f"{pen_x + px * scale:.1f} {y - py * scale:.1f}"

    funcs = hb.DrawFuncs()
    funcs.set_move_to_func(lambda px, py, _d: out.append(f"M{pt(px, py)}"))
    funcs.set_line_to_func(lambda px, py, _d: out.append(f"L{pt(px, py)}"))
    funcs.set_quadratic_to_func(lambda ax, ay, px, py, _d: out.append(f"Q{pt(ax, ay)} {pt(px, py)}"))
    funcs.set_cubic_to_func(lambda ax, ay, bx, by, px, py, _d: out.append(f"C{pt(ax, ay)} {pt(bx, by)} {pt(px, py)}"))
    funcs.set_close_path_func(lambda _d: out.append("Z"))
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        font.draw_glyph(info.codepoint, funcs, None)
        pen_x += pos.x_advance * scale + tracking * size
    return "".join(out), pen_x - x - tracking * size


def text_path(text: str, font_name: str, size: float, x: float, y: float, fill: str, tracking: float = 0.0) -> str:
    return f'<path fill="{fill}" d="{outline(text, font_name, size, x, y, tracking)[0]}"/>'


def panel_svg(width: int, height: int, pad: int, size: int, top: int, lede_size: int, bar_h: int, mono: float) -> str:
    """Mono kicker, big navy headline with one lime rule, short lede, navy ticker."""
    step = round(size * 0.92)
    left = pad - size * 0.04
    last_y = top + (len(TITLE_LINES) - 1) * step
    headline = "".join(
        text_path(line, "display", size, left, top + i * step, NAVY, -0.045) for i, line in enumerate(TITLE_LINES[:-1])
    )
    # A white edge on the last line's letters keeps the lime rule clear of descenders.
    last, last_w = outline(TITLE_LINES[-1], "display", size, left, last_y, -0.045)
    headline += (
        f'<path fill="{LIME}" d="M{pad} {last_y + size * 0.085:.1f}h{last_w - 4:.1f}v{size * 0.065:.1f}h-{last_w - 4:.1f}z"/>'
        f'<path d="{last}" fill="{NAVY}" stroke="{WHITE}" stroke-width="8" stroke-linejoin="round" paint-order="stroke"/>'
    )
    lede_y = last_y + size * 0.36 + lede_size
    lede = "".join(
        text_path(line, "body", lede_size, pad, lede_y + i * lede_size * 1.42, NAVY) for i, line in enumerate(TAGLINE_LINES)
    )

    # Ticker: facts spread evenly, with the lime square on the last one.
    labels = [text.upper() for text in TICKER]
    widths = [outline(text, "mono", mono, 0, 0, 0.1)[1] for text in labels]
    dot = mono * 1.4
    gap = (width - pad * 2 - sum(widths) - dot) / (len(labels) - 1)
    middle, ticker, x = height - bar_h / 2, [], float(pad)
    for i, (label, w) in enumerate(zip(labels, widths)):
        if i == len(labels) - 1:
            ticker.append(f'<rect x="{x:.1f}" y="{middle - mono * 0.35:.1f}" width="{mono * 0.7:.1f}" height="{mono * 0.7:.1f}" fill="{LIME}"/>')
            x += dot
        ticker.append(text_path(label, "mono", mono, x, middle + mono * 0.35, WHITE, 0.1))
        x += w + gap
    label = html.escape(f"{' '.join(TITLE_LINES)}. {' '.join(TAGLINE_LINES)} {'. '.join(TICKER)}.")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{label}">\n'
        f'  <rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" fill="{WHITE}" stroke="{RULE}"/>\n'
        f'  {text_path(KICKER.upper(), "mono", mono, pad, top - size * 1.02, NAVY, 0.14)}\n'
        f"  {headline}\n  {lede}\n"
        f'  <rect y="{height - bar_h}" width="{width}" height="{bar_h}" fill="{NAVY}"/>\n'
        f"  {''.join(ticker)}\n</svg>\n"
    )


def button_svg(label: str, primary: bool) -> str:
    """Square site button: solid navy, or white with a navy outline."""
    size, pad_x, h = 14, 18, 40
    text_w = outline(label, "label", size, 0, 0)[1]
    w = round(text_w + pad_x * 2)
    fill, ink = (NAVY, WHITE) if primary else (WHITE, NAVY)
    edge = RULE if primary else NAVY  # a light edge keeps the navy button visible in dark mode
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}">'
        f'<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" fill="{fill}" stroke="{edge}" stroke-width="1.5"/>'
        f'{text_path(label, "label", size, (w - text_w) / 2, h / 2 + 5, ink)}</svg>\n'
    )


# 24x24 line icons. Add one here, run this script, then use its name in catalog.json.
LINE_ICONS = {
    "code": "M8 6l-6 6 6 6M16 6l6 6-6 6M13.5 4l-3 16",
    "book": "M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3zM5 17a3 3 0 0 1 3-3h11",
    "search": "M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM20 20l-4-4",
    "pen": "M4 20l1-5L16 4l4 4L9 19zM13 7l4 4",
    "gauge": "M4 19a9 9 0 1 1 16 0zM12 14l4-5",
    "terminal": "M3 5h18v14H3zM7 9l3 3-3 3M12 15h5",
    "chat": "M4 5h16v11h-9l-4 4v-4H4zM8 9h8M8 12h5",
    "upload": "M12 15V4M7 9l5-5 5 5M4 15v5h16v-5",
    "plus": "M12 5v14M5 12h14",
    "blocks": "M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM16.500 13v7M13 16.500h7",
    "flow": "M4 4h6v6H4zM14 14h6v6h-6zM10 7h4a3 3 0 0 1 3 3v4",
    "eye": "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z",
    "check": "M9 4h6v3H9zM9 5H5v16h14V5h-4M8 13l3 3 5-5",
}


def tile_svg(name: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
        f'<rect x=".75" y=".75" width="46.5" height="46.5" fill="{WHITE}" stroke="{NAVY}" stroke-width="1.5"/>'
        f'<path transform="translate(12,12)" d="{LINE_ICONS[name]}" fill="none" stroke="{NAVY}" stroke-width="1.75" stroke-linecap="square" stroke-linejoin="miter"/></svg>\n'
    )


BUTTONS = [
    ("install", "Install", True),
    ("browse", "Browse skills", False),
    ("request", "Request a skill", False),
    ("labs", "Visit my dev hub", False),
]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    hero = panel_svg(width=900, height=496, pad=40, size=98, top=148, lede_size=22, bar_h=44, mono=13)
    social = panel_svg(width=1280, height=640, pad=80, size=120, top=190, lede_size=30, bar_h=64, mono=17)
    (OUT / "hero.svg").write_text(hero, encoding="utf-8")
    (ROOT / "assets" / "social-preview.svg").write_text(social, encoding="utf-8")
    for slug, label, primary in BUTTONS:
        (OUT / f"btn-{slug}.svg").write_text(button_svg(label, primary), encoding="utf-8")
    for name in LINE_ICONS:
        (OUT / f"icon-{name}.svg").write_text(tile_svg(name), encoding="utf-8")
    print(f"Wrote the hero, social preview, {len(BUTTONS)} buttons and {len(LINE_ICONS)} icons to assets/")


if __name__ == "__main__":
    main()
