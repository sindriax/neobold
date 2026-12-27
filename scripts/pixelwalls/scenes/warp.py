"""Geometric: warped grids over fields of colour, torn by a few glitches. One function, several moods."""
import math

from pixlib import H, PAPER, W, Scene, threshold

GLITCH = [
    (150, 2, 9, 0), (214, 3, -14, 2), (286, 7, 16, 0), (306, 2, -26, 3), (338, 11, 8, 2), (384, 4, -34, 0),
    (402, 2, 12, 3), (436, 9, 22, 0), (462, 3, 44, 3), (478, 13, -12, 2), (508, 5, 28, 0), (522, 2, -18, 3),
]
TEARS = [(18, 296, 22, 3), (170, 392, 30, 2), (60, 468, 18, 4), (200, 512, 26, 3), (96, 348, 14, 2)]


def waves(x, y):
    bx, by = x - 150, y - 380
    pull = 26 * math.exp(-(bx * bx + by * by) / 9000)
    u = x + 13 * math.sin(y / 58 + 0.6) + 8 * math.sin((x + y) / 70) + bx / 40 * pull
    v = y + 12 * math.sin(x / 46 + 1.1) + 8 * math.sin((x - y) / 64) + by / 40 * pull
    return u, v


def twist(x, y):
    dx, dy = x - 104, y - 372
    a = 1.9 * math.exp(-(dx * dx + dy * dy) / 16000)
    u = 104 + dx * math.cos(a) - dy * math.sin(a) + 7 * math.sin(y / 74)
    v = 372 + dx * math.sin(a) + dy * math.cos(a) + 6 * math.sin(x / 52 + 2)
    return u, v


def ripple(x, y):
    dx, dy = x - 170, y - 410
    r = math.hypot(dx, dy) + 0.001
    push = 8 * math.sin(r / 13) * math.exp(-r / 260)
    u = x + dx / r * push + 9 * math.sin(y / 90 + 1)
    v = y + dy / r * push + 9 * math.sin(x / 66)
    return u, v


def lens(x, y):
    dx, dy = x - 120, y - 350
    r = math.hypot(dx, dy)
    k = 1 - 0.55 * math.exp(-(r / 120) ** 2)
    return 120 + dx * k + 6 * math.sin(y / 48), 350 + dy * k + 6 * math.sin(x / 40 + 1)


def warpwall(name, seed, stops, line, warp, cells, tilt=0.0, pitch=17, line_stops=None, tears=("#FF4D9A", "#35D0E0", PAPER, "#6B4FD8")):
    """tilt > 0 pushes the first colours to the top of the screen; line_stops colours the grid by its own field."""
    s = Scene(seed)
    ph = [s.rnd.uniform(0, 6) for _ in range(4)]

    def field(x, y, shift=0.0):
        v = math.sin(x / 61 + 1.3 * math.sin(y / 97) + ph[0] + shift) + math.sin(y / 83 + 1.7 * math.sin(x / 71) + ph[1]) \
            + math.sin((x + y) / 113 + ph[2] + shift)
        v = v / 3 * 0.5 + 0.5
        return min(1, max(0, v * (1 - tilt) + (y / H) * tilt))

    def cell(x, y):
        u, v = warp(x, y)
        return math.floor(u / pitch), math.floor(v / pitch)

    def pick(palette, f, x, y):
        f *= len(palette) - 1
        i = min(len(palette) - 2, int(f))
        frac = min(1, max(0, (f - i - 0.2) / 0.6))
        return palette[i + 1] if frac > threshold(x, y) else palette[i]

    lines = set()
    for y in range(H):
        for x in range(W):
            s.put(x, y, pick(stops, field(x, y), x, y))
            a = cell(x, y)
            if a[0] != cell(x - 1, y)[0] or a[1] != cell(x, y - 1)[1]:
                lines.add((x, y))
    for cx, cy, c in cells:
        target = cell(cx, cy)
        for y in range(cy - 26, cy + 26):
            for x in range(cx - 26, cx + 26):
                if cell(x, y) == target:
                    s.put(x, y, c)
    for x, y in lines:
        s.put(x, y, pick(line_stops, field(x, y, 2.4), x, y) if line_stops else line)

    s.glitch(GLITCH)
    for x0, y0, w, h in TEARS:
        for i in range(h):
            s.line(x0 + i * 2, y0 + i, x0 + w, y0 + i, tears[i % len(tears)])
    s.save(name)


CELLS = [(46, 330), (188, 300), (120, 452), (30, 480), (206, 420), (84, 250)]

warpwall(
    "warp", 51,
    ["#A996EE", "#C9A8F2", "#F2A8DC", "#FFB3C4", "#FFC9A8", "#FFE3A6", "#C4EFC8", "#9EDDF0", "#A9B8F5", "#C9A8F2"],
    "#6B4FD8", waves, list(zip(*zip(*CELLS), [PAPER, "#FF6FA8", "#6B4FD8", "#5FE0C0", PAPER, "#FFD23F"])),
)
warpwall(
    "warp_dark", 51,
    ["#150F3C", "#1F1458", "#341A7A", "#5A2092", "#8A2C98", "#4A26A0", "#22308C", "#1A5A88", "#1E1C70", "#2A1766"],
    "#A58CF2", waves, list(zip(*zip(*CELLS), [PAPER, "#FF6FA8", "#B7A6EF", "#5FE0C0", "#FFD23F", "#FF9E5E"])),
)
warpwall(
    "warp_neon", 8,
    ["#0C0920", "#110C2C", "#17103A", "#120D30", "#0E0A26"],
    None, twist, [(60, 300, "#2A1F66"), (170, 440, "#33277A"), (120, 380, PAPER), (200, 330, "#FF6FA8"), (36, 470, "#5FE0C0")],
    line_stops=["#FF6FA8", "#FF9E7A", "#FFD86B", "#7FE8C0", "#6FC8F5", "#A98BEF", "#FF6FA8", "#FFD86B"],
    tears=("#FF4D9A", "#35D0E0", PAPER, "#FFD23F"),
)
warpwall(
    "warp_dusk", 19,
    ["#1B1250", "#2A1766", "#45208A", "#74289A", "#B03A9A", "#E8588C", "#FF8A76", "#FFBE7A"],
    "#FFD9E6", ripple, [(170, 410, PAPER), (60, 330, "#FFD23F"), (206, 300, "#5FE0C0"), (96, 486, "#2A1766"), (30, 400, "#FF6FA8")],
    tilt=0.62,
)
warpwall(
    "warp_deep", 33,
    ["#0E1238", "#131A50", "#182868", "#1C3C84", "#1E5A96", "#22809E", "#2A5AA0", "#3A3A9C", "#2A2478"],
    "#8FE0E0", lens, [(120, 350, PAPER), (64, 300, "#FF6FA8"), (190, 420, "#FFD23F"), (40, 460, "#B7A6EF"), (176, 270, "#5FE0C0")],
    tilt=0.3, pitch=15, tears=("#FF4D9A", "#FFD23F", PAPER, "#B7A6EF"),
)
