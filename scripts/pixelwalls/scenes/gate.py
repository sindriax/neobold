"""Minimal: a gate standing in still water in front of a huge pale sun."""
from pixlib import CAT_SMALL, H, INK, PAPER, W, Scene

s = Scene(3)
HZ = 404
RED, DARK = "#FF5A4E", "#D23C4C"

s.bands(0, HZ, [
    (0, "#9C88EA"), (80, "#AC99EE"), (160, "#BEA8F1"), (228, "#D2B3F0"),
    (286, "#E8BDEA"), (334, "#F8C6DA"), (372, "#FFD2C6"), (HZ, "#FFE0BC"),
], soft=0.6)

SX, SY, SR = 120, 344, 66
s.glow(SX, SY, 92, "#FFE6D8", 0.55)
s.disc(SX, SY, SR, PAPER)
for y in range(SY + 20, SY + SR + 1):
    half = (SR ** 2 - (y - SY) ** 2) ** 0.5
    for x in range(round(SX - half), round(SX + half) + 1):
        if y < HZ:
            s.put(x, y, "#FFF4DC" if y < SY + 40 else "#FFE9C4")
s.streak(150, 318, 70, "#F3C3E2", "#FFD9CC")
s.streak(34, 356, 60, "#F6C8DC", "#FFDCC8")
s.streak(20, 250, 46, "#C9B0F2", "#DCC0F2")
for x, y in [(60, 290), (70, 284), (52, 280)]:
    for dx, dy in [(-2, -1), (-1, 0), (0, 1), (1, 0), (2, -1)]:
        s.put(x + dx, y + dy, "#8E78E6")

s.hill(-40, 70, HZ, 20, "#D8A6E2", 2)
s.hill(-60, 34, HZ, 12, "#C391DE", 4)
s.hill(176, 280, HZ, 24, "#D8A6E2", 6)
s.hill(212, 300, HZ, 13, "#C391DE", 8)

s.bands(HZ, H, [(HZ, "#F0BCE4"), (HZ + 28, "#D3A8EE"), (HZ + 66, "#B695EE"), (H - 26, "#9F84EA"), (H, "#8E78E6")], soft=0.7)
s.line(0, HZ, W, HZ, "#FFE9D6")
for y in range(HZ + 2, H, 2):
    depth = (y - HZ) / (H - HZ)
    half = 58 * (1 - depth * 0.5)
    for _ in range(4):
        cx = SX + s.rnd.gauss(0, half / 2.4)
        n = s.rnd.randint(3, 10 + int(depth * 10))
        s.line(int(cx - n / 2), y, int(cx + n / 2), y, PAPER if s.rnd.random() < 0.6 else "#FFE9D6")
for _ in range(50):
    x, y = s.rnd.randrange(W), s.rnd.randrange(HZ + 6, H)
    s.line(x, y, x + s.rnd.randint(3, 9), y, "#E3C6F5" if y < HZ + 60 else "#B7A6EF")

# ---------- gate ----------
BASE = HZ + 12
L, R = 98, 138


def gate(put_rect, put_line):
    put_rect(L, 348, L + 5, BASE, RED)
    put_rect(R, 348, R + 5, BASE, RED)
    put_rect(L + 4, 348, L + 5, BASE, DARK)
    put_rect(R + 4, 348, R + 5, BASE, DARK)
    put_rect(L - 1, BASE - 7, L + 6, BASE, INK)
    put_rect(R - 1, BASE - 7, R + 6, BASE, INK)
    put_rect(88, 362, 154, 366, RED)
    put_line(88, 366, 154, 366, DARK)
    put_rect(117, 347, 124, 361, RED)
    put_rect(119, 350, 122, 358, PAPER)
    put_rect(80, 341, 162, 347, RED)
    put_line(80, 347, 162, 347, DARK)
    put_rect(78, 337, 164, 340, INK)
    put_rect(76, 335, 80, 337, INK)
    put_rect(162, 335, 166, 337, INK)


gate(lambda x0, y0, x1, y1, c: s.rect(x0, y0, x1, y1, fill=c), lambda x0, y0, x1, y1, c: s.line(x0, y0, x1, y1, c))
s.sprite(CAT_SMALL, 143, 326, {"#": INK})

# reflection: the picture above the waterline mirrored, broken into ripples
src = s.im.copy()
sp = src.load()
for y in range(BASE + 1, BASE + 84):
    my = 2 * BASE - y
    if my < 320:
        break
    depth = (y - BASE) / 84
    if (y % 2 == 0 and depth > 0.15) or (y % 3 == 0 and depth > 0.55):
        continue
    shift = round(1.6 * depth * (1 if (y // 2) % 2 else -1) * (1 + (y % 3)))
    for x in range(70, 172):
        c = sp[x, my]
        if c in ((255, 90, 78), (210, 60, 76), (36, 28, 49)):
            if c == (36, 28, 49) and depth > 0.3:
                continue
            tint = "#F07A80" if c != (36, 28, 49) else "#5A4680"
            if depth > 0.5 and (x + y) % 3 == 0:
                continue
            s.put(x + shift, y, tint)

s.save("gate")
