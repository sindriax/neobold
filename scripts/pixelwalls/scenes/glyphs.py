"""Geometric: columns of invented glyphs falling in the dark, torn by a few glitches."""
from pixlib import H, PAPER, W, Scene

s = Scene(77)
CELL = 12
s.bands(0, H, [(0, "#0F0A26"), (200, "#140E32"), (400, "#1B1244"), (H, "#221658")], soft=0.7)

STROKES = {
    "top": [(x, 0) for x in range(7)], "bottom": [(x, 6) for x in range(7)],
    "left": [(0, y) for y in range(7)], "right": [(6, y) for y in range(7)],
    "mid": [(x, 3) for x in range(7)], "stem": [(3, y) for y in range(7)],
    "slash": [(6 - i, i) for i in range(7)], "back": [(i, i) for i in range(7)],
    "dot": [(3, 3), (2, 3), (4, 3), (3, 2), (3, 4)], "eyes": [(1, 1), (5, 1), (1, 5), (5, 5)],
    "box": [(x, y) for x in range(2, 5) for y in range(2, 5) if x in (2, 4) or y in (2, 4)],
    "half": [(x, 3) for x in range(4)], "drop": [(3, y) for y in range(3, 7)],
    "hat": [(3, 0), (2, 1), (4, 1), (1, 2), (5, 2)], "cup": [(1, 4), (5, 4), (2, 5), (4, 5), (3, 6)],
}
NAMES = list(STROKES)


def glyph():
    pixels = set()
    for name in s.rnd.sample(NAMES, s.rnd.choice([2, 2, 3])):
        pixels.update(STROKES[name])
    return pixels


def draw(pixels, x, y, colour, scale=1):
    for gx, gy in pixels:
        s.rect(x + gx * scale, y + gy * scale, x + gx * scale + scale - 1, y + gy * scale + scale - 1, fill=colour)


TAIL = ["#2A1F66", "#33277A", "#4A38A8", "#6B4FD8", "#8E78E6", "#B7A6EF"]
ACCENT = ["#FF6FA8", "#5FE0C0", "#FFD23F", "#FF9E5E"]
for col in range(W // CELL):
    x = col * CELL + 2
    row = s.rnd.randint(-10, 6)
    while row < H // CELL + 2:
        run = s.rnd.randint(4, 14)
        for i in range(run):
            y = (row + i) * CELL + 2
            if not 0 <= y < H:
                continue
            fade = i / (run - 1)
            calm = 0.45 + 0.55 * min(1, y / 330)
            level = int(fade * (len(TAIL) - 1) * calm)
            colour = TAIL[level]
            if i == run - 1:
                colour = PAPER if y > 200 else "#B7A6EF"
            elif s.rnd.random() < 0.04 and y > 160:
                colour = s.rnd.choice(ACCENT)
            draw(glyph(), x, y, colour)
        row += run + s.rnd.randint(2, 9)

s.glitch([
    (118, 2, 10, 2), (236, 3, -8, 0), (330, 5, 14, 3), (347, 2, -30, 0), (362, 9, -9, 2), (384, 3, 36, 4),
    (396, 6, 7, 0), (414, 2, -44, 3), (440, 4, 18, 2), (470, 2, -12, 0), (492, 6, 24, 3), (516, 3, -20, 2),
])
for x0, y0, w, h in [(40, 342, 30, 3), (176, 372, 44, 2), (20, 428, 26, 4), (150, 452, 60, 2), (96, 500, 40, 3)]:
    for i in range(h):
        s.line(x0 + i * 3, y0 + i, x0 + w, y0 + i, ["#FF4D9A", "#35D0E0", PAPER, "#FFD23F"][i % 4])
for y in range(0, H, 3):
    for x in range(W):
        r, g, b = s.get(x, y)
        if r + g + b < 200:
            s.put(x, y, (max(0, r - 5), max(0, g - 4), max(0, b - 8)))

s.save("glyphs")
