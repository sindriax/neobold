"""Noir: a ramen counter open late in a dark alley."""
from noir import G, KANA, SUNSET, dim, noir, pool, ramp
from pixlib import CAT, H, W

s = noir(202, star_floor=300)
GROUND = 470
X0, X1, TOP = 58, 182, 396

# the block above, barely there
s.rect(24, 306, 216, GROUND, fill=G[1])
s.rect(0, 340, 24, GROUND, fill=G[1])
s.rect(216, 324, W, GROUND, fill=G[1])
s.line(24, 306, 216, 306, G[2])
s.line(24, 306, 24, 340, G[2])
s.line(216, 306, 216, 324, G[2])
for y in (332, 362):
    for x in (44, 84, 124, 164):
        s.rect(x, y, x + 22, y + 16, outline=G[2])
        s.line(x + 11, y, x + 11, y + 16, G[2])
s.rect(168, 364, 186, 378, fill=G[3])
s.rect(169, 368, 185, 368, fill=G[2])
s.rect(46, 334, 64, 346, fill=G[2])
s.rect(46, 340, 64, 340, fill=G[4])
s.rect(92, 296, 110, 306, fill=G[1])
s.line(140, 284, 140, 306, G[1])
s.line(134, 288, 146, 288, G[1])
for x in (34, 206):
    s.line(x, 310, x, GROUND, G[2])
s.rect(196, 384, 204, 394, fill=G[2], outline=G[3])
s.wire(-4, 300, W + 4, 290, 10, G[2])
s.wire(-4, 316, W + 4, 302, 8, G[1])

s.rect(0, GROUND, W, H, fill=G[1])
for y in (486, 506):
    s.line(0, y, W, y, G[2])
for x in range(-20, W, 40):
    s.line(x, GROUND, x - 14, H, G[2])

