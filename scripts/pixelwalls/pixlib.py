"""Pixel-art wallpaper kit. Scenes are drawn at 240x534 and stored that small; the app enlarges them."""
import math
import random
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

W, H = 240, 534
INK = "#241C31"
PAPER = "#FFFDF6"
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
RES = Path(__file__).resolve().parents[2] / "app" / "src" / "main" / "res" / "drawable-nodpi"
# Set to a folder to also get each wallpaper at phone size, for looking at.
PREVIEW = None

FONT = {
    "A": [".#.", "#.#", "###", "#.#", "#.#"], "B": ["##.", "#.#", "##.", "#.#", "##."],
    "C": ["###", "#..", "#..", "#..", "###"], "E": ["###", "#..", "##.", "#..", "###"],
    "H": ["#.#", "#.#", "###", "#.#", "#.#"], "I": ["#", "#", "#", "#", "#"],
    "M": ["#...#", "##.##", "#.#.#", "#...#", "#...#"], "N": ["#..#", "##.#", "#.##", "#..#", "#..#"],
    "O": ["###", "#.#", "#.#", "#.#", "###"], "P": ["###", "#.#", "###", "#..", "#.."],
    "R": ["##.", "#.#", "##.", "#.#", "#.#"], "T": ["###", ".#.", ".#.", ".#.", ".#."],
    "U": ["#.#", "#.#", "#.#", "#.#", "###"], "G": ["###", "#..", "#.#", "#.#", "###"],
    "S": ["###", "#..", "###", "..#", "###"], "X": ["#.#", "#.#", ".#.", "#.#", "#.#"],
    " ": ["..", "..", "..", "..", ".."],
}
MARKS = {
    "grave": [(0, -3), (1, -2)], "acute": [(2, -3), (1, -2)], "circ": [(0, -2), (1, -3), (2, -2)],
    "hook": [(1, -3), (2, -3), (2, -2)], "horn": [(3, -1)],
}

CAT = [
    "..#.....#.....",
    "..##...##.....",
    "..#######.....",
    "..#######.....",
    "..#######.....",
    "...#####......",
    "..#######.....",
    ".#########....",
    ".#########..#.",
    ".#########...#",
    ".#########...#",
    ".##########.##",
    ".############.",
]
CAT_SMALL = [
    ".#...#...",
    ".##.##...",
    ".#####...",
    ".#####...",
    "..###....",
    ".#####..#",
    "#######.#",
    "#######.#",
    "########.",
]


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def threshold(x, y):
    return (BAYER[y % 4][x % 4] + 0.5) / 16


