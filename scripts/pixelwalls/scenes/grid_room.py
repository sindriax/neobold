"""Geometric: a grid tunnel in deep purple that opens onto a sunset."""
from pixlib import H, PAPER, W, Scene

s = Scene(63)
VX, VY, K = 120, 400, 68 / 240
RINGS = 8
s.rect(0, 0, W, H, fill="#110B28")


def at(k, x, y):
    return round(VX + (x - VX) * k), round(VY + (y - VY) * k)


SHADES = ["#33277A", "#3F2F92", "#4E3AAC", "#6148C4", "#7A5CD8", "#9A72E0", "#C482DC", "#F08FC8", "#FF9EC0"]
ks = [K ** (i / RINGS) for i in range(RINGS + 1)]
# glow spilling out of the opening
x0, y0 = at(K, 0, 0)
x1, y1 = at(K, W, H)
for r, c, st in ((90, "#1B1240", 0.9), (62, "#2A1858", 0.85), (40, "#45207A", 0.8)):
    s.glow(VX, (y0 + y1) // 2, r, c, st, squash=1.7)

# lines running into the distance, then the rings
edge = [(x, 0) for x in range(0, W + 1, 30)] + [(x, H) for x in range(0, W + 1, 30)]
edge += [(0, round(H * i / 16)) for i in range(1, 16)] + [(W, round(H * i / 16)) for i in range(1, 16)]
for ex, ey in edge:
    for i in range(RINGS):
        a, b = at(ks[i], ex, ey), at(ks[i + 1], ex, ey)
        s.line(a[0], a[1], b[0], b[1], SHADES[i])
for i, k in enumerate(ks):
    a, b = at(k, 0, 0), at(k, W, H)
    s.d.rectangle([a[0], a[1], b[0], b[1]], outline=SHADES[i])

# the opening
HOR = y0 + 96
s.bands(y0 + 1, HOR, [(y0 + 1, "#3A2180"), (y0 + 26, "#7A2F9A"), (y0 + 50, "#D0509A"), (y0 + 70, "#FF8A7A"), (HOR, "#FFD08A")],
        x0=x0 + 1, x1=x1, soft=0.7)
SR = 20
for y in range(HOR - SR, HOR):
    half = (SR ** 2 - (HOR - y) ** 2) ** 0.5
    c = "#FFF6C4" if y < HOR - 12 else "#FFE48A" if y < HOR - 5 else "#FFC56B"
    s.line(round(VX - half), y, round(VX + half), y, c)
for dy, a, b in ((-9, -24, 4), (-15, 2, 26)):
    s.line(VX + a, HOR + dy, VX + b, HOR + dy, "#D0509A")
s.bands(HOR, y1, [(HOR, "#6A2A9C"), (HOR + 14, "#431A78"), (y1, "#2A1458")], x0=x0 + 1, x1=x1, soft=0.8)
s.line(x0 + 1, HOR, x1 - 1, HOR, "#FFB07A")
for y in range(HOR + 1, y1):
    for _ in range(2):
        cx = VX + s.rnd.gauss(0, 4 + (y - HOR) * 0.25)
        n = s.rnd.randint(1, 5)
        s.line(max(x0 + 1, int(cx - n / 2)), y, min(x1 - 1, int(cx + n / 2)), y,
               s.rnd.choice(["#FFE48A", "#FFC56B", "#FF8A7A"]) if (y - HOR) % 2 else "#FFF6C4")
s.d.rectangle([x0, y0, x1, y1], outline=PAPER)
s.d.rectangle([x0 - 1, y0 - 1, x1 + 1, y1 + 1], outline="#FF9EC0")

# a few stars in the ceiling squares
for _ in range(26):
    x, y = s.rnd.randrange(W), s.rnd.randrange(0, 250)
    if s.get(x, y) == (17, 11, 40):
        s.put(x, y, s.rnd.choice(["#4E3AAC", "#7A5CD8", "#B7A6EF"]))

s.glitch([
    (96, 2, 8, 2), (210, 3, -10, 3), (300, 5, 12, 3), (322, 2, -22, 0), (356, 7, -7, 4), (378, 2, 30, 3),
    (412, 4, 9, 0), (430, 2, -26, 4), (468, 6, 16, 3), (498, 2, -14, 0), (514, 4, 22, 3),
])
for x0_, y0_, w, h in [(26, 318, 30, 2), (170, 350, 40, 3), (40, 444, 24, 2), (160, 486, 50, 3)]:
    for i in range(h):
        s.line(x0_ + i * 3, y0_ + i, x0_ + w, y0_ + i, ["#FF4D9A", "#35D0E0", PAPER][i % 3])

s.save("grid_room")
