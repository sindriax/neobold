"""Night: a corner shop glowing on a dark street."""
from pixlib import CAT_SMALL, H, INK, PAPER, W, Scene

s = Scene(11)
NIGHT = "#0D0A26"

s.bands(0, 440, [
    (0, "#0C0924"), (80, "#110D31"), (160, "#171141"), (240, "#1E1654"),
    (310, "#271C68"), (370, "#32247F"), (420, "#3F2D98"),
], soft=0.6)
s.stars(120, 340, ["#5B4AA8", "#8E7BE0", "#B7A6EF", PAPER], power=1.2)
for x, y in [(30, 40), (96, 22), (64, 140), (140, 70), (206, 196), (24, 236), (120, 180), (176, 30)]:
    s.twinkle(x, y, tip="#6B5AC0")

s.glow(184, 96, 46, "#1E1756", 0.9)
s.glow(184, 96, 28, "#2C2370", 0.9)
s.disc(184, 96, 15, "#FFF6D6")
for cx, cy, r in [(179, 91, 3), (189, 100, 4), (186, 88, 1), (177, 102, 2)]:
    s.disc(cx, cy, r, "#EBDDB4")
s.streak(150, 108, 60, "#1B144C", "#3A2C8A")
s.streak(20, 196, 70, "#1B144C", "#2E2377")
s.streak(120, 268, 80, "#221960", "#3A2C8A")

# ---------- buildings behind ----------
def block(x0, x1, top, wall, lit, pitch=(6, 7), chance=0.22, size=(3, 4)):
    s.rect(x0, top, x1, 470, fill=wall)
    for y in range(top + 5, 400, pitch[1]):
        for x in range(x0 + 3, x1 - size[0], pitch[0]):
            if s.rnd.random() < chance:
                s.rect(x, y, x + size[0] - 1, y + size[1] - 1, fill=s.rnd.choice(lit))


WARM = ["#FFE08A", "#FFE08A", "#FFC978", "#FF8FB8", "#9EE6C8"]
for x0, x1, top in [(-4, 30, 362), (30, 66, 384), (66, 96, 350), (96, 140, 376), (140, 170, 344), (170, 206, 380), (206, 244, 358)]:
    block(x0, x1, top, "#221960", ["#6B5AC0", "#8E7BE0", "#FFE08A"], chance=0.14, size=(2, 2), pitch=(5, 6))
s.rect(76, 342, 86, 350, fill="#221960")
s.line(152, 330, 152, 344, "#221960")
s.put(152, 329, "#FF4D6D")
block(-4, 44, 318, "#150F3D", WARM, pitch=(9, 10), chance=0.3, size=(5, 5))
for y in range(326, 400, 10):
    s.line(-4, y + 6, 44, y + 6, "#1E1654")
s.rect(8, 306, 22, 318, fill="#150F3D")
s.rect(6, 304, 24, 306, fill="#150F3D")
block(198, 244, 336, "#150F3D", WARM, pitch=(8, 9), chance=0.28, size=(4, 5))
s.line(214, 322, 214, 336, "#150F3D")
s.line(210, 325, 218, 325, "#150F3D")
s.line(211, 329, 217, 329, "#150F3D")

