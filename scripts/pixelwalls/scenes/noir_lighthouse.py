"""Noir: a lighthouse sweeping the dark."""
import math

from noir import G, SUNSET, dim, noir, ramp
from pixlib import CAT_SMALL, H, W, threshold

s = noir(404, stars=150, star_floor=436)
HZ = 440
TX, TOPY, BASE = 190, 356, 452
LAMP = (TX, 346)

# beams first, so everything else sits in front
for y in range(200, HZ + 40):
    for x in range(W):
        dx, dy = x - LAMP[0], y - LAMP[1]
        dist = math.hypot(dx, dy)
        if dist < 6:
            continue
        ang = math.degrees(math.atan2(-dy, dx))
        for centre, spread, reach in ((171, 7.5, 260), (-9, 7.5, 90)):
            off = abs((ang - centre + 180) % 360 - 180)
            if off < spread:
                f = (1 - off / spread) ** 0.8 * max(0, 1 - dist / reach)
                if f * 1.5 > threshold(x, y):
                    s.put(x, y, G[2])
                if f * 0.95 > threshold(x, y):
                    s.put(x, y, G[3])
                if f * 0.55 > threshold(x, y):
                    s.put(x, y, G[4])
                if off < 0.9 and max(0, 1 - dist / 200) * 1.3 > threshold(x, y):
                    s.put(x, y, dim(ramp(SUNSET[::-1], dist / 200), 0.95))

# sea
s.rect(0, HZ, W, H, fill=G[1])
s.line(0, HZ, W, HZ, G[2])
for _ in range(90):
    x, y = s.rnd.randrange(W), s.rnd.randrange(HZ + 3, H)
    depth = (y - HZ) / (H - HZ)
    n = s.rnd.randint(3, 6 + int(depth * 10))
    s.line(x, y, x + n, y, G[2] if s.rnd.random() < 0.75 else G[3])
# a boat far out
s.poly([(34, HZ - 1), (52, HZ - 1), (49, HZ + 2), (37, HZ + 2)], fill=G[2])
s.rect(41, HZ - 5, 46, HZ - 2, fill=G[2])
s.put(47, HZ - 6, ramp(SUNSET, 0.9))
for y in range(HZ + 4, HZ + 16, 2):
    s.line(46, y, 46 + s.rnd.randint(1, 3), y, dim(ramp(SUNSET, 0.9), 0.6))

# rock
rock = [(112, H), (126, 500), (140, 486), (148, 468), (162, 460), (170, BASE), (W, BASE - 4), (W, H)]
s.poly(rock, fill=G[2])
s.poly([(170, BASE), (W, BASE - 4), (W, BASE + 8), (182, BASE + 12), (166, 464)], fill=G[3])
for a, b in [((148, 468), (160, 492)), ((140, 486), (150, 520)), ((182, 464), (176, 500)), ((206, 466), (214, 510)), ((126, 500), (132, 530))]:
    s.line(a[0], a[1], b[0], b[1], G[1])
for _ in range(60):
    x, y = s.rnd.randrange(120, W), s.rnd.randrange(462, H)
    if s.get(x, y) == (20, 20, 25):
        s.put(x, y, G[s.rnd.choice([1, 3])])
for x in range(104, 150, 4):
    s.line(x, 500 + (x % 3) * 9, x + 6, 500 + (x % 3) * 9, G[4])

# keeper's house
s.rect(212, BASE - 16, 236, BASE - 3, fill=G[4])
s.poly([(209, BASE - 16), (224, BASE - 26), (239, BASE - 16)], fill=G[3])
s.line(210, BASE - 16, 224, BASE - 25, G[5])
s.glow(220, BASE - 9, 12, G[5], 0.5, only=lambda x, y: y < BASE)
s.rect(217, BASE - 12, 222, BASE - 6, fill=G[9])
s.line(219, BASE - 12, 219, BASE - 6, G[5])
s.rect(228, BASE - 11, 232, BASE - 3, fill=G[2])
s.glow(220, BASE + 2, 16, G[5], 0.7, squash=0.35, only=lambda x, y: y >= BASE - 3 and s.get(x, y) == (30, 30, 37))

# tower
for y in range(TOPY, BASE):
    t = (y - TOPY) / (BASE - TOPY)
    half = 7 + t * 5
    band = ((y - TOPY) // 16) % 2 == 0
    for x in range(round(TX - half), round(TX + half) + 1):
        side = (x - TX) / half
        if band:
            c = G[9] if side < -0.2 else G[8] if side < 0.35 else G[6]
        else:
            c = G[5] if side < -0.2 else G[4] if side < 0.35 else G[3]
        s.put(x, y, c)
for y in (TOPY + 22, TOPY + 54):
    s.rect(TX - 2, y, TX, y + 4, fill=G[1])
s.rect(TX - 3, BASE - 10, TX + 2, BASE - 1, fill=G[1])
# gallery, lamp room, cap
s.rect(TX - 11, TOPY - 2, TX + 11, TOPY, fill=G[3])
s.line(TX - 11, TOPY - 2, TX + 11, TOPY - 2, G[6])
for x in range(TX - 11, TX + 12, 3):
    s.line(x, TOPY - 7, x, TOPY - 3, G[5])
s.line(TX - 11, TOPY - 7, TX + 11, TOPY - 7, G[5])
s.glow(LAMP[0], LAMP[1], 22, G[3], 0.8)
s.glow(LAMP[0], LAMP[1], 12, G[6], 0.8)
s.rect(TX - 6, TOPY - 16, TX + 6, TOPY - 3, fill=G[9])
for x in (TX - 6, TX - 2, TX + 2, TX + 6):
    s.line(x, TOPY - 16, x, TOPY - 3, G[5])
s.rect(TX - 2, TOPY - 13, TX + 2, TOPY - 7, fill=ramp(SUNSET, 1.0))
s.rect(TX - 1, TOPY - 12, TX + 1, TOPY - 8, fill=G[9])
s.poly([(TX - 8, TOPY - 16), (TX + 8, TOPY - 16), (TX + 3, TOPY - 24), (TX - 3, TOPY - 24)], fill=G[4])
s.line(TX - 8, TOPY - 16, TX - 3, TOPY - 24, G[6])
s.line(TX, TOPY - 30, TX, TOPY - 24, G[5])
s.disc(TX, TOPY - 25, 1, G[5])

# cat on the rock, in the light from the window
s.sprite(CAT_SMALL, 200, BASE - 8, {"#": G[0]})
s.put(202, BASE - 5, ramp(SUNSET, 0.9))
s.put(204, BASE - 5, ramp(SUNSET, 0.9))

s.save("noir_lighthouse")
