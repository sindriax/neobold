"""Draws the pixel-art wallpapers into the app: render.py [scene ...] [--preview DIR]."""
import argparse
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pixlib  # noqa: E402

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("scenes", nargs="*", help="scene files to draw, by name; all of them when empty")
parser.add_argument("--preview", help="also write each wallpaper at 1440x3200 into this folder")
args = parser.parse_args()
pixlib.PREVIEW = args.preview
for scene in sorted((HERE / "scenes").glob("*.py")):
    if not args.scenes or scene.stem in args.scenes:
        runpy.run_path(str(scene))
