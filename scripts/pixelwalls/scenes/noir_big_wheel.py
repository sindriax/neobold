"""Noir: a ferris wheel, its rim lights the only colour."""
import math

from noir import G, VIOLET, dim, fade_out, noir, ramp
from pixlib import CAT_SMALL

s = noir(611, stars=120, star_floor=430)
CX, CY, R = 120, 292, 82
LOOP = VIOLET + VIOLET[::-1][1:]

s.glow(CX, CY, 128, G[1], 0.75)
# legs
for sx in (-1, 1):
    for off, g in ((0, 4), (7, 3)):
        s.line(CX + sx * off, CY, CX + sx * (46 + off), 428, G[g], width=3)
    s.line(CX + sx * 1, CY, CX + sx * 47, 428, G[6])
for y in (346, 380, 410):
    half = round((y - CY) * 46 / (428 - CY)) + 6
    s.line(CX - half, y, CX + half, y, G[3])
    s.line(CX - half, y, CX + half - 24, y + 30, G[2])
    s.line(CX + half, y, CX - half + 24, y + 30, G[2])

# wheel
for k in range(16):
    a = math.radians(k * 22.5 + 6)
    s.line(CX, CY, round(CX + math.cos(a) * R), round(CY + math.sin(a) * R), G[3])
    for d in range(14, R - 4, 6):
        s.put(round(CX + math.cos(a) * d), round(CY + math.sin(a) * d), ramp(LOOP, (k / 16 + d / 160) % 1))
s.d.ellipse([CX - 40, CY - 40, CX + 40, CY + 40], outline=G[3])
s.d.ellipse([CX - R, CY - R, CX + R, CY + R], outline=G[5])
s.d.ellipse([CX - R + 6, CY - R + 6, CX + R - 6, CY + R - 6], outline=G[4])
for deg in range(0, 360, 4):
    a = math.radians(deg)
    x, y = round(CX + math.cos(a) * (R - 3)), round(CY + math.sin(a) * (R - 3))
    s.put(x, y, ramp(LOOP, deg / 360))
    if deg % 8 == 0:
        s.put(round(CX + math.cos(a) * (R + 2)), round(CY + math.sin(a) * (R + 2)), ramp(LOOP, deg / 360))
for deg in range(0, 360, 12):
    a = math.radians(deg + 3)
    x, y = round(CX + math.cos(a) * 40), round(CY + math.sin(a) * 40)
    s.put(x, y, dim(ramp(LOOP, deg / 360), 0.7))
for k in range(16):
    a = math.radians(k * 22.5 + 6)
    px_, py = round(CX + math.cos(a) * R), round(CY + math.sin(a) * R)
    s.line(px_, py, px_, py + 3, G[6])
    s.rect(px_ - 4, py + 3, px_ + 4, py + 11, fill=G[5])
    s.line(px_ - 4, py + 3, px_ + 4, py + 3, G[7])
    s.rect(px_ - 3, py + 5, px_ + 3, py + 8, fill=G[9])
    s.line(px_, py + 5, px_, py + 8, G[5])
    s.rect(px_ - 1, py + 12, px_ + 1, py + 12, fill=ramp(LOOP, k / 16))
s.disc(CX, CY, 8, G[5])
s.disc(CX, CY, 5, G[9])
s.disc(CX, CY, 2, ramp(LOOP, 0.5))

# platform and ticket booth
s.rect(CX - 66, 426, CX + 84, 428, fill=G[4])
s.line(CX - 66, 426, CX + 84, 426, G[6])
for x in range(CX - 64, CX + 84, 8):
    s.line(x, 418, x, 426, G[3])
s.line(CX - 66, 418, CX + 40, 418, G[3])
BX = CX + 54
s.glow(BX + 11, 412, 24, G[2], 0.7)
s.rect(BX, 400, BX + 22, 426, fill=G[4])
s.rect(BX + 4, 406, BX + 16, 416, fill=G[9])
s.line(BX + 10, 406, BX + 10, 416, G[5])
for x in range(BX - 2, BX + 25):
    s.line(x, 396, x, 399, ramp(LOOP, (x - BX) / 24) if (x - BX) // 3 % 2 else G[8])
s.sprite(CAT_SMALL, BX + 8, 387, {"#": G[1]})
for dx, dy in [(1, 0), (5, 0), (1, 1), (2, 1), (4, 1), (5, 1)]:
    s.put(BX + 8 + dx, 387 + dy, G[4])

fade_out(s, 420, 444)
s.save("noir_big_wheel")
