"""Saigon by night: the skyline over the river, and a pho cart on the quay."""
from pixlib import CAT_SMALL, H, INK, PAPER, W, Scene

s = Scene(41)
HZ, QUAY = 436, 488
DARK, BODY = "#0A0922", "#17123E"

s.bands(0, HZ, [
    (0, "#090820"), (96, "#0F0C30"), (184, "#171246"), (252, "#22185E"),
    (310, "#371F7C"), (360, "#5A2892"), (402, "#86349A"), (HZ, "#B84A92"),
], soft=0.62)
s.stars(70, 300, ["#4A3C8A", "#8E7BE0", "#B7A6EF", PAPER], power=1.0)
for x, y in [(128, 40), (200, 96), (96, 150), (26, 190), (214, 210), (168, 30)]:
    s.twinkle(x, y, tip="#6B5AC0")
s.glow(40, 92, 28, "#18124A", 0.8)
s.crescent(40, 92, 12, "#FFF6D6", cut=(6, -4))
s.streak(96, 300, 80, "#2B1A6C", "#7A2F9A")
s.streak(150, 352, 70, "#4A2488", "#C0509A")
s.streak(-6, 370, 60, "#4A2488", "#B84A92")

WARM = ["#FFE08A", "#FFE08A", "#FFC978", "#8FD0F0", "#FF8FB8"]
sources = []


