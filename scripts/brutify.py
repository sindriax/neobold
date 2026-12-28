#!/usr/bin/env python3
"""Render the icon pack from art/catalogue.json and the glyphs in art/glyphs.

Every icon is the same tile, outline and hard shadow; only the glyph and its
colours change. Glyphs are SVG fragments drawn in a 100x100 box that maps onto
the tile, and use @ink, @paper, @tile, @accent and @extra as colours.

  brutify.py render     icon and wallpaper PNGs, appfilter.xml and drawable.xml
  brutify.py sheet      every icon at 192 and 48 px, for review
"""

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import quoteattr

ROOT = Path(__file__).resolve().parent.parent
CATALOGUE = ROOT / "art" / "catalogue.json"
RES = ROOT / "app" / "src" / "main" / "res"
GLYPHS = ROOT / "art" / "glyphs"
WALLPAPERS = ROOT / "art" / "wallpapers"

INK = "#241C31"
PAPER = "#FFFDF6"
GROUND = "#B7A6EF"
# Ink shadows vanish on dark wallpapers; this purple shows on dark and light.
SHADOW_FILL = "#6B4FD8"

CANVAS = 192
TILE = 160
TILE_AT = 10
RADIUS = 48
STROKE = 9
SHADOW = 12
GLYPH_SCALE = TILE / 100

# Apps the pack doesn't cover keep their own icon, cut to the tile: the launcher
# scales it by FALLBACK_SCALE, erases whatever FALLBACK_MASK covers, and draws
# the result between FALLBACK_BACK and FALLBACK_UPON.
FALLBACK_SCALE = 1.0
FALLBACK_TILE = "#D9CEF7"
FALLBACK_BACK = "iconback"
FALLBACK_MASK = "iconmask"
FALLBACK_UPON = "iconupon"


# Catalogue key -> the title launchers show in their icon pickers. The app translates these;
# IconCategory in the app must list the same titles.
CATEGORIES = {
    "system": "System",
    "google": "Google",
    "social": "Social",
    "media": "Film & music",
    "creative": "Photo & creative",
    "games": "Games",
    "shopping": "Shopping",
    "food": "Food",
    "travel": "Travel",
    "money": "Money",
    "work": "Work & tools",
    "ai": "AI",
    "learning": "Learning",
    "health": "Health",
    "news": "News & sport",
}


def load_catalogue():
    icons = json.loads(CATALOGUE.read_text())["icons"]
    seen = set()
    for icon in icons:
        if icon["drawable"] in seen:
            sys.exit(f"{icon['drawable']} is in the catalogue twice")
        if icon.get("category") not in CATEGORIES:
            sys.exit(f"{icon['drawable']} needs a category, one of: {', '.join(CATEGORIES)}")
        seen.add(icon["drawable"])
    return icons


# The numbers on the calendar icon: strokes in a 12x20 box, drawn like the glyphs, so no font is needed.
DIGITS = {
    "0": "M6 0a6 6 0 0 1 6 6v8a6 6 0 0 1-12 0V6a6 6 0 0 1 6-6z",
    "1": "M2 5l5-5v20",
    "2": "M1 5a5.500 5.500 0 0 1 11 1c0 5-11 9-11 14h11",
    "3": "M1 3c3-5 10-3 10 2s-5 5-5 5 6 0 6 5-8 7-11 2",
    "4": "M9 20V0L0 14h12",
    "5": "M11 0H2L1 9c3-3 11-2 11 5s-8 7-11 3",
    "6": "M10 0C4 3 1 8 1 14a5.500 5.500 0 0 0 11 0 5.500 5.500 0 0 0-11-1",
    "7": "M0 0h12L5 20",
    "8": "M6 9a4.500 4.500 0 1 1 0-9 4.500 4.500 0 1 1 0 9 5.500 5.500 0 1 0 0 11 5.500 5.500 0 1 0 0-11z",
    "9": "M11 7a5.500 5.500 0 1 1-11 0 5.500 5.500 0 0 1 11 0v3c0 6-3 9-9 10",
}
DIGIT_SCALE, DIGIT_GAP = 1.2, 5


def day_number(day):
    """A day of the month, centred on the page of the calendar glyph."""
    digits = str(day)
    width = len(digits) * 12 + (len(digits) - 1) * DIGIT_GAP
    paths = "".join(f'<path transform="translate({i * (12 + DIGIT_GAP)} 0)" d="{DIGITS[d]}"/>' for i, d in enumerate(digits))
    return (f'<g transform="translate({50 - width * DIGIT_SCALE / 2:.2f} 49) scale({DIGIT_SCALE})" fill="none" '
            f'stroke-width="{4.6 / DIGIT_SCALE:.2f}">{paths}</g>')


