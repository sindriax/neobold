"""Noir: waiting for the last bus in the rain, under one street lamp."""
from noir import G, VIOLET, dim, noir, pool, ramp
from pixlib import CAT_SMALL, H, W

s = noir(303, stars=0)
GROUND, ROAD = 470, 486
LX, LY = 104, 258


def cone(x, y):
    """How much lamp light reaches a point in the air: 0 outside the cone."""
    if y < LY or y > GROUND:
        return 0
    t = (y - LY) / (GROUND - LY)
    half = 6 + t * 92
    return max(0, 1 - abs(x - (LX + t * 14)) / half) * (1 - 0.55 * t)


# far houses
for x0, x1, top in [(-4, 30, 430), (30, 58, 418), (190, 222, 424), (222, 244, 410)]:
    s.rect(x0, top, x1, GROUND, fill=G[1])
s.rect(38, 430, 42, 435, fill=G[4])
s.rect(228, 424, 232, 429, fill=G[4])
s.wire(-4, 340, W + 4, 352, 10, G[1])
s.wire(-4, 352, W + 4, 366, 9, G[1])

s.dither(0, LY, W - 1, GROUND, G[1], lambda x, y: cone(x, y) * 1.6)
s.dither(0, LY, W - 1, GROUND, G[2], lambda x, y: cone(x, y) * 1.0)
s.dither(0, LY, W - 1, GROUND, G[3], lambda x, y: (cone(x, y) - 0.45) * 1.4)

s.rect(0, GROUND, W, H, fill=G[1])
s.rect(0, ROAD, W, H, fill=G[2])
pool(s, LX + 16, GROUND + 6, 112, 0.34, [(1, 2, 0.9), (0.8, 3, 0.9), (0.6, 4, 0.9), (0.42, 6, 0.8), (0.22, 7, 0.7)],
     only=lambda x, y: y >= GROUND)
s.line(0, ROAD, W, ROAD, G[4])

# lamp
PX = 70
s.rect(PX, 262, PX + 2, GROUND, fill=G[3])
for y in range(262, GROUND):
    s.put(PX + 2, y, G[5])
s.d.arc([PX, 246, PX + 40, 286], 180, 270, fill=G[3])
s.d.arc([PX + 1, 247, PX + 40, 286], 180, 270, fill=G[3])
s.line(PX + 20, 246, LX - 2, 250, G[3])
s.rect(LX - 8, 250, LX + 8, 253, fill=G[4])
s.rect(LX - 6, 254, LX + 6, 255, fill=G[9])
s.glow(LX, 256, 16, G[4], 0.7, only=lambda x, y: y > 255)
s.glow(LX, 256, 8, G[7], 0.8, only=lambda x, y: y > 255)

# shelter
SX0, SX1, STOP = 112, 190, 408
s.rect(SX0 + 2, STOP + 6, SX1 - 22, GROUND - 14, fill=G[1], outline=G[3])
for x in range(SX0 + 20, SX1 - 22, 18):
    s.line(x, STOP + 6, x, GROUND - 14, G[3])
s.poly([(SX0 - 6, STOP + 4), (SX1 + 4, STOP), (SX1 + 4, STOP + 4), (SX0 - 6, STOP + 8)], fill=G[4])
s.line(SX0 - 6, STOP + 4, SX1 + 4, STOP, G[7])
for x in (SX0, SX1 - 2):
    s.rect(x, STOP + 6, x + 1, GROUND, fill=G[4])
    s.line(x, STOP + 6, x, GROUND, G[6])
s.rect(SX0 + 6, GROUND - 14, SX1 - 26, GROUND - 12, fill=G[6])
s.line(SX0 + 6, GROUND - 14, SX1 - 26, GROUND - 14, G[8])
for x in (SX0 + 9, SX1 - 30):
    s.line(x, GROUND - 11, x, GROUND, G[4])
