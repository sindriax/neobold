#!/usr/bin/env python3
"""Render the icon pack from art/catalogue.json and the glyphs in art/glyphs.

Every icon is the same tile, outline and hard shadow; only the glyph and its
colours change. Glyphs are SVG fragments drawn in a 100x100 box that maps onto
the tile, and use @ink, @paper, @tile, @accent and @extra as colours.

  brutify.py render -o app/src/main/res/drawable-nodpi
  brutify.py sheet -o build/contact-sheet.png
"""

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOGUE = ROOT / "art" / "catalogue.json"
GLYPHS = ROOT / "art" / "glyphs"

INK = "#241C31"
PAPER = "#FFFDF6"
GROUND = "#B7A6EF"

CANVAS = 192
TILE = 160
TILE_AT = 10
RADIUS = 48
STROKE = 9
SHADOW = 12
GLYPH_SCALE = TILE / 100


def load_catalogue():
    icons = json.loads(CATALOGUE.read_text())["icons"]
    seen = set()
    for icon in icons:
        if icon["drawable"] in seen:
            sys.exit(f"{icon['drawable']} is in the catalogue twice")
        seen.add(icon["drawable"])
    return icons


def icon_svg(icon):
    glyph = (GLYPHS / f"{icon['glyph']}.svg").read_text()
    colours = {
        "@ink": INK,
        "@paper": PAPER,
        "@tile": icon["tile"],
        "@accent": icon["accent"],
        "@extra": icon.get("extra", icon["accent"]),
    }
    for token, value in colours.items():
        glyph = glyph.replace(token, value)
    shadow_at = TILE_AT + SHADOW
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CANVAS} {CANVAS}" width="{CANVAS}" height="{CANVAS}">
<rect x="{shadow_at}" y="{shadow_at}" width="{TILE}" height="{TILE}" rx="{RADIUS}" fill="{INK}"/>
<rect x="{TILE_AT}" y="{TILE_AT}" width="{TILE}" height="{TILE}" rx="{RADIUS}" fill="{icon['tile']}" stroke="{INK}" stroke-width="{STROKE}"/>
<g transform="translate({TILE_AT} {TILE_AT}) scale({GLYPH_SCALE})" stroke="{INK}" stroke-width="{STROKE / GLYPH_SCALE:.2f}" stroke-linejoin="round" stroke-linecap="round">
{glyph}</g>
</svg>
"""


def rasterize(svg, out, size):
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as f:
        f.write(svg)
    try:
        subprocess.run(["resvg", "-w", str(size), "-h", str(size), f.name, str(out)], check=True)
    finally:
        Path(f.name).unlink()


def render(args):
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    icons = load_catalogue()
    for icon in icons:
        rasterize(icon_svg(icon), out / f"{icon['drawable']}.png", args.size)
    print(f"{len(icons)} icons at {args.size}px in {out}")


def sheet(args):
    from PIL import Image, ImageDraw

    icons = load_catalogue()
    big, small, cell, cols = CANVAS, 48, 220, 5
    rows = -(-len(icons) // cols)
    image = Image.new("RGB", (cols * cell + 40, rows * (cell + 40) + 40), GROUND)
    draw = ImageDraw.Draw(image)
    for x in range(0, image.width, 16):
        for y in range(0, image.height, 16):
            draw.ellipse((x - 1, y - 1, x + 1, y + 1), fill="#9C8BD6")

    with tempfile.TemporaryDirectory() as tmp:
        for i, icon in enumerate(icons):
            svg = icon_svg(icon)
            ox = 20 + (i % cols) * cell
            oy = 20 + (i // cols) * (cell + 40)
            for size, dx, dy in ((big, 0, 0), (small, cell - small - 18, big - small)):
                png = Path(tmp) / f"{icon['drawable']}-{size}.png"
                rasterize(svg, png, size)
                tile = Image.open(png).convert("RGBA")
                image.paste(tile, (ox + dx, oy + dy), tile)
            draw.text((ox + 10, oy + big + 8), icon["label"], fill=INK)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    image.save(out)
    print(f"contact sheet of {len(icons)} icons in {out}")


def main():
    if not shutil.which("resvg"):
        sys.exit("resvg is missing: brew install resvg")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("render", help="write one PNG per icon")
    r.add_argument("-o", "--out", default="build/png")
    r.add_argument("--size", type=int, default=CANVAS)
    r.set_defaults(func=render)
    s = sub.add_parser("sheet", help="all icons at 192 and 48 px on the wallpaper, for review")
    s.add_argument("-o", "--out", default="build/contact-sheet.png")
    s.set_defaults(func=sheet)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