class Scene:
    def __init__(self, seed=7):
        self.im = Image.new("RGB", (W, H))
        self.px = self.im.load()
        self.d = ImageDraw.Draw(self.im)
        self.rnd = random.Random(seed)

    def put(self, x, y, c):
        if 0 <= x < W and 0 <= y < H:
            self.px[x, y] = rgb(c) if isinstance(c, str) else c

    def get(self, x, y):
        return self.px[min(W - 1, max(0, x)), min(H - 1, max(0, y))]

    def bands(self, y0, y1, stops, x0=0, x1=W, soft=0.5, inside=None):
        """Vertical gradient through stops [(y, colour)], dithered only around each seam."""
        for y in range(y0, y1):
            i = max((k for k, (sy, _) in enumerate(stops) if sy <= y), default=0)
            ca = cb = stops[i][1]
            f = 0
            if i < len(stops) - 1:
                cb = stops[i + 1][1]
                f = (y - stops[i][0]) / (stops[i + 1][0] - stops[i][0])
                f = min(1, max(0, (f - (1 - soft) / 2) / soft))
            for x in range(x0, x1):
                if inside is None or inside(x, y):
                    self.put(x, y, cb if f > threshold(x, y) else ca)

    def glow(self, cx, cy, r, colour, strength=1.0, squash=1.0, only=None, power=1.5):
        for y in range(int(cy - r * squash), int(cy + r * squash) + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                if not (0 <= x < W and 0 <= y < H) or (only and not only(x, y)):
                    continue
                dist = math.hypot(x - cx, (y - cy) / squash) / r
                if dist < 1 and (1 - dist) ** power * strength > threshold(x, y):
                    self.put(x, y, colour)

    def dither(self, x0, y0, x1, y1, colour, level):
        """Fill a rectangle with one dither level; level may be a function of (x, y)."""
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                f = level(x, y) if callable(level) else level
                if f > threshold(x, y):
                    self.put(x, y, colour)

    def disc(self, cx, cy, r, c, outline=None):
        self.d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c, outline=outline)

    def rect(self, x0, y0, x1, y1, fill=None, outline=None):
        self.d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline)

    def line(self, x0, y0, x1, y1, c, width=1):
        self.d.line([x0, y0, x1, y1], fill=c, width=width)

    def poly(self, pts, fill=None, outline=None):
        self.d.polygon(pts, fill=fill, outline=outline)

    def wire(self, x0, y0, x1, y1, sag, c=INK):
        steps = int(abs(x1 - x0) * 2) + 2
        for s in range(steps + 1):
            t = s / steps
            self.put(round(x0 + (x1 - x0) * t), round(y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)), c)

    def sprite(self, rows, x, y, palette, flip=False):
        for j, row in enumerate(rows):
            if flip:
                row = row[::-1]
            for i, ch in enumerate(row):
                if ch in palette:
                    self.put(x + i, y + j, palette[ch])

    @staticmethod
    def text_width(string):
        return sum(len(FONT[ch][0]) + 1 for ch in string) - 1

    def text(self, x, y, string, colour, marks=None):
        """Tiny capitals; marks maps a letter index to diacritics from MARKS. colour may be a function of x."""
        for i, ch in enumerate(string):
            rows = FONT[ch]
            self.sprite(rows, x, y, {"#": colour(x) if callable(colour) else colour})
            for name in (marks or {}).get(i, ()):
                for dx, dy in MARKS[name]:
                    self.put(x + dx - (1 if ch == "I" else 0), y + dy, colour)
            x += len(rows[0]) + 1
        return x

    def stars(self, n, ymax, colours, power=1.6):
        for _ in range(n):
            self.put(self.rnd.randrange(W), int(self.rnd.random() ** power * ymax), self.rnd.choice(colours))

    def twinkle(self, x, y, core=PAPER, tip="#B7A6EF"):
        for dx, dy in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]:
            self.put(x + dx, y + dy, core)
        for dx, dy in [(2, 0), (-2, 0), (0, 2), (0, -2)]:
            self.put(x + dx, y + dy, tip)

    def crescent(self, cx, cy, r, colour, cut=(7, -4)):
        mask = Image.new("L", (W, H), 0)
        md = ImageDraw.Draw(mask)
        md.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
        md.ellipse([cx - r + cut[0], cy - r + cut[1], cx + r + cut[0], cy + r + cut[1]], fill=0)
        self.im.paste(rgb(colour), mask=mask)

    def streak(self, x, y, length, dark, lit):
        """A thin stepped cloud, lit from underneath."""
        rows = [(0.28, 0.72), (0.1, 0.9), (0, 1), (0.16, 0.84)]
        for i, (a, b) in enumerate(rows):
            for xx in range(x + int(length * a), x + int(length * b)):
                self.put(xx, y + i, lit if i == len(rows) - 1 else dark)
        for xx in range(x + int(length * 0.55), x + int(length * 1.12)):
            self.put(xx, y + 4, lit)

    def cumulus(self, blobs, base, shade, mid, light, lit_rows=11):
        """Lumpy cloud from circles: each lobe gets a shaded crown, and the flat underside is lit."""
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        for cx, cy, r in sorted(blobs, key=lambda b: b[1]):
            ld.ellipse([cx - r, cy - r, cx + r, cy + r], fill=shade)
            ld.ellipse([cx - r + 2, cy - r + 3, cx + r, cy + r + 2], fill=mid)
        ld.rectangle([0, base, W, H], fill=(0, 0, 0, 0))
        lp = layer.load()
        for y in range(base - lit_rows, base):
            f = (y - (base - lit_rows)) / lit_rows * 1.5
            for x in range(W):
                if lp[x, y][3] and lp[x, y][:3] == rgb(mid) and f > threshold(x, y):
                    lp[x, y] = rgb(light) + (255,)
        self.im.paste(layer, mask=layer.split()[3])

    def hill(self, x0, x1, base, height, colour, seed, rough=1.5):
        r = random.Random(seed)
        a, b = r.random() * 6, r.random() * 6
        for x in range(max(0, x0), min(W, x1)):
            t = (x - x0) / (x1 - x0)
            h = height * math.sin(math.pi * t) ** 0.8 * (0.8 + 0.2 * math.sin(t * 9 + a)) + rough * math.sin(t * 23 + b)
            for y in range(base - max(0, round(h)), base + 1):
                self.put(x, y, colour)

    def palm(self, x, base, height, lean=0, trunk=("#C98B7A", "#8C5560"), leaf=("#1F6F5C", "#3FBF8F"), size=24, seed=0):
        r = random.Random(seed)
        for i in range(height + 1):
            t = i / height
            tx = round(x + lean * t * t)
            half = 1 if t < 0.55 else 0
            for dx in range(-half, half + 2):
                self.put(tx + dx, base - i, trunk[1] if dx == half + 1 or i % 5 == 0 else trunk[0])
        cx, cy = round(x + lean), base - height
        for a in (200, 172, 148, 122, 96, 70, 44, 18, -12, -34):
            ang = math.radians(a + r.uniform(-6, 6))
            length = size * r.uniform(0.85, 1.1)
            droop = 0.42 + 0.3 * abs(math.cos(ang)) + (0.25 if a < 0 or a > 180 else 0)
            steps = int(length * 2)
            prev = None
            for s in range(steps + 1):
                t = s / steps
                fx = cx + math.cos(ang) * length * t
                fy = cy - math.sin(ang) * length * t + droop * length * t * t
                hang = size * 0.3 * math.sin(math.pi * min(1, t * 1.05 + 0.08)) ** 0.7
                if s % 2:
                    hang -= 2
                for k in range(max(1, round(hang))):
                    self.put(round(fx), round(fy) + k, leaf[0])
                prev = (round(fx), round(fy))
                self.put(*prev, leaf[1])
        self.disc(cx, cy + 1, 2, trunk[1])

    def glitch(self, bands):
        """bands: [(y, height, shift, split)] rows slid sideways, with the colour channels pulled apart by split."""
        src = self.im.copy()
        for y, h, dx, split in bands:
            strip = ImageChops.offset(src.crop((0, y, W, y + h)), dx, 0)
            if split:
                r, g, b = strip.split()
                strip = Image.merge("RGB", (ImageChops.offset(r, split, 0), g, ImageChops.offset(b, -split, 0)))
            self.im.paste(strip, (0, y))
        self.px = self.im.load()
        self.d = ImageDraw.Draw(self.im)

    def save(self, name):
        self.im.save(RES / f"wall_{name}.png", optimize=True)
        if PREVIEW:
            Path(PREVIEW).mkdir(parents=True, exist_ok=True)
            self.im.resize((W * 6, H * 6), Image.NEAREST).crop((0, 0, 1440, 3200)).save(Path(PREVIEW) / f"{name}.png")
        print(f"wall_{name}")
