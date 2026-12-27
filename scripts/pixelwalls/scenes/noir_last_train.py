"""Noir: the last train crossing a viaduct, its windows a line of light."""
from noir import AURORA, G, dim, fade_out, noir, ramp
from pixlib import W

s = noir(622, stars=130, star_floor=300)
DECK = 322

# viaduct
s.rect(0, DECK, W, 470, fill=G[2])
for _ in range(260):
    x, y = s.rnd.randrange(W), s.rnd.randrange(DECK + 6, 440)
    s.line(x, y, x + s.rnd.randint(2, 5), y, G[s.rnd.choice([1, 1, 3])])
for cx in (28, 88, 148, 208):
    s.d.ellipse([cx - 23, DECK + 17, cx + 23, DECK + 63], fill=G[3])
    s.d.ellipse([cx - 22, DECK + 18, cx + 22, DECK + 62], fill=G[0])
    s.rect(cx - 22, DECK + 40, cx + 22, 470, fill=G[0])
    s.line(cx - 23, DECK + 40, cx - 23, 470, G[3])
s.rect(0, DECK, W, DECK + 3, fill=G[4])
s.line(0, DECK + 4, W, DECK + 4, G[1])
s.line(0, DECK + 12, W, DECK + 12, G[3])
# masts and wire
for x in (14, 134):
    s.rect(x, DECK - 50, x + 1, DECK, fill=G[3])
    s.line(x, DECK - 46, x + 12, DECK - 46, G[3])
    s.line(x + 12, DECK - 46, x + 12, DECK - 43, G[3])
s.line(0, DECK - 42, W, DECK - 42, G[2])
s.wire(-106, DECK - 47, 26, DECK - 47, 4, G[2])
s.wire(26, DECK - 47, 146, DECK - 47, 4, G[2])
s.wire(146, DECK - 47, 266, DECK - 47, 4, G[2])

# train
TOP, BOT, NOSE = DECK - 33, DECK - 6, 40
def beam(x, y):
    d = NOSE - x
    return max(0, 1 - d / 46) * max(0, 1 - abs(y - (BOT - 11)) / (2 + d * 0.22)) if d > 0 else 0


s.dither(0, TOP, NOSE - 1, DECK - 1, G[2], lambda x, y: beam(x, y) * 1.6)
s.dither(0, TOP, NOSE - 1, DECK - 1, G[4], lambda x, y: beam(x, y) * 0.8)
s.dither(NOSE, TOP - 14, W - 1, TOP - 1, G[1], lambda x, y: 0.8 - (TOP - y) / 16)
s.poly([(NOSE + 8, TOP), (W + 4, TOP), (W + 4, BOT), (NOSE, BOT), (NOSE, TOP + 12)], fill=G[5])
s.line(NOSE + 8, TOP, W, TOP, G[7])
s.rect(NOSE + 10, TOP - 2, W, TOP - 1, fill=G[3])
for x in (96, 176):
    s.rect(x, TOP - 5, x + 26, TOP - 3, fill=G[3])
for a, b in [((138, TOP - 2), (146, TOP - 9)), ((146, TOP - 9), (154, TOP - 2)), ((141, TOP - 9), (151, TOP - 9))]:
    s.line(a[0], a[1], b[0], b[1], G[4])
s.rect(NOSE, BOT - 4, W, BOT, fill=G[3])
for x in range(NOSE + 1, W):
    c = ramp(AURORA, (x - NOSE) / (W - NOSE))
    s.put(x, BOT - 7, c)
    s.put(x, BOT - 6, dim(c, 0.75))
# cab
s.poly([(NOSE + 3, TOP + 10), (NOSE + 9, TOP + 4), (NOSE + 15, TOP + 4), (NOSE + 15, TOP + 14), (NOSE + 3, TOP + 14)], fill=G[8])
s.rect(NOSE + 18, TOP + 4, NOSE + 23, BOT - 9, outline=G[3])
s.rect(NOSE + 19, TOP + 6, NOSE + 22, TOP + 14, fill=G[9])
s.rect(NOSE, BOT - 13, NOSE + 1, BOT - 11, fill=G[9])
s.put(NOSE, BOT - 9, "#FF3B5C")
x, unit = NOSE + 28, 0
while x < W:
    if unit % 5 == 4:
        s.rect(x, TOP + 4, x + 11, BOT - 9, outline=G[3])
        s.line(x + 6, TOP + 4, x + 6, BOT - 9, G[3])
        s.rect(x + 1, TOP + 6, x + 5, TOP + 14, fill=G[9])
        s.rect(x + 7, TOP + 6, x + 10, TOP + 14, fill=G[9])
        x += 15
    else:
        s.rect(x, TOP + 5, x + 9, TOP + 14, fill=G[9], outline=G[3])
        s.line(x + 1, TOP + 13, x + 8, TOP + 13, G[8])
        r = s.rnd.random()
        if r < 0.5:
            hx = x + 2 + s.rnd.randrange(5)
            s.rect(hx, TOP + 10, hx + 1, TOP + 11, fill=G[3])
            s.rect(hx - 1, TOP + 12, hx + 2, TOP + 13, fill=G[3])
        elif unit == 6:
            s.sprite([".#.#.", ".###.", "#####"], x + 3, TOP + 11, {"#": G[2]})
        x += 12
    unit += 1
for wx in range(NOSE + 8, W, 46):
    s.rect(wx, BOT + 1, wx + 14, BOT + 4, fill=G[1])
# window light falling on the parapet and the wall
s.dither(NOSE + 20, DECK, W - 1, DECK + 3, G[7], 0.55)
s.dither(NOSE + 20, DECK + 5, W - 1, DECK + 20, G[3], lambda x, y: 0.7 - (y - DECK - 5) / 18)

fade_out(s, DECK + 62, DECK + 112)
s.save("noir_last_train")
