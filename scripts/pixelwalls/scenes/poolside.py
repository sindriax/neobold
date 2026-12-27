"""City pop: a pool, palms and a cloudless sky, after the 80s poolside paintings."""
import math

from pixlib import CAT_SMALL, H, INK, PAPER, W, Scene

s = Scene(5)
HZ, DECK = 388, 404
SHADE, DEEP = "#AEBBF2", "#7F92E0"

s.bands(0, HZ, [
    (0, "#12329C"), (70, "#1742B4"), (140, "#1D56CC"), (205, "#2A6EDD"),
    (260, "#408AE8"), (305, "#5FA6F0"), (345, "#86C2F5"), (372, "#B2DCF8"), (HZ, "#D4EEFB"),
], soft=0.62)

# one small cloud, far towers, the sea
s.cumulus([(98, 372, 10), (112, 366, 13), (128, 372, 10), (140, 378, 7), (88, 379, 6)], HZ - 2, "#DCEBFA", PAPER, "#C2DAF5", 5)
x = 6
for w, h in [(7, 12), (5, 22), (8, 16), (4, 30), (9, 10), (6, 19), (7, 8), (5, 14)]:
    s.rect(x, HZ - h, x + w, HZ, fill="#9CCBF2")
    s.line(x, HZ - h, x, HZ, "#C9E6FA")
    x += w + 1
s.bands(HZ, DECK, [(HZ, "#2463CC"), (DECK, "#1747B0")], soft=1)
s.line(0, HZ, W, HZ, "#7FBDF2")
for _ in range(16):
    xx, yy = s.rnd.randrange(W), s.rnd.randrange(HZ + 3, DECK - 1)
    s.line(xx, yy, xx + s.rnd.randint(2, 5), yy, "#4F8FE0")

# deck
s.rect(0, DECK, W, H, fill=PAPER)
s.rect(0, DECK - 4, W, DECK, fill=PAPER)
s.line(0, DECK + 1, W, DECK + 1, SHADE)
s.line(0, DECK - 4, W, DECK - 4, "#F3EEE4")

# palms behind the house
s.palm(150, DECK - 2, 118, lean=-9, size=25, seed=2)
s.palm(228, DECK - 2, 172, lean=-14, size=31, seed=4)

# ---------- house ----------
s.rect(196, 322, W, 356, fill=PAPER)
s.rect(188, 318, W, 322, fill=PAPER)
s.line(188, 323, W, 323, SHADE)
s.rect(196, 324, W, 327, fill=SHADE)
s.rect(204, 332, 236, 350, fill="#3B7FE0")
s.bands(332, 351, [(332, "#2A6EDD"), (350, "#86C2F5")], x0=204, x1=237, soft=1)
for xx in (214, 225):
    s.line(xx, 332, xx, 350, PAPER)
s.rect(168, 360, W, DECK, fill=PAPER)
s.rect(158, 355, W, 360, fill=PAPER)
s.line(158, 361, W, 361, DEEP)
s.rect(168, 362, W, 367, fill=SHADE)
s.rect(168, 362, 172, DECK, fill=SHADE)
s.bands(371, 401, [(371, "#1D56CC"), (384, "#408AE8"), (400, "#B2DCF8")], x0=178, x1=219, soft=0.8)
for xx in (178, 191, 205, 218):
    s.line(xx, 371, xx, 400, PAPER)
s.line(178, 371, 218, 371, PAPER)
for xx, yy in [(183, 392), (185, 388), (187, 391), (196, 394), (199, 390)]:
    s.line(xx, yy, xx, 400, "#1F6F5C")
s.rect(226, 374, 236, DECK - 1, fill="#FF9E5E")
s.rect(226, 374, 236, 376, fill="#D97A45")
s.put(228, 390, PAPER)
s.poly([(168, DECK + 1), (W, DECK + 1), (W, DECK + 9), (184, DECK + 9)], fill=SHADE)

# front palm
s.rect(18, DECK + 2, 36, DECK + 6, fill="#F3EEE4")
s.palm(26, DECK + 3, 150, lean=11, size=31, seed=8)

# ---------- pool ----------
VX, FAR, HALF = 120, 436, 42


def edge(y, side, inset=0.0):
    k = (y - HZ) / (FAR - HZ)
    return VX + side * (HALF - inset) * k


def in_pool(x, y, inset=0.0):
    return y >= FAR + inset * 0.6 and edge(y, -1, inset) <= x <= edge(y, 1, inset)


for y in range(FAR - 6, H):
    for x in range(W):
        if in_pool(x, y + 5, -9):
            s.put(x, y, SHADE)
for y in range(FAR - 6, H):
    for x in range(W):
        if in_pool(x, y + 4, -8):
            s.put(x, y, PAPER)
# shadow line under the coping on the deck side is skipped; inner walls then water
for y in range(FAR, H):
    for x in range(W):
        if in_pool(x, y):
            s.put(x, y, "#1C8FC4")