# lit poster
AX0, AX1 = SX1 - 20, SX1 - 4
s.glow((AX0 + AX1) // 2, STOP + 32, 26, G[2], 0.7)
s.rect(AX0, STOP + 10, AX1, GROUND - 6, fill=G[8], outline=G[5])
s.rect(AX0 + 2, STOP + 12, AX1 - 2, GROUND - 8, fill=G[9])
for y in range(STOP + 16, STOP + 30):
    for x in range(AX0 + 3, AX1 - 2):
        if (x - (AX0 + AX1) / 2) ** 2 + (y - (STOP + 23)) ** 2 <= 30:
            s.put(x, y, ramp(VIOLET, (y - STOP - 16) / 14))
for y in (STOP + 36, STOP + 40, STOP + 44):
    s.line(AX0 + 4, y, AX1 - 4 - (y % 3) * 2, y, G[6])

# stop sign
TX = 204
s.rect(TX, 392, TX + 1, GROUND, fill=G[4])
s.disc(TX, 388, 8, ramp(VIOLET, 0.2))
s.disc(TX, 388, 6, G[9])
s.rect(TX - 4, 387, TX + 4, 389, fill=ramp(VIOLET, 0.8))
s.rect(TX - 5, 402, TX + 6, 424, fill=G[6], outline=G[4])
for y in range(405, 422, 3):
    s.line(TX - 3, y, TX + 4, y, G[4])

# someone under an umbrella
UX, UY = 92, GROUND - 48
for i in range(14):
    half = round((14 ** 2 - (13 - i) ** 2) ** 0.5 * 1.25)
    for x in range(UX - half, UX + half + 1):
        s.put(x, UY + i, ramp(VIOLET, (x - UX + 18) / 36))
for x in range(UX - 16, UX + 17, 8):
    s.put(x, UY + 13, G[0])
    s.put(x + 1, UY + 13, G[0])
s.line(UX - 17, UY + 14, UX + 17, UY + 14, dim(VIOLET[1], 0.5))
s.line(UX, UY - 2, UX, UY, G[6])
s.line(UX, UY + 14, UX, UY + 30, G[5])
s.rect(UX - 6, UY + 17, UX - 1, UY + 22, fill=G[3])
s.rect(UX - 8, UY + 23, UX + 1, UY + 38, fill=G[3])
s.line(UX - 1, UY + 17, UX - 1, UY + 22, G[6])
s.line(UX + 1, UY + 23, UX + 1, UY + 38, G[7])
s.rect(UX - 7, UY + 39, UX - 5, UY + 48, fill=G[3])
s.rect(UX - 2, UY + 39, UX, UY + 48, fill=G[3])
s.line(UX, UY + 39, UX, UY + 48, G[6])
s.rect(UX - 13, UY + 30, UX - 9, UY + 38, fill=G[4])
s.line(UX - 11, UY + 26, UX - 11, UY + 29, G[4])

# cat keeping dry under the bench
s.sprite(CAT_SMALL, SX0 + 26, GROUND - 9, {"#": G[0]})
s.put(SX0 + 28, GROUND - 6, ramp(VIOLET, 0.1))
s.put(SX0 + 30, GROUND - 6, ramp(VIOLET, 0.1))

# reflections on the wet road
for y in range(ROAD + 2, H, 2):
    depth = (y - ROAD) / (H - ROAD)
    for cx, half, colours in [(LX + 16, 10, [G[6], G[7], G[5]]), ((AX0 + AX1) / 2, 6, [G[7], G[8], G[6]]),
                              (UX, 12, None), (TX, 4, [ramp(VIOLET, 0.2), G[6]])]:
        if s.rnd.random() < 0.9 - depth * 0.5:
            x = cx + s.rnd.gauss(0, half * 0.5 + depth * 3)
            n = s.rnd.randint(2, 7)
            c = s.rnd.choice(colours) if colours else dim(ramp(VIOLET, (x - UX + 18) / 36), 0.75)
            s.line(int(x - n / 2), y, int(x + n / 2), y, c)
for _ in range(16):
    x, y = s.rnd.randrange(W), s.rnd.randrange(ROAD + 6, H - 2)
    s.line(x - 3, y, x + 3, y, G[3])
    s.put(x - 4, y - 1, G[3])
    s.put(x + 4, y - 1, G[3])

# rain
for _ in range(330):
    x, y = s.rnd.randrange(-10, W + 20), s.rnd.randrange(0, GROUND + 10)
    n = s.rnd.randint(3, 6)
    light = cone(x, y)
    c = G[8] if light > 0.5 else G[6] if light > 0.22 else G[4] if light > 0.02 else G[2]
    for i in range(n):
        xx, yy = x - i // 3, y + i
        if s.get(xx, yy) in ((0, 0, 0), (11, 11, 14), (20, 20, 25), (30, 30, 37)) and yy < GROUND:
            s.put(xx, yy, c)

s.save("noir_last_bus")
