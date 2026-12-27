"""Noir: a phone booth lit in the middle of nowhere, the receiver off the hook."""
from noir import G, SUNSET, fade_out, noir, pool, ramp
from pixlib import CAT, W

s = noir(644, stars=120, star_floor=430)
X0, X1, TOP, BASE = 62, 104, 296, 404
MID = (X0 + X1) // 2

# far pole and wires
s.rect(196, 262, 197, 430, fill=G[1])
s.rect(186, 270, 208, 270, fill=G[1])
s.wire(187, 269, X1, TOP + 2, 12, G[2])
s.wire(207, 269, W + 6, 262, 3, G[1])

for r, g, st in ((92, 1, 0.9), (64, 2, 0.85), (42, 3, 0.7)):
    s.glow(MID, TOP + 54, r, G[g], st, squash=1.25, only=lambda x, y: y < BASE)
pool(s, MID + 4, BASE + 4, 92, 0.3, [(1, 1, 0.9), (0.84, 2, 0.9), (0.66, 3, 0.9), (0.5, 4, 0.9), (0.34, 6, 0.8), (0.18, 8, 0.7)],
     only=lambda x, y: y >= BASE)

# side face, then the front
s.poly([(X0 - 9, TOP + 12), (X0, TOP + 8), (X0, BASE), (X0 - 9, BASE - 3)], fill=G[6])
for y in (TOP + 40, TOP + 72):
    s.line(X0 - 9, y + 3, X0, y, G[4])
s.line(X0 - 9, TOP + 12, X0 - 9, BASE - 3, G[4])
s.bands(TOP + 8, BASE, [(TOP + 8, G[9]), (TOP + 50, G[8]), (BASE, G[7])], x0=X0, x1=X1 + 1, soft=0.8)
# phone, shelf, the dangling receiver
s.rect(MID + 2, TOP + 30, MID + 16, TOP + 58, fill=G[3])
s.rect(MID + 4, TOP + 33, MID + 14, TOP + 37, fill=G[6])
for yy in range(TOP + 41, TOP + 53, 4):
    for xx in range(MID + 5, MID + 14, 4):
        s.put(xx, yy, G[7])
s.rect(MID + 12, TOP + 54, MID + 14, TOP + 56, fill=G[1])
s.rect(MID - 14, TOP + 60, MID + 18, TOP + 62, fill=G[5])
s.rect(MID - 12, TOP + 55, MID - 3, TOP + 59, fill=G[4])
s.line(MID - 12, TOP + 57, MID - 3, TOP + 57, G[6])
s.wire(MID + 3, TOP + 44, MID - 9, TOP + 84, 7, G[3])
s.rect(MID - 11, TOP + 84, MID - 8, TOP + 96, fill=G[2])
s.rect(MID - 12, TOP + 84, MID - 7, TOP + 86, fill=G[2])
s.rect(MID - 12, TOP + 94, MID - 7, TOP + 96, fill=G[2])
# frame
for x in (X0, X1 - 1):
    s.rect(x, TOP + 8, x + 1, BASE, fill=G[4])
s.line(MID - 3, TOP + 8, MID - 3, BASE, G[6])
for y in (TOP + 8, TOP + 40, TOP + 72, BASE - 2):
    s.rect(X0, y, X1, y + 1, fill=G[5])
s.rect(X0 - 3, TOP, X1 + 3, TOP + 8, fill=G[3])
s.line(X0 - 3, TOP, X1 + 3, TOP, G[5])
for x in range(X0, X1 + 1):
    c = ramp(SUNSET, (x - X0) / (X1 - X0))
    for y in range(TOP + 2, TOP + 6):
        s.put(x, y, c)
s.rect(X0 - 2, BASE, X1 + 2, BASE + 2, fill=G[5])
s.rect(MID - 1, TOP - 3, MID + 1, TOP - 1, fill=G[6])
for x, y in [(X0 - 14, TOP + 6), (X1 + 10, TOP - 8), (MID + 4, TOP - 14), (X1 + 18, TOP + 22), (X0 - 20, TOP + 30)]:
    s.put(x, y, G[9])

# grass at the edge of the light
for x in range(X0 - 44, X1 + 70, 3):
    if X0 - 12 < x < X1 + 6:
        continue
    near = max(0, 1 - abs(x - MID) / 80)
    s.line(x, BASE + 1, x + s.rnd.choice([-1, 0, 1]), BASE - s.rnd.randint(1, 6), G[1 + round(near * 4)])

# cat looking up at the booth
CXc, CYc = X1 + 10, BASE - 8
for i in range(22):
    for x in range(round(CXc + 4 + i * 1.3), round(CXc + 15 + i * 1.9)):
        if (x + i) % 2:
            s.put(x, BASE + 5 + i // 2, G[0])
s.sprite(CAT, CXc, CYc, {"#": G[2]})
for j, row in enumerate(CAT):
    if "#" in row:
        s.put(CXc + row.index("#"), CYc + j, G[7])

fade_out(s, BASE + 16, BASE + 40)
s.save("noir_phone_booth")