def tower(x0, x1, top, chance=0.34, crown=None):
    s.rect(x0, top, x1, HZ, fill=BODY)
    s.line(x0, top, x0, HZ, "#241C5A")
    for y in range(top + 4, HZ - 3, 5):
        for x in range(x0 + 2, x1 - 1, 4):
            if s.rnd.random() < chance:
                s.rect(x, y, x + 1, y + 1, fill=s.rnd.choice(WARM))
    if crown:
        s.rect(x0 + 2, top - 5, x1 - 2, top - 1, fill=DARK, outline=crown)
        s.rect(x0 + 4, top - 3, x1 - 4, top - 3, fill=crown)
    s.put((x0 + x1) // 2, top - (6 if crown else 1), "#FF4D6D")
    sources.append(((x0 + x1) / 2, (x1 - x0) / 2, ["#FFE08A", "#FFC978", "#8E7BE0"]))


tower(-4, 18, 372)
tower(20, 42, 344, crown="#FF6FA8")
tower(82, 100, 356)
tower(102, 126, 326, crown="#5FE0C0")
tower(164, 184, 340)
tower(186, 208, 368, chance=0.42)
tower(212, 244, 350, crown="#FFD23F")

# the stepped tower: light strips that fade from cyan to pink
cx = 62


def led(y):
    t = (y - 214) / (HZ - 214)
    return "#5FE0E0" if t < 0.3 else "#9CC8F5" if t < 0.5 else "#B7A6EF" if t < 0.7 else "#FF8FC8" if t < 0.88 else "#FF6FA8"


s.line(cx, 194, cx, 214, "#5FE0E0")
s.put(cx, 193, "#FF4D6D")
s.glow(cx, 193, 5, "#FF8FA3", 0.45)
steps = [(2, 3, 214), (4, 4, 226), (5, 7, 246), (7, 8, 272), (9, 10, 304), (11, 11, 340)]
for hl, hr, top in steps:
    s.rect(cx - hl, top, cx + hr, HZ, fill=BODY)
for hl, hr, top in steps:
    for y in range(top, HZ):
        s.put(cx - hl, y, led(y))
        s.put(cx + hr, y, led(y))
    s.line(cx - hl, top, cx + hr, top, led(top))
for x in (cx - 3, cx + 1, cx + 5):
    for y in range(250, HZ):
        if y % 3:
            s.put(x, y, led(y) if (y // 9) % 2 else "#3A3080")
s.glow(cx, 320, 30, "#2A2070", 0.4, squash=3.6, only=lambda x, y: s.get(x, y) not in ((23, 18, 62),) and y < HZ)
sources.append((cx, 11, ["#5FE0E0", "#B7A6EF", "#FF6FA8", "#FF8FC8"]))

# the bud-shaped tower with its helipad
cx = 146
for y in range(262, HZ):
    t = (y - 262) / (HZ - 262)
    half = 1 + 8 * (t / 0.4) ** 0.6 if t < 0.4 else 9 - 2 * min(1, (t - 0.4) / 0.6)
    s.line(round(cx - half), y, round(cx + half), y, BODY)
    if y % 3 == 0 and t > 0.05:
        for x in range(round(cx - half) + 1, round(cx + half)):
            s.put(x, y, "#8FD0F0" if s.rnd.random() < 0.55 else "#34508C")
    s.put(round(cx - half), y, "#5FE0E0")
    s.put(round(cx + half), y, "#2E8FB0")
s.put(cx, 261, "#FF4D6D")
s.rect(cx - 22, 304, cx - 8, 305, fill=PAPER)
s.rect(cx - 20, 306, cx - 8, 306, fill="#5FE0E0")
s.put(cx - 22, 303, "#FF4D6D")
sources.append((cx, 9, ["#8FD0F0", "#5FE0E0", PAPER]))

# ---------- river ----------
s.bands(HZ, QUAY, [(HZ, "#3A2078"), (HZ + 12, "#231860"), (HZ + 30, "#18124A"), (QUAY, "#110D38")], soft=0.6)
s.line(0, HZ, W, HZ, DARK)
for x in range(0, W, 3):
    if s.rnd.random() < 0.7:
        s.disc(x, HZ - 1, s.rnd.choice([1, 1, 2]), DARK)
for x in range(2, W, 6):
    s.put(x, HZ - 1, "#FFE08A")
for y in range(HZ + 2, QUAY):
    depth = (y - HZ) / (QUAY - HZ)
    if y % 2 == 0 and depth > 0.3:
        continue
    for cx_, half, colours in sources:
        if s.rnd.random() < 0.85 - depth * 0.6:
            x = cx_ + s.rnd.gauss(0, half * 0.45 + depth * 1.5)
            n = s.rnd.randint(1, 4)
            s.line(int(x - n / 2), y, int(x + n / 2), y, s.rnd.choice(colours) if depth < 0.55 else "#5A48B4")
for _ in range(40):
    x, y = s.rnd.randrange(W), s.rnd.randrange(HZ + 4, QUAY)
    s.line(x, y, x + s.rnd.randint(2, 6), y, "#3A2C86")

# river boat with string lights
BX, BY = 150, HZ + 24
s.poly([(BX - 4, BY), (BX + 62, BY), (BX + 56, BY + 6), (BX + 2, BY + 6)], fill=DARK)
s.line(BX - 4, BY, BX + 62, BY, "#3A2C86")
s.rect(BX + 6, BY - 8, BX + 48, BY - 1, fill="#1C1650")
for x in range(BX + 8, BX + 46, 5):
    s.rect(x, BY - 6, x + 2, BY - 3, fill="#FFE08A")
s.rect(BX + 4, BY - 10, BX + 50, BY - 9, fill=DARK)
for x in (BX + 6, BX + 48):
    s.line(x, BY - 18, x, BY - 10, DARK)
s.wire(BX + 6, BY - 18, BX + 48, BY - 18, 3, "#3A2C86")
for i, x in enumerate(range(BX + 8, BX + 48, 4)):
    t = (x - BX - 6) / 42
    s.put(x, BY - 17 + round(12 * t * (1 - t)), ["#FF6FA8", "#FFD23F", "#5FE0C0", PAPER][i % 4])
for y in range(BY + 8, BY + 22, 2):
    for _ in range(2):
        x = BX + s.rnd.randint(4, 54)
        s.line(x, y, x + s.rnd.randint(1, 3), y, s.rnd.choice(["#FFE08A", "#FFC978", "#FF6FA8"]))

# ---------- quay ----------
s.bands(QUAY, H, [(QUAY, "#1F1852"), (QUAY + 18, "#18124A"), (H, "#110D38")], soft=0.8)
s.line(0, QUAY, W, QUAY, "#3A2C86")
for x in range(-4, W, 22):
    s.line(x, QUAY + 1, x - 10, H, "#150F40")
s.line(0, QUAY + 16, W, QUAY + 16, "#150F40")
for x in range(4, W, 18):
    s.rect(x, QUAY - 10, x + 1, QUAY, fill=DARK)
s.rect(0, QUAY - 10, W, QUAY - 9, fill=DARK)
s.line(0, QUAY - 11, W, QUAY - 11, "#3A2C86")
s.line(0, QUAY - 5, W, QUAY - 5, DARK)

# palm leaning in from the right
s.palm(232, QUAY + 4, 160, lean=-22, size=30, seed=12, trunk=(DARK, "#2A1E66"), leaf=(DARK, "#3A2180"))


def lamp(x):
    s.rect(x, QUAY - 44, x + 1, QUAY + 2, fill=DARK)
    s.rect(x - 1, QUAY - 2, x + 2, QUAY + 2, fill=DARK)
    s.glow(x, QUAY - 47, 9, "#6B5AC0", 0.45)
    s.rect(x - 1, QUAY - 49, x + 2, QUAY - 45, fill="#FFF3C4")
    s.line(x - 2, QUAY - 50, x + 3, QUAY - 50, DARK)
    s.line(x - 2, QUAY - 44, x + 3, QUAY - 44, DARK)


lamp(18)
lamp(196)

# pho cart
CX, CY = 64, QUAY - 22
s.glow(CX + 16, QUAY + 10, 52, "#3A2C86", 0.9, squash=0.36, only=lambda x, y: y > QUAY)
s.glow(CX + 16, QUAY + 6, 30, "#6B5AC0", 0.8, squash=0.36, only=lambda x, y: y > QUAY)
s.glow(CX + 16, CY, 30, "#3A2C86", 0.6, only=lambda x, y: y < QUAY - 12)
# canopy and neon
s.line(CX - 2, CY - 14, CX - 2, CY + 20, DARK)
s.line(CX + 34, CY - 14, CX + 34, CY + 20, DARK)
s.poly([(CX - 6, CY - 14), (CX + 38, CY - 14), (CX + 34, CY - 20), (CX - 2, CY - 20)], fill="#E8323C")
for x in range(CX - 2, CX + 36, 8):
    s.poly([(x, CY - 14), (x + 3, CY - 14), (x + 3, CY - 20), (x + 1, CY - 20)], fill="#FFD23F")
s.line(CX - 6, CY - 13, CX + 38, CY - 13, "#A8202C")
s.rect(CX + 4, CY - 37, CX + 28, CY - 24, fill=DARK, outline="#FF6FA8")
s.glow(CX + 16, CY - 30, 20, "#7A2F9A", 0.45, only=lambda x, y: not (CX + 4 <= x <= CX + 28 and CY - 37 <= y <= CY - 24) and y < CY - 20)
s.text(CX + 9, CY - 32, "PHO", "#FF8FC8", {2: ("hook", "horn")})
s.line(CX + 16, CY - 23, CX + 16, CY - 21, DARK)
# cart body
s.rect(CX, CY + 2, CX + 32, CY + 18, fill="#57C9B0")
s.rect(CX, CY + 14, CX + 32, CY + 18, fill="#35A08A")
s.rect(CX, CY + 1, CX + 32, CY + 2, fill=PAPER)
s.rect(CX + 2, CY - 9, CX + 18, CY, fill="#FFF3C4", outline="#C9A66B")
for x in range(CX + 4, CX + 17, 4):
    s.rect(x, CY - 6, x + 1, CY - 2, fill=s.rnd.choice(["#58C27E", "#FF9E5E", "#E8323C", PAPER]))
s.rect(CX + 21, CY - 6, CX + 30, CY, fill="#C9C4DC", outline="#7F789E")
for x, y in [(24, -9), (26, -12), (25, -15), (28, -10), (27, -17), (29, -13)]:
    s.put(CX + x, CY + y, PAPER)
for wx in (CX + 5, CX + 27):
    s.disc(wx, CY + 20, 2, DARK)
s.disc(CX + 12, CY - 11, 2, "#FFE08A")
# cook in a conical hat
VX, VY = CX + 42, QUAY + 1
s.sprite(["....#....", "...###...", "..#####..", ".#######.", "#########"], VX - 4, VY - 23, {"#": "#F6E3B0"})
s.line(VX - 4, VY - 19, VX + 4, VY - 19, "#D9BE7A")
s.rect(VX - 1, VY - 18, VX + 1, VY - 17, fill="#E8B894")
s.rect(VX - 2, VY - 16, VX + 2, VY - 7, fill="#FF8FB8")
s.line(VX - 3, VY - 14, VX - 6, VY - 11, "#FF8FB8")
s.line(VX - 1, VY - 6, VX - 1, VY, DARK)
s.line(VX + 1, VY - 6, VX + 1, VY, DARK)
# stools, table, a bowl
TX = CX + 58
s.rect(TX, QUAY - 6, TX + 14, QUAY - 5, fill="#8FC4F0")
s.line(TX + 2, QUAY - 4, TX + 2, QUAY + 1, "#629DCF")
s.line(TX + 12, QUAY - 4, TX + 12, QUAY + 1, "#629DCF")
s.rect(TX + 5, QUAY - 9, TX + 9, QUAY - 7, fill=PAPER)
s.put(TX + 7, QUAY - 11, PAPER)
for x, c in ((TX - 7, "#E8323C"), (TX + 17, "#E8323C"), (TX + 5, "#8FC4F0")):
    yy = QUAY + (5 if c == "#8FC4F0" else 0)
    s.rect(x, yy - 3, x + 4, yy - 2, fill=c)
    s.line(x, yy - 1, x, yy + 2, c)
    s.line(x + 4, yy - 1, x + 4, yy + 2, c)
s.sprite(CAT_SMALL, TX + 26, QUAY - 6, {"#": "#E3DAFB"})
s.put(TX + 28, QUAY - 3, INK)
s.put(TX + 30, QUAY - 3, INK)

# parked scooter
SX, SY = 24, QUAY - 9
for wx in (SX + 3, SX + 18):
    s.disc(wx, SY + 11, 3, DARK)
    s.disc(wx, SY + 11, 1, "#6B5AC0")
s.rect(SX + 1, SY + 6, SX + 10, SY + 9, fill="#FF6FA8")
s.rect(SX + 2, SY + 4, SX + 11, SY + 5, fill=DARK)
s.line(SX + 14, SY + 10, SX + 16, SY + 3, "#FF6FA8", width=2)
s.line(SX + 13, SY + 2, SX + 17, SY + 2, DARK)
s.rect(SX + 8, SY + 10, SX + 15, SY + 10, fill="#C94A8A")
s.put(SX + 18, SY + 4, "#FFE9A6")

s.save("saigon_night")