def icon_svg(icon, day=None):
    """The icon on its tile. With [day], the glyph named by the icon's "days" is used, with that number on it."""
    glyph = (GLYPHS / f"{icon['days' if day else 'glyph']}.svg").read_text()
    if day:
        glyph = glyph.replace("@day", day_number(day))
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
<rect x="{shadow_at}" y="{shadow_at}" width="{TILE}" height="{TILE}" rx="{RADIUS}" fill="{SHADOW_FILL}"/>
<rect x="{TILE_AT}" y="{TILE_AT}" width="{TILE}" height="{TILE}" rx="{RADIUS}" fill="{icon['tile']}" stroke="{INK}" stroke-width="{STROKE}"/>
<g transform="translate({TILE_AT} {TILE_AT}) scale({GLYPH_SCALE})" stroke="{INK}" stroke-width="{STROKE / GLYPH_SCALE:.2f}" stroke-linejoin="round" stroke-linecap="round">
{glyph}</g>
</svg>
"""


def rasterize(svg, out, size, height=None):
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as f:
        f.write(svg)
    try:
        subprocess.run(["resvg", "-w", str(size), "-h", str(height or size), f.name, str(out)], check=True)
    finally:
        Path(f.name).unlink()


def fallback_svgs():
    """The three layers launchers wrap around an unthemed app's own icon."""
    r, edge = RADIUS, TILE - 2 * RADIUS
    hole = (f"M{TILE_AT + r} {TILE_AT}h{edge}a{r} {r} 0 0 1 {r} {r}v{edge}a{r} {r} 0 0 1 -{r} {r}"
            f"h-{edge}a{r} {r} 0 0 1 -{r} -{r}v-{edge}a{r} {r} 0 0 1 {r} -{r}z")
    tile = f'x="{TILE_AT}" y="{TILE_AT}" width="{TILE}" height="{TILE}" rx="{RADIUS}"'
    shadow_at = TILE_AT + SHADOW
    layers = {
        FALLBACK_BACK: f'<rect x="{shadow_at}" y="{shadow_at}" width="{TILE}" height="{TILE}" rx="{RADIUS}" fill="{SHADOW_FILL}"/>\n'
                       f'<rect {tile} fill="{FALLBACK_TILE}"/>',
        FALLBACK_MASK: f'<path fill-rule="evenodd" d="M0 0h{CANVAS}v{CANVAS}H0z{hole}"/>',
        FALLBACK_UPON: f'<rect {tile} fill="none" stroke="{INK}" stroke-width="{STROKE}"/>',
    }
    return {
        name: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CANVAS} {CANVAS}" width="{CANVAS}" height="{CANVAS}">\n{body}\n</svg>\n'
        for name, body in layers.items()
    }


def appfilter(icons):
    lines = ['<?xml version="1.0" encoding="utf-8"?>', "<!-- Generated by scripts/brutify.py from art/catalogue.json. -->", "<resources>",
             f'    <iconback img1="{FALLBACK_BACK}" />', f'    <iconmask img1="{FALLBACK_MASK}" />',
             f'    <iconupon img1="{FALLBACK_UPON}" />', f'    <scale factor="{FALLBACK_SCALE}" />']
    for icon in icons:
        lines.append("")
        lines += [f'    <item component={quoteattr(c)} drawable="{icon["drawable"]}" />' for c in icon["components"]]
        if "days" in icon:
            # Launchers that know this tag show <prefix><day of the month> and change it at midnight.
            lines += [f'    <calendar component={quoteattr(c)} prefix="{icon["drawable"]}_" />' for c in icon["components"]]
    lines.append("</resources>")
    return "\n".join(lines) + "\n"


def drawable_list(icons):
    lines = ['<?xml version="1.0" encoding="utf-8"?>', "<!-- Generated by scripts/brutify.py from art/catalogue.json. -->", "<resources>", "    <version>1</version>"]
    for key, title in CATEGORIES.items():
        lines.append(f"    <category title={quoteattr(title)} />")
        lines += [f'    <item drawable="{icon["drawable"]}" name={quoteattr(icon["label"])} />' for icon in icons if icon["category"] == key]
    lines.append("</resources>")
    return "\n".join(lines) + "\n"


def render(args):
    res = Path(args.res)
    pngs = res / "drawable-nodpi"
    pngs.mkdir(parents=True, exist_ok=True)
    (res / "xml").mkdir(parents=True, exist_ok=True)
    icons = load_catalogue()
    for icon in icons:
        rasterize(icon_svg(icon), pngs / f"{icon['drawable']}.png", CANVAS)
        if "days" in icon:
            for day in range(1, 32):
                rasterize(icon_svg(icon, day), pngs / f"{icon['drawable']}_{day}.png", CANVAS)
    for name, svg in fallback_svgs().items():
        rasterize(svg, pngs / f"{name}.png", CANVAS)
    walls = sorted(WALLPAPERS.glob("*.svg"))
    for wall in walls:
        rasterize(wall.read_text(), pngs / f"wall_{wall.stem}.png", 1440, 3200)
    (res / "xml" / "appfilter.xml").write_text(appfilter(icons))
    (res / "xml" / "drawable.xml").write_text(drawable_list(icons))
    apps = sum(len(i["components"]) for i in icons)
    print(f"{len(icons)} icons, {apps} components, {len(walls)} wallpapers, into {res}")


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
    r = sub.add_parser("render", help="write the PNGs and the icon pack XML")
    r.add_argument("--res", default=str(RES))
    r.set_defaults(func=render)
    s = sub.add_parser("sheet", help="all icons at 192 and 48 px on the wallpaper, for review")
    s.add_argument("-o", "--out", default="build/contact-sheet.png")
    s.set_defaults(func=sheet)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
