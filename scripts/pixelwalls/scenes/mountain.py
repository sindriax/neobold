"""Minimal: the mountain over a lake at night."""
from pixlib import H, PAPER, W, Scene, threshold

s = Scene(17)
HZ = 440
PEAK_X, PEAK_Y = 124, 296

s.bands(0, HZ, [
    (0, "#0A081E"), (90, "#0E0B2A"), (180, "#141038"), (260, "#1B154C"),
    (320, "#261D66"), (368, "#35288A"), (404, "#4A38A8"), (426, "#6650C8"), (HZ, "#8A70DE"),
], soft=0.6)
s.stars(150, 380, ["#4A3C8A", "#8E7BE0", "#B7A6EF", PAPER], power=1.0)
for x, y in [(28, 60), (88, 24), (200, 50), (164, 140), (40, 190), (214, 236), (110, 100), (60, 300)]:
    s.twinkle(x, y, tip="#6B5AC0")
s.glow(66, 118, 30, "#191346", 0.8)
s.crescent(66, 118, 13, "#FFF6D6", cut=(7, -3))
s.streak(150, 262, 70, "#1B154C", "#35288A")
s.streak(-10, 332, 80, "#261D66", "#4A38A8")
s.streak(170, 372, 66, "#35288A", "#6650C8")


def slope(x):
    dx = abs(x - PEAK_X)
    if dx <= 8:
        return PEAK_Y + (1 if (x // 3) % 2 else 0)
    return PEAK_Y + round(150 * ((dx - 8) / 160) ** 0.7)


FINGERS = [0, 5, 11, 17, 9, 3, 12, 20, 8, 1, 7, 14, 4, 16, 10, 2]
for x in range(W):
    top = slope(x)
    lit = x < PEAK_X + 2 + (x % 5 == 0)
    for y in range(top, HZ + 1):
        ridge = PEAK_X + (y - PEAK_Y) * 0.12
        left = x < ridge or (x - ridge < 10 and (1 - (x - ridge) / 10) * 0.8 > threshold(x, y))
        s.put(x, y, "#2B2172" if left else "#1D1552")
    snow = PEAK_Y + 30 + FINGERS[(x // 2) % len(FINGERS)] - abs(x - PEAK_X) * 0.1
    for y in range(top, min(HZ, round(snow))):
        ridge = PEAK_X + (y - PEAK_Y) * 0.12
        s.put(x, y, "#EDE6FF" if x < ridge else "#B7A6EF")
    if top < snow - 2:
        s.put(x, top, "#FFFDF6" if x < PEAK_X + 8 else "#CFC2F5")
    elif x < PEAK_X:
        s.put(x, top, "#4A3CA0")

# tree line on the far shore
for x in range(W):
    h = 7 + 5 * abs(((x * 7) % 11) - 5) / 5 + (3 if x % 4 == 0 else 0) + 6 * abs(x - 120) / 120
    for y in range(HZ - round(h), HZ + 1):
        s.put(x, y, "#110D30")

# ---------- lake ----------
s.bands(HZ + 1, H, [(HZ + 1, "#4A38A8"), (HZ + 22, "#35288A"), (HZ + 50, "#261D66"), (H - 14, "#1B154C"), (H, "#141038")], soft=0.7)
s.line(0, HZ + 1, W, HZ + 1, "#110D30")
for y in range(HZ + 2, HZ + 70):
    depth = (y - HZ) / 70
    if y % 2 == 0 and depth > 0.2 or y % 3 == 0 and depth > 0.6:
        continue
    wob = round(1.5 * depth * (1 if (y // 2) % 2 else -1))
    for x in range(W):
        mirrored = HZ - (y - HZ) * 2.1
        top = slope(x - wob)
        snow = PEAK_Y + 30 + FINGERS[((x - wob) // 2) % len(FINGERS)]
        if mirrored < HZ - 12 and mirrored >= top:
            if depth > 0.5 and (x + y) % 3 == 0:
                continue
            s.put(x, y, "#8E7BD8" if mirrored < snow else "#1D1552")
for _ in range(46):
    x, y = s.rnd.randrange(W), s.rnd.randrange(HZ + 6, H)
    s.line(x, y, x + s.rnd.randint(3, 9), y, "#5A48B4" if y < HZ + 40 else "#33287A")
for y in range(HZ + 4, HZ + 60, 2):
    cx = 66 + s.rnd.gauss(0, 2 + (y - HZ) * 0.08)
    n = s.rnd.randint(2, 6)
    s.line(int(cx - n / 2), y, int(cx + n / 2), y, "#FFF6D6" if s.rnd.random() < 0.5 else "#B7A6EF")

# boat with a lantern, and its passenger
BX, BY = 162, HZ + 34
s.poly([(BX - 12, BY), (BX + 12, BY), (BX + 9, BY + 3), (BX - 9, BY + 3)], fill="#0A081E")
s.line(BX - 14, BY - 1, BX - 12, BY, "#0A081E")
s.line(BX + 12, BY, BX + 14, BY - 1, "#0A081E")
s.rect(BX - 2, BY - 7, BX + 1, BY - 1, fill="#0A081E")
s.rect(BX - 3, BY - 9, BX + 2, BY - 8, fill="#0A081E")
s.line(BX + 6, BY - 10, BX + 6, BY, "#0A081E")
s.rect(BX + 5, BY - 9, BX + 7, BY - 7, fill="#FFD98A")
s.glow(BX + 6, BY - 8, 9, "#6650C8", 0.5)
s.rect(BX + 5, BY - 9, BX + 7, BY - 7, fill="#FFE9A6")
s.sprite([".#.#", ".###", "####"], BX - 10, BY - 3, {"#": "#0A081E"})
for y in range(BY + 5, BY + 22, 2):
    n = s.rnd.randint(1, 4)
    s.line(BX + 6 - n // 2, y, BX + 6 + n // 2, y, "#FFD98A" if y < BY + 12 else "#C9A66B")

s.save("mountain")