# light: out of the opening, onto the street
for r, g, st in ((88, 2, 0.8), (62, 3, 0.7)):
    s.glow((X0 + X1) // 2, TOP + 30, r, G[g], st, squash=0.8, only=lambda x, y: y < GROUND and not (X0 <= x <= X1 and y >= TOP))
pool(s, (X0 + X1) // 2, GROUND + 2, 110, 0.42, [(1, 2, 0.9), (0.82, 3, 0.9), (0.62, 4, 0.9), (0.46, 6, 0.85), (0.28, 8, 0.75)],
     only=lambda x, y: y >= GROUND)

# inside
s.bands(TOP, GROUND, [(TOP, G[9]), (TOP + 30, G[8]), (GROUND - 16, G[7]), (GROUND, G[6])], x0=X0, x1=X1 + 1, soft=0.8)
for x in range(X0 + 8, X1 - 6, 13):
    s.rect(x, TOP + 26, x + 7, TOP + 29, fill=G[6])
    s.rect(x + 1, TOP + 25, x + 6, TOP + 25, fill=G[5])
s.line(X0, TOP + 31, X1, TOP + 31, G[6])
# cook
s.rect(146, TOP + 30, 158, TOP + 46, fill=G[3])
s.rect(149, TOP + 22, 155, TOP + 29, fill=G[3])
s.rect(148, TOP + 23, 156, TOP + 24, fill=G[9])
s.rect(120, TOP + 36, 136, TOP + 46, fill=G[5], outline=G[3])
for x, y in [(124, -2), (128, -6), (126, -10), (131, -4), (129, -14), (133, -9), (127, -18), (131, -22), (134, -16)]:
    s.put(x, TOP + 36 + y, G[9] if y > -12 else G[7])
# counter
s.rect(X0, TOP + 46, X1, TOP + 49, fill=G[5])
s.rect(X0, TOP + 50, X1, GROUND, fill=G[3])
s.line(X0, TOP + 46, X1, TOP + 46, G[7])
for x in range(X0 + 6, X1, 12):
    s.line(x, TOP + 52, x, GROUND - 2, G[2])
# customers, from behind
for cx in (80, 104):
    s.rect(cx - 3, TOP + 30, cx + 3, TOP + 36, fill=G[1])
    s.rect(cx - 6, TOP + 37, cx + 6, TOP + 56, fill=G[1])
    s.rect(cx - 5, TOP + 57, cx + 5, TOP + 59, fill=G[2])
    s.line(cx - 4, TOP + 60, cx - 4, GROUND, G[2])
    s.line(cx + 4, TOP + 60, cx + 4, GROUND, G[2])
    s.line(cx - 2, TOP + 57, cx - 2, GROUND - 4, G[1])
    s.line(cx + 2, TOP + 57, cx + 2, GROUND - 4, G[1])
for cx in (132,):
    s.rect(cx - 5, TOP + 57, cx + 5, TOP + 59, fill=G[4])
    s.line(cx - 4, TOP + 60, cx - 4, GROUND, G[4])
    s.line(cx + 4, TOP + 60, cx + 4, GROUND, G[4])

# frame, eave, curtain with the word on it
s.rect(X0 - 4, TOP - 2, X0 - 1, GROUND, fill=G[2])
s.rect(X1 + 1, TOP - 2, X1 + 4, GROUND, fill=G[2])
s.poly([(X0 - 12, TOP - 2), (X1 + 12, TOP - 2), (X1 + 6, TOP - 12), (X0 - 6, TOP - 12)], fill=G[3])
for x in range(X0 - 8, X1 + 10, 5):
    s.line(x, TOP - 3, x + 2, TOP - 11, G[2])
s.line(X0 - 12, TOP - 1, X1 + 12, TOP - 1, G[5])
s.line(X0 - 2, TOP, X1 + 2, TOP, G[4])
panels = [(X0 + 2 + i * 30, X0 + 29 + i * 30) for i in range(4)]
for i, (a, b) in enumerate(panels):
    s.rect(a, TOP + 1, b, TOP + 21, fill=G[2])
    s.line(a, TOP + 21, b, TOP + 21, G[4])
    colour = ramp(SUNSET, i / 3)
    for gy, row in enumerate(KANA[("ra", "long", "me", "n")[i]]):
        for gx, ch in enumerate(row):
            if ch == "#":
                s.rect(a + 7 + gx * 2, TOP + 4 + gy * 2, a + 8 + gx * 2, TOP + 5 + gy * 2, fill=colour)

# lantern
LX, LY = 42, 412
s.glow(LX, LY + 2, 26, dim(SUNSET[0], 0.22), 0.8)
s.glow(LX, LY + 2, 15, dim(SUNSET[1], 0.4), 0.8)
s.line(LX, TOP - 6, LX, LY - 12, G[3])
for y in range(LY - 10, LY + 13):
    t = (y - (LY - 10)) / 22
    half = round(7 * (1 - (2 * t - 1) ** 2) ** 0.5) + 1
    c = ramp([SUNSET[2], SUNSET[1], SUNSET[0]], t)
    s.line(LX - half, y, LX + half, y, dim(c, 0.8) if y % 3 == 0 else c)
s.rect(LX - 4, LY - 12, LX + 4, LY - 11, fill=G[0])
s.rect(LX - 4, LY + 13, LX + 4, LY + 14, fill=G[0])
s.line(LX - 2, LY - 2, LX + 2, LY - 2, G[9])

# crates, bicycle, cat
for x, y in [(28, GROUND - 10), (40, GROUND - 10), (34, GROUND - 20)]:
    s.rect(x, y, x + 11, y + 9, fill=G[3], outline=G[4])
    s.line(x + 2, y + 4, x + 9, y + 4, G[4])
bx, by = 192, GROUND - 14
s.d.ellipse([bx, by + 4, bx + 9, by + 13], outline=G[4])
s.d.ellipse([bx + 14, by + 4, bx + 23, by + 13], outline=G[4])
for a, b in [((4, 8), (8, 2)), ((8, 2), (16, 2)), ((16, 2), (11, 8)), ((4, 8), (11, 8)), ((8, 0), (11, 8)),
             ((16, 2), (18, 8)), ((16, -1), (16, 2)), ((14, -1), (17, -1)), ((6, 0), (10, 0))]:
    s.line(bx + a[0], by + a[1], bx + b[0], by + b[1], G[5])
s.sprite(CAT, 150, GROUND + 4, {"#": G[0]})
for i in range(20):
    for x in range(round(152 + i * 0.5), round(164 + i * 0.9)):
        if (x + i) % 2:
            s.put(x, GROUND + 17 + i, G[1])

s.save("noir_ramen")
