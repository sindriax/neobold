"""Noir: one building, a few windows still awake."""
from noir import AURORA, CANDY, G, dim, fade_out, noir, ramp
from pixlib import CAT_SMALL, W, threshold

s = noir(666, stars=130, star_floor=450)
X0 = 146
ROOF = 204

s.wire(-8, 262, X0, 236, 12, G[2])
s.wire(-8, 280, X0, 250, 10, G[1])

s.rect(X0, ROOF, W, 470, fill=G[1])
s.line(X0, ROOF, W, ROOF, G[3])
s.line(X0, ROOF, X0, 470, G[2])
s.rect(X0 - 2, ROOF - 3, W, ROOF - 1, fill=G[2])
# roof clutter
s.rect(196, ROOF - 20, 216, ROOF - 6, fill=G[1], outline=G[2])
for x in (198, 214):
    s.line(x, ROOF - 5, x, ROOF - 3, G[2])
s.line(170, ROOF - 30, 170, ROOF - 3, G[2])
for y, half in ((ROOF - 28, 5), (ROOF - 24, 4), (ROOF - 20, 3)):
    s.line(170 - half, y, 170 + half, y, G[2])
s.line(X0 + 6, ROOF, X0 + 6, 470, G[2])

ROWS = [226, 270, 314, 358, 402]
COLS = [160, 202]


def frame(x, y, lit=None):
    s.rect(x, y, x + 28, y + 26, fill=lit or G[0], outline=G[3] if lit else G[2])
    if not lit:
        s.line(x + 14, y, x + 14, y + 26, G[2])


for r, y in enumerate(ROWS):
    for c, x in enumerate(COLS):
        frame(x, y)
    s.line(X0 + 7, y + 34, W, y + 34, G[2])
for x, y in [(COLS[1] + 2, ROWS[0] + 30), (COLS[0] + 16, ROWS[3] + 30), (COLS[1] + 4, ROWS[4] + 30)]:
    s.rect(x, y, x + 12, y + 7, fill=G[3], outline=G[2])
    s.disc(x + 4, y + 4, 2, G[2])

# someone still up, and a cat on the balcony rail
x, y = COLS[0], ROWS[2]
s.glow(x + 14, y + 13, 36, G[2], 0.8)
s.glow(x + 14, y + 13, 24, G[3], 0.6)
frame(x, y, G[9])
s.rect(x + 1, y + 1, x + 6, y + 25, fill=G[7])
s.rect(x + 22, y + 1, x + 27, y + 25, fill=G[7])
for yy in range(y + 3, y + 25, 4):
    s.put(x + 3, yy, G[6])
    s.put(x + 25, yy, G[6])
s.rect(x + 11, y + 10, x + 15, y + 15, fill=G[2])
s.rect(x + 9, y + 16, x + 17, y + 25, fill=G[2])
s.rect(x + 19, y + 19, x + 21, y + 25, fill=G[4])
s.disc(x + 20, y + 16, 2, G[3])
s.rect(x - 4, y + 16, x + 32, y + 17, fill=G[4])
s.line(x - 4, y + 16, x + 32, y + 16, G[6])
for xx in range(x - 4, x + 33, 4):
    s.line(xx, y + 16, xx, y + 30, G[4])
s.rect(x - 5, y + 30, x + 33, y + 32, fill=G[3])
s.sprite(CAT_SMALL, x + 21, y + 7, {"#": G[0]})

# a television on in another flat
x, y = COLS[1], ROWS[1]
frame(x, y, G[1])
for yy in range(y + 1, y + 26):
    for xx in range(x + 1, x + 28):
        f = 1 - ((xx - x - 20) ** 2 + (yy - y - 18) ** 2) ** 0.5 / 26
        if f * 1.2 > threshold(xx, yy):
            s.put(xx, yy, dim(ramp(AURORA, (yy - y) / 26), 0.35 + 0.5 * max(0, f)))
s.rect(x + 16, y + 15, x + 24, y + 21, fill=ramp(AURORA, 0.4))
s.rect(x + 17, y + 16, x + 23, y + 18, fill=ramp(AURORA, 1.0))
s.line(x + 14, y, x + 14, y + 26, G[2])
s.glow(x + 14, y + 13, 22, dim(AURORA[0], 0.12), 0.7, only=lambda xx, yy: s.get(xx, yy) == (11, 11, 14))

# a dim window with blinds
x, y = COLS[0], ROWS[3]
frame(x, y, G[4])
for yy in range(y + 2, y + 26, 3):
    s.line(x + 1, yy, x + 27, yy, G[2])

# neon sign on the corner
NX, NY = X0 - 15, 250
s.glow(NX + 6, NY + 22, 34, dim(CANDY[0], 0.14), 0.85)
s.glow(NX + 6, NY + 22, 20, dim(CANDY[0], 0.28), 0.8)
s.rect(NX, NY, NX + 12, NY + 46, fill=G[1], outline=ramp(CANDY, 0.0))
s.line(NX + 13, NY + 8, X0, NY + 8, G[3])
s.line(NX + 13, NY + 38, X0, NY + 38, G[3])
BA = ["...#..#", "....#.#", "..#....", "..#.#..", ".#...#.", ".#...#.", "#.....#"]
BAR = ["...#...", "...#...", "...#...", "...#...", "...#...", "...#...", "...#..."]
STAR = ["...#...", "...#...", "#######", ".#####.", "..###..", ".##.##.", "#.....#"]
for i, rows in enumerate((BA, BAR, STAR)):
    s.sprite(rows, NX + 3, NY + 4 + i * 14, {"#": ramp(CANDY, i / 2)})
s.line(X0, NY - 6, X0, NY + 52, dim(CANDY[0], 0.5))

fade_out(s, 404, 448)
s.save("noir_still_awake")
