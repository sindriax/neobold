"""Noir: parked above the city, its lights the only colour."""
from noir import G, SUNSET, dim, noir, ramp
from pixlib import CAT_SMALL, H, W

s = noir(505, stars=130, star_floor=380)
EDGE = 452
s.hill(-80, 200, 404, 46, G[1], 3)
s.hill(60, 330, 404, 34, G[1], 8)
for x, y, n in [(30, 250, 90), (120, 320, 96)]:
    s.streak(x, y, n, G[1], G[2])

# the city in the valley
s.glow(124, 420, 130, G[1], 0.9, squash=0.3, only=lambda x, y: y < 420)
s.glow(124, 424, 90, G[2], 0.7, squash=0.26, only=lambda x, y: y < 424)
for _ in range(520):
    x = round(s.rnd.gauss(124, 62))
    y = round(396 + abs(s.rnd.gauss(0, 1)) * 20 + s.rnd.random() * 8)
    if not (0 <= x < W and 390 <= y < EDGE):
        continue
    depth = (y - 392) / 60
    roll = s.rnd.random()
    if roll < 0.5:
        c = ramp(SUNSET, min(1, max(0, (x - 20) / 200 + s.rnd.uniform(-0.15, 0.15))))
        c = dim(c, 0.55 + 0.45 * depth + s.rnd.uniform(-0.1, 0.1))
    else:
        c = G[s.rnd.choice([4, 5, 6, 7, 9])]
    s.put(x, y, c)
    if depth > 0.5 and s.rnd.random() < 0.3:
        s.put(x + 1, y, c)
# streets: strings of lights
for x0, y0, x1, y1, t in [(40, 430, 150, 402, 0.2), (96, 446, 200, 410, 0.7), (150, 448, 80, 400, 0.5), (20, 412, 230, 420, 0.9)]:
    for i in range(0, 40):
        if i % 2:
            continue
        f = i / 39
        s.put(round(x0 + (x1 - x0) * f), round(y0 + (y1 - y0) * f), ramp(SUNSET, t))
# a few towers
for x, h in [(96, 16), (112, 24), (124, 12), (140, 20), (156, 10)]:
    s.rect(x, 404 - h, x + 4, 406, fill=G[1])
    for y in range(404 - h + 2, 404, 3):
        s.put(x + 1 + (y % 2) * 2, y, ramp(SUNSET, (x - 90) / 70))
    s.put(x + 2, 404 - h - 1, "#FF4D5A")

# hillside, guard rail
s.poly([(0, EDGE - 4), (70, EDGE), (W, EDGE - 2), (W, H), (0, H)], fill=G[1])
s.rect(0, EDGE + 18, W, H, fill=G[2])
s.line(0, EDGE + 18, W, EDGE + 18, G[3])
for _ in range(140):
    x, y = s.rnd.randrange(W), s.rnd.randrange(EDGE + 20, H)
    s.put(x, y, G[s.rnd.choice([1, 3, 3])])
for x in range(-4, W, 22):
    s.rect(x, EDGE - 10, x + 1, EDGE + 2, fill=G[4])
s.rect(0, EDGE - 9, W, EDGE - 6, fill=G[3])
s.line(0, EDGE - 9, W, EDGE - 9, G[5])

# car
CX, CY = 98, EDGE - 6
s.d.ellipse([CX - 4, CY + 26, CX + 96, CY + 32], fill=G[1])
s.poly([(CX, CY + 12), (CX + 4, CY + 10), (CX + 26, CY + 9), (CX + 36, CY), (CX + 66, CY), (CX + 76, CY + 9),
        (CX + 90, CY + 11), (CX + 92, CY + 15), (CX + 92, CY + 23), (CX, CY + 23)], fill=G[4])
s.line(CX + 36, CY, CX + 66, CY, G[7])
s.line(CX + 4, CY + 10, CX + 26, CY + 9, G[6])
s.line(CX + 76, CY + 9, CX + 90, CY + 11, G[6])
s.rect(CX, CY + 19, CX + 92, CY + 23, fill=G[3])
s.line(CX + 2, CY + 15, CX + 90, CY + 15, G[5])
# windows, lit from inside
s.poly([(CX + 30, CY + 9), (CX + 38, CY + 2), (CX + 50, CY + 2), (CX + 50, CY + 9)], fill=G[6])
s.poly([(CX + 53, CY + 9), (CX + 53, CY + 2), (CX + 64, CY + 2), (CX + 72, CY + 9)], fill=G[6])
for hx in (CX + 43, CX + 58):
    s.rect(hx - 2, CY + 3, hx + 2, CY + 7, fill=G[1])
    s.rect(hx - 3, CY + 8, hx + 3, CY + 9, fill=G[1])
s.rect(CX + 51, CY + 1, CX + 52, CY + 18, fill=G[4])
s.line(CX + 52, CY + 10, CX + 52, CY + 20, G[2])
s.line(CX + 30, CY + 10, CX + 30, CY + 20, G[2])
s.rect(CX + 34, CY + 13, CX + 37, CY + 13, fill=G[7])
# lights and wheels
s.glow(CX + 96, CY + 14, 18, dim("#FF2A4A", 0.3), 0.8, squash=0.6)
s.rect(CX + 90, CY + 12, CX + 92, CY + 15, fill="#FF3B5C")
s.rect(CX, CY + 13, CX + 1, CY + 15, fill=G[8])
s.rect(CX - 2, CY + 20, CX + 2, CY + 22, fill=G[6])
s.rect(CX + 90, CY + 20, CX + 94, CY + 22, fill=G[6])
for wx in (CX + 17, CX + 74):
    s.d.pieslice([wx - 9, CY + 13, wx + 9, CY + 31], 180, 360, fill=G[1])
    s.disc(wx, CY + 23, 7, G[0])
    s.disc(wx, CY + 23, 4, G[3])
    s.disc(wx, CY + 23, 1, G[6])
for i in range(16):
    for x in range(CX + 94, CX + 110 + i):
        if (x + i) % 3 == 0:
            s.put(x, CY + 26 + i // 3, dim("#FF2A4A", 0.25))
# cat on the roof
s.sprite(CAT_SMALL, CX + 46, CY - 9, {"#": G[2]})
for dx, dy in [(1, 0), (5, 0), (1, 1), (2, 1), (4, 1), (5, 1)]:
    s.put(CX + 46 + dx, CY - 9 + dy, G[5])

# pine on the left
PXT = 22
s.rect(PXT, 300, PXT + 2, H, fill=G[1])
for i, y in enumerate(range(290, 470, 13)):
    half = 8 + i * 2.2
    for k in range(10):
        w = round(half * (k + 1) / 10)
        s.line(PXT + 1 - w, y + k, PXT + 1 + w, y + k, G[1])
    s.line(PXT + 1 - round(half), y + 9, PXT - 2, y + 2, G[2])
for x in range(0, W, 3):
    h = s.rnd.randint(2, 6)
    s.line(x, H - 1, x + s.rnd.choice([-1, 0, 1]), H - 1 - h, G[1])

s.save("noir_overlook")
