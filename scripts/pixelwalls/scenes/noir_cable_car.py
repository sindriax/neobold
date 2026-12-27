"""Noir: a cable car crossing the dark, its windows lit."""
from noir import G, SUNSET, dim, fade_out, noir, ramp
from pixlib import W

s = noir(655, stars=140, star_floor=440)
WARM = SUNSET[::-1]

s.hill(-80, 220, 436, 70, G[1], 4)
s.hill(60, 340, 436, 104, G[1], 9)
for x in range(0, W, 5):
    for y in range(300, 436):
        if s.get(x, y) == (11, 11, 14) and s.get(x, y + 3) == (11, 11, 14):
            h = 3 + (x * 7) % 5
            s.poly([(x - 2, y + 1), (x, y - h), (x + 2, y + 1)], fill=G[1])
            break


def cable(x, lift=0):
    t = (x + 12) / 266
    return round(396 - 164 * t + 7 * 4 * t * (1 - t)) - lift


for x in range(-12, 255):
    s.put(x, cable(x), G[4])
    s.put(x, cable(x, 9), G[2])

# pylon
TX = 214
top = cable(TX) - 4
for sx in (-1, 1):
    s.line(TX + sx * 3, top, TX + sx * 13, 450, G[3])
for i, y in enumerate(range(top + 10, 450, 16)):
    half = 3 + (y - top) * 10 / (450 - top)
    nxt = 3 + (y + 16 - top) * 10 / (450 - top)
    s.line(round(TX - half), y, round(TX + half), y, G[3])
    s.line(round(TX - half), y, round(TX + nxt), y + 16, G[2])
    s.line(round(TX + half), y, round(TX - nxt), y + 16, G[2])
s.rect(TX - 12, top - 3, TX + 12, top, fill=G[4])
for x in (TX - 9, TX, TX + 9):
    s.disc(x, top - 4, 1, G[5])
s.put(TX, top - 14, "#FF3B5C")
s.line(TX, top - 12, TX, top - 4, G[3])

# the cabin
HX = 104
hy = cable(HX)
CX0, CY0 = HX - 21, hy + 16
s.glow(HX, CY0 + 14, 60, G[1], 0.85)
s.glow(HX, CY0 + 14, 36, G[2], 0.7)
s.rect(HX - 7, hy - 2, HX + 7, hy, fill=G[5])
for x in (HX - 5, HX + 5):
    s.disc(x, hy - 1, 2, G[6])
s.line(HX, hy + 1, HX, CY0, G[5])
s.line(HX + 1, hy + 1, HX + 1, CY0, G[3])
s.poly([(CX0 + 3, CY0), (CX0 + 39, CY0), (CX0 + 42, CY0 + 4), (CX0 + 42, CY0 + 30), (CX0, CY0 + 30), (CX0, CY0 + 4)], fill=G[5])
s.line(CX0 + 3, CY0, CX0 + 39, CY0, G[7])
s.rect(CX0, CY0 + 4, CX0 + 42, CY0 + 5, fill=G[4])
s.rect(CX0 + 3, CY0 + 7, CX0 + 39, CY0 + 19, fill=G[9])
for x in (CX0 + 12, CX0 + 21, CX0 + 30):
    s.line(x, CY0 + 7, x, CY0 + 19, G[4])
s.rect(CX0 + 3, CY0 + 7, CX0 + 39, CY0 + 19, outline=G[3])
for hx in (CX0 + 7, CX0 + 25):
    s.rect(hx - 1, CY0 + 12, hx + 1, CY0 + 14, fill=G[2])
    s.rect(hx - 2, CY0 + 15, hx + 2, CY0 + 18, fill=G[2])
s.sprite(["#.#", "###", "###"], CX0 + 33, CY0 + 15, {"#": G[2]})
for x in range(CX0 + 1, CX0 + 42):
    c = ramp(WARM, (x - CX0) / 42)
    s.put(x, CY0 + 22, c)
    s.put(x, CY0 + 23, dim(c, 0.75))
s.rect(CX0, CY0 + 26, CX0 + 42, CY0 + 30, fill=G[3])
s.rect(CX0 + 4, CY0 + 31, CX0 + 38, CY0 + 32, fill=G[2])
s.put(CX0 + 43, CY0 + 12, G[9])
s.put(CX0 + 21, CY0 + 33, ramp(WARM, 0.2))

# a second cabin, far up the line
FX = 176
fy = cable(FX, 9)
s.line(FX, fy, FX, fy + 6, G[3])
s.rect(FX - 6, fy + 6, FX + 6, fy + 15, fill=G[3])
s.rect(FX - 4, fy + 8, FX + 4, fy + 11, fill=G[7])
s.line(FX - 6, fy + 13, FX + 6, fy + 13, dim(ramp(WARM, 0.6), 0.8))

# a little snow in the cabin light
for _ in range(60):
    x, y = HX + round(s.rnd.gauss(0, 34)), CY0 + 14 + round(s.rnd.gauss(0, 30))
    if s.get(x, y) in ((0, 0, 0), (11, 11, 14), (20, 20, 25)):
        s.put(x, y, G[6] if abs(x - HX) < 30 else G[4])

fade_out(s, 398, 440)
s.save("noir_cable_car")