# ---------- shop ----------
X0, X1, ROOF, GLASS, FLOOR = 46, 210, 398, 416, 464
s.glow((X0 + X1) // 2, 420, 120, "#2B2070", 0.75, squash=0.42, only=lambda x, y: y < ROOF)
s.rect(64, 388, 84, 397, fill="#1A1447", outline=NIGHT)
s.line(67, 391, 81, 391, NIGHT)
s.line(67, 394, 81, 394, NIGHT)
s.rect(160, 392, 170, 397, fill="#1A1447", outline=NIGHT)
s.rect(X0 - 2, ROOF - 2, X1 + 2, ROOF, fill=INK)
s.rect(X0, ROOF + 1, X1, GLASS - 1, fill=PAPER)
s.rect(X0, ROOF + 1, X1, ROOF + 3, fill="#FF8FB8")
s.rect(X0, GLASS - 4, X1, GLASS - 2, fill="#57C9B0")
s.line(X0, GLASS - 1, X1, GLASS - 1, INK)

KANA = {
    "ko": ["######.", ".....#.", ".....#.", ".....#.", ".....#.", "######.", "......."],
    "n": ["##.....", "..#...#", "......#", ".....#.", "....#..", "..##...", "##....."],
    "bi": ["#....#.#", "#..##...", "###.....", "#.......", "#.......", "#.......", ".#####.."],
    "ni": [".......", ".#####.", ".......", ".......", ".......", "#######", "......."],
}
tx = 62
for key in ("ko", "n", "bi", "ni"):
    s.sprite(KANA[key], tx, ROOF + 5, {"#": "#E0457B"})
    tx += 10
DIGITS = {
    "2": ["###", "..#", "###", "#..", "###"],
    "4": ["#.#", "#.#", "###", "..#", "..#"],
    "h": ["#..", "#..", "###", "#.#", "#.#"],
}
s.rect(172, ROOF + 5, 192, ROOF + 12, fill="#6B4FD8")
for i, ch in enumerate("24h"):
    s.sprite(DIGITS[ch], 176 + i * 5, ROOF + 6, {"#": PAPER})

s.bands(GLASS, FLOOR, [(GLASS, "#FFFBE6"), (GLASS + 12, "#FFF3C4"), (FLOOR - 12, "#FFE9A6"), (FLOOR, "#FFD98A")], x0=X0, x1=X1 + 1)
for x in range(X0 + 6, X1 - 6, 14):
    s.line(x, GLASS + 1, x + 7, GLASS + 1, PAPER)
BAYS = [X0, 78, 112, 146, 178, X1]

PRODUCTS = ["#FF6B8B", "#35AFA2", "#FFD23F", "#6B4FD8", "#FF9E5E", "#8FB8FF", "#FF8FB8", "#57C9B0"]


def shelf(x0, x1, y, tall=3):
    for x in range(x0, x1 - 1, 3):
        s.rect(x, y - tall, x + 1, y - 1, fill=s.rnd.choice(PRODUCTS))
    s.line(x0 - 1, y, x1, y, "#C9A66B")


# till and clerk
for y in (GLASS + 9, GLASS + 15):
    shelf(X0 + 3, 76, y, 3)
s.rect(58, GLASS + 19, 63, GLASS + 23, fill="#F6C7A8")
s.rect(57, GLASS + 17, 64, GLASS + 19, fill="#FF8FB8")
s.rect(56, GLASS + 24, 65, GLASS + 31, fill="#57C9B0")
s.rect(60, GLASS + 24, 61, GLASS + 27, fill=PAPER)
s.rect(X0 + 1, GLASS + 30, 77, GLASS + 33, fill="#D9A08A")
s.rect(X0 + 1, GLASS + 34, 77, FLOOR - 1, fill="#A8697A")
s.rect(68, GLASS + 24, 74, GLASS + 29, fill="#4A3A78")
s.rect(69, GLASS + 25, 73, GLASS + 26, fill="#9EE6C8")
# aisles
for y in range(GLASS + 12, FLOOR - 4, 9):
    shelf(82, 110, y, 5)
# fridges at the back, magazines by the window
for x0 in (149, 164, 181, 196):
    s.rect(x0, GLASS + 4, x0 + 12, GLASS + 30, fill="#D6F1FF", outline="#8FB8D8")
    for y in range(GLASS + 10, GLASS + 30, 6):
        for x in range(x0 + 2, x0 + 11, 3):
            s.rect(x, y - 3, x + 1, y - 1, fill=s.rnd.choice(PRODUCTS))
        s.line(x0 + 1, y, x0 + 11, y, "#8FB8D8")
for x in range(150, 208, 7):
    c = s.rnd.choice(PRODUCTS)
    s.rect(x, GLASS + 35, x + 4, GLASS + 41, fill=c)
    s.line(x + 1, GLASS + 37, x + 3, GLASS + 37, PAPER)
s.rect(148, GLASS + 42, X1 - 1, FLOOR - 1, fill="#B58BD6")
# door
s.rect(114, GLASS + 6, 144, FLOOR - 1, outline=INK)
s.line(129, GLASS + 6, 129, FLOOR - 1, INK)
s.rect(124, GLASS + 24, 126, GLASS + 30, fill="#6B4FD8")
s.rect(132, GLASS + 24, 134, GLASS + 30, fill="#6B4FD8")
s.rect(114, GLASS + 1, 144, GLASS + 5, fill="#FFE08A", outline=INK)
# posters
s.rect(84, GLASS + 30, 94, GLASS + 43, fill="#FF8FB8", outline=INK)
s.line(86, GLASS + 33, 92, GLASS + 33, PAPER)
s.line(86, GLASS + 36, 90, GLASS + 36, PAPER)
s.rect(86, GLASS + 38, 92, GLASS + 41, fill="#FFD23F")
s.rect(186, GLASS + 16, 198, GLASS + 30, fill="#9EE6C8", outline=INK)
s.disc(192, GLASS + 22, 3, "#FF6B8B")
s.line(188, GLASS + 28, 196, GLASS + 28, INK)
for x in BAYS:
    s.rect(x - 1, GLASS, x, FLOOR, fill=INK)
s.rect(X0 - 1, FLOOR - 4, 113, FLOOR, fill="#4A3A78")
s.rect(145, FLOOR - 4, X1, FLOOR, fill="#4A3A78")
for x in BAYS:
    s.rect(x - 1, FLOOR - 4, x, FLOOR, fill=INK)

# ---------- pavement and car park ----------
s.bands(FLOOR + 1, FLOOR + 11, [(FLOOR + 1, "#8672BE"), (FLOOR + 11, "#5E4E96")], soft=1)
s.rect(0, FLOOR + 1, X0 - 2, FLOOR + 10, fill="#3B2D6B")
s.rect(X1 + 2, FLOOR + 1, W, FLOOR + 10, fill="#3B2D6B")
s.dither(X1 + 2, FLOOR + 1, X1 + 16, FLOOR + 10, "#5E4E96", lambda x, y: 1 - (x - X1) / 16)
s.dither(X0 - 16, FLOOR + 1, X0 - 2, FLOOR + 10, "#5E4E96", lambda x, y: 1 - (X0 - x) / 16)
s.rect(116, FLOOR + 1, 142, FLOOR + 5, fill="#6B4FD8", outline="#4A3A78")
s.line(0, FLOOR + 11, W, FLOOR + 11, "#1B1440")
s.bands(FLOOR + 12, H, [(FLOOR + 12, "#2B2156"), (FLOOR + 34, "#211A48"), (H - 10, "#171238")], soft=0.6)


def spill(x, y):
    cx = (X0 + X1) / 2
    depth = (y - FLOOR - 12) / (H - FLOOR - 12)
    half = (X1 - X0) / 2 + depth * 34
    edge = max(0, 1 - abs(x - cx) / half)
    return min(1, edge * 2.2) * (1 - depth) ** 1.3 * 0.95


s.dither(0, FLOOR + 12, W - 1, H - 1, "#4A3C8A", spill)
s.dither(0, FLOOR + 12, W - 1, FLOOR + 30, "#7A68BE", lambda x, y: spill(x, y) * 0.75 * (1 - (y - FLOOR - 12) / 18))
for i, x in enumerate((70, 104, 152, 186)):
    lean = (x - 128) * 0.35
    for y in range(FLOOR + 14, H - 6):
        t = (y - FLOOR - 14) / (H - FLOOR - 20)
        s.put(round(x + lean * t), y, "#B7A6EF" if t < 0.6 else "#6B5AC0")
for x in (82, 120, 164):
    s.rect(x, FLOOR + 15, x + 12, FLOOR + 16, fill="#E3DAFB")
    s.line(x, FLOOR + 17, x + 12, FLOOR + 17, "#1B1440")

# ---------- outside the shop ----------
def vending(x, y, body, header):
    s.glow(x + 9, y + 42, 22, "#4A3C8A", 0.9, squash=0.4, only=lambda xx, yy: yy > y + 40)
    s.rect(x, y, x + 18, y + 39, fill=body, outline=INK)
    s.rect(x + 1, y + 1, x + 17, y + 4, fill=header)
    s.rect(x + 2, y + 6, x + 16, y + 22, fill="#FFF3C4", outline=INK)
    for row in range(3):
        for i in range(4):
            s.rect(x + 4 + i * 3, y + 8 + row * 5, x + 5 + i * 3, y + 10 + row * 5, fill=PRODUCTS[(i + row * 3) % len(PRODUCTS)])
        s.line(x + 3, y + 11 + row * 5, x + 15, y + 11 + row * 5, "#E0C98A")
    s.rect(x + 3, y + 31, x + 12, y + 35, fill=INK)
    s.rect(x + 14, y + 26, x + 15, y + 28, fill=INK)


vending(4, FLOOR - 39, PAPER, "#FF8FB8")
vending(24, FLOOR - 39, "#BFE9FF", "#6B4FD8")
s.sprite(CAT_SMALL, 28, FLOOR - 48, {"#": "#E3DAFB"})
s.put(30, FLOOR - 45, INK)
s.put(32, FLOOR - 45, INK)
s.put(31, FLOOR - 44, "#FF8FB8")

# bins
for x, lid in ((88, "#FF8FB8"), (98, "#57C9B0")):
    s.rect(x, FLOOR - 8, x + 7, FLOOR + 3, fill="#2B2156", outline=INK)
    s.rect(x, FLOOR - 9, x + 7, FLOOR - 8, fill=lid)
    s.line(x + 2, FLOOR - 5, x + 5, FLOOR - 5, INK)

# bicycle
bx, by = 160, FLOOR - 6
s.d.ellipse([bx, by + 4, bx + 8, by + 12], outline=INK)
s.d.ellipse([bx + 13, by + 4, bx + 21, by + 12], outline=INK)
for a, b in [((4, 8), (7, 2)), ((7, 2), (15, 2)), ((15, 2), (10, 8)), ((4, 8), (10, 8)), ((7, 0), (10, 8)),
             ((15, 2), (17, 8)), ((15, -1), (15, 2)), ((13, -1), (16, -1)), ((5, 0), (9, 0))]:
    s.line(bx + a[0], by + a[1], bx + b[0], by + b[1], INK)
s.rect(bx + 17, by - 2, bx + 22, by + 2, outline=INK)

# pole, lamp and wires
PX = 226
s.rect(PX, 322, PX + 2, FLOOR + 10, fill=NIGHT)
for y in range(400, FLOOR + 10):
    s.put(PX, y, "#5E4E96")
s.rect(PX - 12, 330, PX + 14, 331, fill=NIGHT)
s.rect(PX - 8, 342, PX + 10, 343, fill=NIGHT)
for x in (PX - 11, PX - 5, PX + 7, PX + 12):
    s.rect(x, 327, x + 1, 329, fill=NIGHT)
s.rect(PX + 4, 350, PX + 12, 364, fill="#150F3D", outline=NIGHT)
s.wire(PX - 11, 327, -4, 286, 15, NIGHT)
s.wire(PX - 5, 327, -4, 296, 16, NIGHT)
s.wire(PX - 8, 342, -4, 316, 14, NIGHT)
s.wire(PX + 12, 327, W + 4, 320, 2, NIGHT)
s.line(PX - 16, 380, PX, 380, NIGHT)
s.rect(PX - 21, 381, PX - 14, 382, fill=NIGHT)
s.line(PX - 20, 383, PX - 15, 383, "#FFF8D0")
s.glow(PX - 17, 384, 12, "#4A38A8", 0.5, only=lambda x, y: y > 383 and y < ROOF - 2, power=2)

s.save("night_shop")
