"""Shared pieces for the noir set: pure black, a ladder of greys, and one neon accent per scene."""
from pixlib import H, W, Scene, rgb

G = ["#000000", "#0B0B0E", "#141419", "#1E1E25", "#2C2C35", "#42424D", "#62626E", "#8C8C98", "#BDBDC8", "#F4F4F8"]
SUNSET = ["#FF4D9A", "#FF7A6A", "#FFB04A", "#FFE24A"]
AURORA = ["#35E0D0", "#5FE0A0", "#B8F06A"]
VIOLET = ["#5FD8F0", "#8FA8FF", "#C58CFF", "#FF7AD0"]
KANA = {
    "ra": ["#####..", ".......", "######.", ".....#.", "....#..", "...#...", ".##...."],
    "long": [".......", ".......", ".......", "#######", ".......", ".......", "......."],
    "me": ["......#", ".....#.", ".#..#..", "..##...", "..#.#..", ".#.....", "#......"],
    "n": ["##.....", "..#...#", "......#", ".....#.", "....#..", "..##...", "##....."],
}


def ramp(colours, t):
    t = min(1, max(0, t)) * (len(colours) - 1)
    i = min(len(colours) - 2, int(t))
    a, b = rgb(colours[i]), rgb(colours[i + 1])
    f = t - i
    return tuple(round(a[k] + (b[k] - a[k]) * f) for k in range(3))


def dim(colour, k):
    c = rgb(colour) if isinstance(colour, str) else colour
    return tuple(round(v * k) for v in c)


def noir(seed, stars=110, star_floor=430):
    s = Scene(seed)
    s.rect(0, 0, W, H, fill=G[0])
    for _ in range(stars):
        s.put(s.rnd.randrange(W), s.rnd.randrange(star_floor), s.rnd.choice([G[3], G[3], G[4], G[4], G[5], G[6]]))
    for _ in range(7):
        s.put(s.rnd.randrange(W), s.rnd.randrange(star_floor - 80), G[8])
    return s


def pool(s, cx, cy, rx, squash, levels, only=None):
    """Light on the ground: nested dithered ellipses, [(scale, grey index, strength)]."""
    for scale, g, strength in levels:
        s.glow(cx, cy, rx * scale, G[g], strength, squash=squash, only=only)


CANDY = ["#FF5FA8", "#FF8AD0", "#C58CFF"]


def fade_out(s, y0, y1, x0=0, x1=W):
    """Dissolve whatever is drawn below y0 into black, so the bottom of the screen stays empty."""
    from pixlib import threshold
    for y in range(y0, H):
        f = (y - y0) / (y1 - y0)
        for x in range(x0, x1):
            if f >= 1 or f > threshold(x, y):
                s.put(x, y, G[0])
