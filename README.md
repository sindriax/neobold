# Neo Bold

A bold pastel icon pack for Android, in the neobrutalist style: pastel tiles,
thick ink outlines and hard shadows. Work in progress.

## Making icons

Icons are drawn as SVG glyphs in `art/glyphs` and listed with their colours,
category and the apps they theme in `art/catalogue.json`. `scripts/brutify.py` puts
each glyph on the shared tile, renders the PNGs into the app and writes
`appfilter.xml` and `drawable.xml` from the same catalogue (needs `resvg`
and, for the contact sheet, Pillow):

```bash
brew install resvg
python3 -m venv .venv && .venv/bin/pip install Pillow
.venv/bin/python scripts/brutify.py render
.venv/bin/python scripts/brutify.py sheet
```

Never edit the generated files by hand; change the catalogue and render again.

## Making wallpapers

The six classic wallpapers are SVGs in `art/wallpapers`, rendered by
`brutify.py render` along with the icons. The pixel-art ones are drawn by
code, one script per scene in `scripts/pixelwalls/scenes`, on a 240x534
canvas. They are stored that small and the app enlarges them without
smoothing, so they stay sharp on any screen:

```bash
.venv/bin/python scripts/pixelwalls/render.py                  # all of them
.venv/bin/python scripts/pixelwalls/render.py crossing --preview build/walls
```

`pixlib.py` holds the shared pieces (dithered gradients, glows, clouds,
palms, a tiny font); `noir.py` adds the black-and-grey set's palette.

## Building

JDK 17 and the Android SDK:

```bash
./gradlew assembleDebug testDebugUnitTest
```

Works on Android 7 and up, with launchers that support icon packs (Nova,
Lawnchair, Smart Launcher, Niagara, Hyperion, Action, Apex and others).

## Credits

The drawings are original. The lists of which app each icon themes were
checked against the app filters of [Lawnicons](https://github.com/LawnchairLauncher/lawnicons)
(Apache-2.0) and, for a few apps, [Arcticons](https://github.com/Arcticons-Team/Arcticons)
(GPL-3.0). Set in Baloo 2 and Karla, both under the SIL Open Font License.