WATER = [(FAR + 5, "#6FE6DE"), (FAR + 30, "#3FD2D8"), (FAR + 62, "#22B8D6"), (H, "#1AA0CC")]
s.bands(FAR + 5, H, WATER, soft=0.6, inside=lambda x, y: in_pool(x, y, 5))
for y in range(FAR + 5, FAR + 8):
    for x in range(W):
        if in_pool(x, y, 5):
            s.put(x, y, "#2FA6CE")
for _ in range(70):
    y = FAR + 9 + int(s.rnd.random() ** 0.8 * (H - FAR - 10))
    depth = (y - FAR) / (H - FAR)
    length = int(3 + depth * 11 + s.rnd.random() * 4)
    x = int(s.rnd.uniform(edge(y, -1, 6), edge(y, 1, 6) - length))
    c = PAPER if s.rnd.random() < 0.6 else "#B4F5EE"
    for i in range(length):
        yy = y + (1 if i < 2 or i > length - 3 else 0)
        if in_pool(x + i, yy, 6):
            s.put(x + i, yy, c)

# float ring and its shadow
FX, FY = 146, 486
s.d.ellipse([FX - 12, FY - 3, FX + 14, FY + 9], fill="#1787B8")
s.d.ellipse([FX - 13, FY - 6, FX + 13, FY + 5], fill="#FF8FB8")
for a in range(0, 360, 60):
    cx, cy = FX + math.cos(math.radians(a)) * 9, FY - 0.5 + math.sin(math.radians(a)) * 4
    s.rect(round(cx) - 1, round(cy) - 1, round(cx) + 1, round(cy) + 1, fill=PAPER)
s.d.ellipse([FX - 6, FY - 3, FX + 6, FY + 2], fill="#22B8D6")
s.d.arc([FX - 13, FY - 6, FX + 13, FY + 5], 20, 160, fill="#E0679A")

# ladder
for dx, dy in ((0, 0), (8, 9)):
    px_, dk, top = 193 + dx, 203 + dx, 452 + dy
    s.d.arc([px_, top, dk, top + 10], 180, 360, fill="#DDE8F5")
    s.line(px_, top + 5, px_, top + 14, "#DDE8F5")
    s.line(px_, top + 15, px_, top + 22, "#8FE0E6")
    s.line(dk, top + 5, dk, top + 12, "#DDE8F5")
    s.line(dk + 1, top + 6, dk + 1, top + 12, "#8FA6C8")
    s.line(dk - 1, top + 13, dk + 4, top + 13, SHADE)

# ---------- lounger, parasol, ball, cat ----------
s.d.ellipse([18, 453, 62, 463], fill=SHADE)
s.line(46, 412, 46, 458, "#8FA6C8")
s.line(47, 412, 47, 458, PAPER)
for i in range(22):
    half = 3 + i * 1.3 if i < 14 else 21
    y = 398 + i if i < 14 else 412
    if i >= 14:
        break
    for x in range(round(46 - half), round(46 + half) + 1):
        stripe = (x - 46 + 60) // 7 % 2
        s.put(x, y, "#FF8FB8" if stripe else PAPER)
for x in range(26, 67):
    if (x - 46 + 60) // 7 % 2:
        s.put(x, 412, "#E0679A")
    else:
        s.put(x, 412, "#DCE3F5")
s.line(46, 395, 46, 398, "#8FA6C8")
# lounger
s.poly([(6, 448), (14, 436), (18, 436), (12, 449)], fill="#FF8FB8")
s.rect(10, 448, 40, 450, fill="#FF8FB8")
s.rect(10, 451, 40, 451, fill="#E0679A")
for x in range(14, 40, 6):
    s.rect(x, 448, x + 2, 450, fill=PAPER)
for x in (12, 37):
    s.line(x, 452, x, 457, "#8FA6C8")
s.line(8, 458, 44, 458, SHADE)
# ball
BX, BY = 18, 488
s.d.ellipse([BX - 3, BY + 4, BX + 11, BY + 9], fill=SHADE)
s.disc(BX, BY, 6, PAPER)
s.d.pieslice([BX - 6, BY - 6, BX + 6, BY + 6], 200, 280, fill="#FF8FB8")
s.d.pieslice([BX - 6, BY - 6, BX + 6, BY + 6], 320, 40, fill="#FFD23F")
s.d.pieslice([BX - 6, BY - 6, BX + 6, BY + 6], 80, 160, fill="#57C9B0")
s.d.ellipse([BX - 6, BY - 6, BX + 6, BY + 6], outline="#DCE3F5")
# cat by the pool
s.d.ellipse([184, 443, 200, 447], fill=SHADE)
s.sprite(CAT_SMALL, 180, 436, {"#": INK})
# drink on the coping
s.rect(92, 427, 95, 432, fill="#FF9E5E")
s.rect(92, 427, 95, 428, fill="#FFD23F")
s.line(96, 423, 94, 427, "#FF6B8B")
s.line(92, 433, 98, 433, SHADE)

s.save("poolside")
