"""Noir: a vending machine alone on a country road."""
from noir import G, SUNSET, noir, pool, ramp
from pixlib import CAT, H, W

s = noir(101)
GROUND, ROAD = 470, 488
X0, Y0 = 126, 382

for x, y, n in [(20, 214, 96), (118, 296, 104), (30, 352, 74)]:
    s.streak(x, y, n, G[1], G[2])
s.hill(-60, 190, GROUND, 40, G[1], 1)
s.hill(90, 320, GROUND, 28, G[1], 5)
s.hill(-20, 120, GROUND, 16, G[2], 7)
# a far farmhouse with one window awake
s.rect(28, 448, 44, 458, fill=G[2])
s.poly([(26, 448), (36, 441), (46, 448)], fill=G[2])
s.rect(34, 451, 36, 454, fill=G[6])

s.rect(0, GROUND, W, H, fill=G[1])
s.rect(0, ROAD, W, H, fill=G[2])

# halo in the air, light on the ground
for r, g, st in ((96, 1, 0.9), (66, 2, 0.85), (42, 3, 0.75)):
    s.glow(X0 + 22, Y0 + 44, r, G[g], st, squash=1.15, only=lambda x, y: y < GROUND)
pool(s, X0 + 22, GROUND + 6, 110, 0.4, [(1, 2, 0.9), (0.8, 3, 0.9), (0.6, 4, 0.9), (0.4, 6, 0.85), (0.2, 8, 0.8)],
     only=lambda x, y: y >= GROUND)
s.line(0, ROAD, W, ROAD, G[3])
for x in range(-10, W, 34):
    lit = abs(x + 9 - (X0 + 22)) < 60
    s.rect(x, 514, x + 18, 515, fill=G[6] if lit else G[4])

# pole and wires
PX = 104
s.rect(PX, 292, PX + 2, GROUND, fill=G[2])
for y in range(372, GROUND):
    s.put(PX + 2, y, G[5] if y > 400 else G[4])
s.rect(PX - 12, 300, PX + 14, 301, fill=G[2])
s.rect(PX - 8, 312, PX + 10, 313, fill=G[2])
for a, b, sag in [((PX - 12, 299), (-6, 268), 14), ((PX - 8, 311), (-6, 286), 12), ((PX + 14, 299), (W + 6, 276), 12), ((PX + 10, 311), (W + 6, 292), 10)]:
    s.wire(a[0], a[1], b[0], b[1], sag, G[2])

# the machine
s.poly([(X0 - 7, Y0 + 5), (X0, Y0), (X0, GROUND), (X0 - 7, GROUND - 2)], fill=G[3])
s.rect(X0, Y0, X0 + 44, GROUND, fill=G[8], outline=G[1])
for x in range(X0 + 2, X0 + 43):
    c = ramp(SUNSET, (x - X0 - 2) / 40)
    for y in range(Y0 + 2, Y0 + 8):
        s.put(x, y, c)
s.line(X0 + 2, Y0 + 8, X0 + 42, Y0 + 8, G[5])
s.rect(X0 + 3, Y0 + 11, X0 + 41, Y0 + 50, fill=G[9], outline=G[5])
for row in range(3):
    y = Y0 + 14 + row * 12
    for i in range(9):
        x = X0 + 5 + i * 4
        if row == 0:
            c = ramp(SUNSET, i / 8)
        else:
            c = G[[6, 7, 5, 7, 6, 5, 7, 6, 5][(i + row * 4) % 9]]
        s.rect(x, y, x + 2, y + 7, fill=c)
        s.put(x + 1, y, G[9])
        s.put(x + 1, y + 9, G[5] if (i + row) % 4 else ramp(SUNSET, i / 8))
    s.line(X0 + 4, y + 8, X0 + 40, y + 8, G[7])
s.rect(X0 + 2, Y0 + 52, X0 + 42, Y0 + 62, fill=G[7])
s.rect(X0 + 35, Y0 + 54, X0 + 36, Y0 + 58, fill=G[2])
s.rect(X0 + 28, Y0 + 55, X0 + 32, Y0 + 56, fill=G[2])
s.rect(X0 + 5, Y0 + 54, X0 + 14, Y0 + 59, fill=G[2])
s.rect(X0 + 6, Y0 + 56, X0 + 9, Y0 + 57, fill=ramp(SUNSET, 0.1))
s.rect(X0 + 2, Y0 + 64, X0 + 42, Y0 + 84, fill=G[8])
s.rect(X0 + 6, Y0 + 70, X0 + 32, Y0 + 80, fill=G[2])
s.line(X0 + 7, Y0 + 71, X0 + 31, Y0 + 71, G[4])
s.rect(X0 + 36, Y0 + 68, X0 + 39, Y0 + 80, fill=G[6])
s.rect(X0 + 1, Y0 + 85, X0 + 43, GROUND, fill=G[5])
s.rect(X0 + 2, GROUND - 1, X0 + 6, GROUND, fill=G[1])
s.rect(X0 + 38, GROUND - 1, X0 + 42, GROUND, fill=G[1])
for x, y in [(X0 + 10, Y0 - 6), (X0 + 30, Y0 - 10), (X0 + 48, Y0 + 4), (X0 + 20, Y0 - 14), (X0 - 10, Y0 + 2), (X0 + 52, Y0 + 20)]:
    s.put(x, y, G[9])

# bin and bench
s.rect(X0 + 48, GROUND - 22, X0 + 58, GROUND, fill=G[5], outline=G[2])
s.disc(X0 + 53, GROUND - 15, 2, G[1])
s.line(X0 + 48, GROUND - 22, X0 + 48, GROUND, G[7])
BX = X0 + 66
s.rect(BX, GROUND - 12, BX + 34, GROUND - 10, fill=G[6])
s.line(BX, GROUND - 12, BX + 34, GROUND - 12, G[8])
s.rect(BX, GROUND - 24, BX + 34, GROUND - 21, fill=G[4])
s.line(BX, GROUND - 24, BX + 8, GROUND - 24, G[6])
for x in (BX + 2, BX + 31):
    s.line(x, GROUND - 24, x, GROUND, G[3])

# grass
for x in range(0, W, 3):
    near = max(0, 1 - abs(x - (X0 + 22)) / 90)
    h = s.rnd.randint(2, 7)
    if X0 - 8 < x < X0 + 60 or BX - 2 < x < BX + 36:
        continue
    s.line(x, GROUND, x + s.rnd.choice([-1, 0, 1]), GROUND - h, G[2 + round(near * 3)])

# the cat and its long shadow
CX, CY = X0 + 14, GROUND + 6
for i in range(26):
    half = 5 + i * 0.5
    for x in range(round(CX + 6 - half - i * 0.3), round(CX + 6 + half - i * 0.3)):
        if (x + i) % 2 or i < 8:
            s.put(x, CY + 12 + i, G[1])
s.sprite(CAT, CX, CY, {"#": G[0]})

s.save("noir_vending")
