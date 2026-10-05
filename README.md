# neobrutal

A neobrutalist icon pack for Android: pastel tiles, thick ink outlines and
hard shadows. Work in progress.

## Making icons

Icons are drawn as SVG glyphs in `art/glyphs` and listed with their colours in
`art/catalogue.json`. `scripts/brutify.py` puts each glyph on the shared tile
and renders the PNGs (needs `resvg` and, for the contact sheet, Pillow):

```bash
brew install resvg
python3 -m venv .venv && .venv/bin/pip install Pillow
.venv/bin/python scripts/brutify.py render -o build/png
.venv/bin/python scripts/brutify.py sheet
```
