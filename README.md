# Neo Bold

A pastel icon pack for Android: chunky tiles, thick ink outlines and hard
shadows. Every app gets a small drawing of its own instead of a logo: a
cassette for Bandcamp, a jellyfish for Jellyfin, a whale for DeepSeek.

[**Download the latest APK**](../../releases/latest)

<p align="center">
  <img src="screenshots/home.png" width="200" alt="A home screen with Neo Bold icons, widgets and a pixel-art wallpaper" />
  <img src="screenshots/app.png" width="200" alt="The Home tab" />
  <img src="screenshots/icons.png" width="200" alt="The Icons tab" />
  <img src="screenshots/wallpapers.png" width="200" alt="The Wallpapers tab" />
</p>

## What's in it

- 752 icons for more than 2,200 apps, including the system apps of most phone makers
- Apps without an icon yet keep their own, set inside a Neo Bold tile
- A calendar icon that shows today's date
- 33 wallpapers: pixel-art scenes, a set in black with one neon accent, patterns, and six flat classics
- Five widgets (two clocks, a greeting, a calendar and shortcuts), each in eight looks
- Icons sorted into categories, in the app and in your launcher's icon picker
- English and Spanish

Missing an app? Open Neo Bold, go to **Request** and send the list.

## Installing

Install the APK and open Neo Bold. The Home tab checks your launcher and helps
you put the icons on.

You'll need a launcher that supports icon packs, like Nova, Lawnchair, Smart
Launcher, Niagara, Hyperion, Action or Apex. The stock Pixel launcher doesn't,
but the app will point you to a free one.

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

Built with Kotlin and Jetpack Compose; works on Android 7 and up.

## Credits

The drawings are original. The lists of which app each icon themes were
checked against the app filters of [Lawnicons](https://github.com/LawnchairLauncher/lawnicons)
(Apache-2.0) and, for a few apps, [Arcticons](https://github.com/Arcticons-Team/Arcticons)
(GPL-3.0). Set in Baloo 2 and Karla, both under the SIL Open Font License.
