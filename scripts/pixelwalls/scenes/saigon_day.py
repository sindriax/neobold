"""Saigon by day: tube houses, tangled wires, scooters and a banh mi cart."""
import math

from pixlib import CAT_SMALL, H, INK, PAPER, W, Scene

s = Scene(31)
PAVE, ROAD, FLOOR1 = 472, 488, 438
SHADOW = "#3A2C63"

s.bands(0, PAVE, [
    (0, "#2A9DBE"), (84, "#43B0C8"), (164, "#66C4CE"), (232, "#90D6D2"),
    (292, "#BDE6D0"), (344, "#E6EFC6"), (392, "#FFE8B0"), (PAVE, "#FFDD9A"),
], soft=0.62)
s.cumulus([(176, 296, 16), (196, 284, 20), (218, 292, 17), (238, 302, 14), (160, 306, 10), (206, 268, 12)],
          316, PAPER, "#FBF2E2", "#F2D9C6", 9)
s.cumulus([(40, 244, 10), (54, 238, 12), (70, 246, 9), (28, 250, 7)], 254, PAPER, "#FBF2E2", "#F2D9C6", 5)
s.cumulus([(96, 330, 8), (108, 326, 10), (122, 332, 7)], 338, PAPER, "#FBF2E2", "#F6E0C8", 4)

# ---------- hazy towers ----------
FAR, FARLIT = "#7CC3C6", "#A6DBD6"
for x0, x1, top in [(64, 80, 330), (84, 98, 312), (132, 146, 320), (184, 200, 334), (200, 214, 318)]:
    s.rect(x0, top, x1, PAVE, fill=FAR)
    s.line(x0, top, x0, PAVE, FARLIT)
    for y in range(top + 4, 420, 5):
        s.line(x0 + 2, y, x1 - 2, y, "#6DB6BC")
# the stepped tower with a spire
cx = 114
s.line(cx, 232, cx, 248, FAR)
for half_l, half_r, top in [(2, 3, 248), (4, 4, 258), (5, 7, 274), (7, 8, 296), (9, 10, 322), (11, 11, 352)]:
    s.rect(cx - half_l, top, cx + half_r, PAVE, fill=FAR)
    s.line(cx - half_l, top, cx - half_l, PAVE, FARLIT)
for x in (cx - 3, cx + 1, cx + 5):
    s.line(x, 262, x, PAVE, "#6DB6BC")
# the bud-shaped tower with its helipad
cx = 166
for y in range(274, PAVE):
    t = (y - 274) / 130
    half = 1 + 8 * (t / 0.4) ** 0.6 if t < 0.4 else 9 - 2 * min(1, (t - 0.4) / 0.6)
    s.line(round(cx - half), y, round(cx + half), y, FAR)
    s.put(round(cx - half), y, FARLIT)
    if y % 4 == 0 and t > 0.08:
        s.line(round(cx - half) + 2, y, round(cx + half) - 1, y, "#6DB6BC")
s.rect(cx - 19, 308, cx - 8, 309, fill=FARLIT)
s.rect(cx - 17, 310, cx - 8, 310, fill="#6DB6BC")

# palm behind the roofs
s.palm(228, 400, 96, lean=-8, size=24, seed=6, trunk=("#B98A6E", "#8C6258"), leaf=("#2C8C5A", "#58C27E"))

# ---------- tube houses ----------
def louvres(x0, y0, x1, y1, colour, dark):
    s.rect(x0, y0, x1, y1, fill=colour)
    for y in range(y0 + 1, y1, 2):
        s.line(x0, y, x1, y, dark)


def balcony(x0, x1, y, trim, plants=True):
    s.line(x0, y, x1, y, trim)
    s.line(x0, y + 7, x1, y + 7, trim)
    s.line(x0, y + 8, x1, y + 8, SHADOW)
    for x in range(x0, x1 + 1, 3):
        s.line(x, y, x, y + 7, trim)
    if plants:
        for px_ in (x0 + 2, x1 - 3):
            s.disc(px_, y - 2, 3, "#2C8C5A")
            s.disc(px_ - 1, y - 3, 1, "#58C27E")
            s.put(px_ + 1, y - 4, s.rnd.choice(["#FF6FA8", "#FFD23F", PAPER]))


def ac(x, y):
    s.rect(x, y, x + 8, y + 5, fill="#E9E6F2", outline="#9A93B8")
    s.disc(x + 3, y + 3, 1, "#9A93B8")
    s.line(x + 6, y + 2, x + 7, y + 2, "#9A93B8")


def tank(x, y):
    s.rect(x, y, x + 11, y + 7, fill="#D8E2EC")
    s.line(x, y, x + 11, y, PAPER)
    s.line(x, y + 4, x + 11, y + 4, "#A9B8CC")
    s.rect(x + 10, y, x + 11, y + 7, fill="#A9B8CC")
    for xx in (x + 1, x + 10):
        s.line(xx, y + 8, xx, y + 12, "#6F6A8A")
    s.line(x, y + 10, x + 11, y + 10, "#6F6A8A")


def house(x0, x1, floors, wall, dark, shutter, shutter_dark, trim=PAPER, kinds="AB", extras=()):
    top = FLOOR1 - 30 * floors - 6
    s.rect(x0, top, x1, PAVE, fill=wall)
    s.rect(x1 - 2, top, x1, PAVE, fill=dark)
    s.rect(x0 - 1, top, x1 + 1, top + 2, fill=trim)
    s.line(x0 - 1, top + 3, x1 + 1, top + 3, dark)
    mid = (x0 + x1) // 2
    for f in range(floors):
        fy = FLOOR1 - 30 * (f + 1)
        kind = kinds[f % len(kinds)]
        s.line(x0, fy + 29, x1 - 3, fy + 29, dark)
        if kind == "A":
            s.rect(mid - 9, fy + 3, mid + 8, fy + 24, fill=trim)
            louvres(mid - 8, fy + 5, mid - 1, fy + 24, shutter, shutter_dark)
            louvres(mid + 1, fy + 5, mid + 7, fy + 24, shutter, shutter_dark)
            s.rect(mid - 5, fy + 1, mid + 4, fy + 2, fill=trim)
            balcony(x0 + 4, x1 - 6, fy + 16, trim)
        elif kind == "B":
            for wx in (x0 + 5, x1 - 19):
                s.rect(wx, fy + 6, wx + 12, fy + 21, fill=SHADOW)
                louvres(wx, fy + 6, wx + 3, fy + 21, shutter, shutter_dark)
                louvres(wx + 9, fy + 6, wx + 12, fy + 21, shutter, shutter_dark)
                s.line(wx - 1, fy + 22, wx + 13, fy + 22, trim)
                s.line(wx - 1, fy + 5, wx + 13, fy + 5, trim)
        elif kind == "C":
            s.rect(x0 + 6, fy + 5, x1 - 8, fy + 22, fill="#5A7FB8")
            s.bands(fy + 5, fy + 23, [(fy + 5, "#4A6FA8"), (fy + 22, "#8FB8E0")], x0=x0 + 6, x1=x1 - 7, soft=1)
            for x in range(x0 + 6, x1 - 7, 8):
                s.line(x, fy + 5, x, fy + 22, trim)
            s.line(x0 + 6, fy + 13, x1 - 8, fy + 13, trim)
            balcony(x0 + 4, x1 - 6, fy + 18, trim, plants=False)
    for name, a, b in extras:
        if name == "ac":
            ac(x0 + a, FLOOR1 - b)
        elif name == "tank":
            tank(x0 + a, top - 13)
        elif name == "flag":
            y = FLOOR1 - b
            s.line(x0 + a, y, x0 + a + 7, y - 5, "#6F6A8A")
            s.rect(x0 + a + 4, y - 9, x0 + a + 11, y - 4, fill="#E8323C")
            s.put(x0 + a + 7, y - 7, "#FFD23F")
            s.put(x0 + a + 8, y - 7, "#FFD23F")
        elif name == "washing":
            y = FLOOR1 - b
            for i, c in enumerate(["#FF8FB8", PAPER, "#57C9B0", "#FFD23F", "#B7A6EF"]):
                s.rect(x0 + a + i * 5, y, x0 + a + i * 5 + 3, y + 4 + i % 2, fill=c)
        elif name == "tin":
            s.poly([(x0 + a, top), (x0 + a, top - 9), (x0 + b, top - 13), (x0 + b, top)], fill="#9A93B8")
            for x in range(x0 + a, x0 + b, 3):
                s.line(x, top - 9, x, top, "#7F789E")
            s.line(x0 + a - 1, top - 10, x0 + b + 1, top - 14, "#C9C4DC")
        elif name == "pediment":
            s.poly([(x0 + 6, top), ((x0 + x1) // 2, top - 9), (x1 - 6, top)], fill=wall, outline=trim)
            s.disc((x0 + x1) // 2, top - 3, 1, trim)
        elif name == "rail":
            for x in range(x0 + 2, x1 - 1, 3):
                s.line(x, top - 6, x, top, trim)
            s.line(x0 + 1, top - 6, x1 - 1, top - 6, trim)
    return top


def shop(x0, x1, board, ink, awning, text=None, marks=None, stripe=None):
    s.rect(x0 + 1, FLOOR1 + 12, x1 - 3, PAVE, fill="#2E2356")
    s.rect(x0 + 1, FLOOR1 - 2, x1 - 3, FLOOR1 + 8, fill=board)
    if text:
        s.text((x0 + x1 - 2 - s.text_width(text)) // 2, FLOOR1 + 2, text, ink, marks)
    for x in range(x0, x1 - 1):
        on = stripe and ((x - x0) // 4) % 2
        s.line(x, FLOOR1 + 9, x, FLOOR1 + (15 if (x - x0) % 4 in (1, 2) else 14), stripe if on else awning)
    s.line(x0, FLOOR1 + 9, x1 - 2, FLOOR1 + 9, PAPER)


YELLOW = ("#FFD166", "#E0A848", "#3F9E7A", "#2C7A5C")
house(0, 46, 2, *YELLOW, kinds="AB", extras=[("pediment", 0, 0), ("ac", 30, 14), ("flag", 34, 40)])
house(47, 92, 3, "#FF9FB4", "#DC7390", PAPER, "#D9CEE8", trim="#FFE3EA", kinds="BAC", extras=[("tank", 6, 0), ("washing", 10, 38), ("ac", 4, 76)])
house(93, 140, 2, "#8FDCC2", "#63B89C", "#2E7FA8", "#1F5F86", kinds="CA", extras=[("tin", 4, 30), ("rail", 0, 0)])
house(141, 188, 3, "#8FC4F0", "#629DCF", "#FFF3D6", "#E0CFA6", kinds="ABA", extras=[("pediment", 0, 0), ("ac", 31, 44), ("flag", 6, 70)])
house(189, 241, 2, "#F59A7A", "#CF7458", "#3F9E7A", "#2C7A5C", trim="#FFE9D6", kinds="BA", extras=[("tank", 30, 0), ("washing", 8, 8)])

shop(0, 46, "#E8323C", "#FFE9A6", "#E8323C", "PHO", {2: ("hook", "horn")}, stripe=PAPER)
shop(47, 92, "#3A2C63", "#FFD9A0", "#57C9B0", "CA PHE", {1: ("grave",), 5: ("circ",)})
shop(93, 140, PAPER, "#E0457B", "#FF8FB8", "HOA", stripe=PAPER)
shop(141, 188, "#FFD23F", "#C0303A", "#FF9E5E", "COM", {1: ("horn",)})
shop(189, 241, "#2E7FA8", PAPER, "#2E7FA8", "SUA XE", {1: ("hook", "horn")})

# what is inside each shop
# pho: pot and steam, stools
s.rect(6, 456, 22, 471, fill="#B98A6E")
s.rect(6, 456, 22, 458, fill="#E0B48E")
s.rect(9, 449, 17, 455, fill="#C9C4DC", outline="#7F789E")
s.disc(34, 452, 3, "#FFD98A")
s.line(34, 446, 34, 449, "#FFD98A")
for x in (26, 34):
    s.rect(x, 464, x + 4, 466, fill="#E8323C")
    s.line(x, 467, x, 471, "#E8323C")
    s.line(x + 4, 467, x + 4, 471, "#E8323C")
# cafe: counter, plants, a little table
s.rect(51, 458, 66, 471, fill="#6B4FD8")
s.rect(51, 456, 66, 458, fill=PAPER)
s.rect(54, 450, 58, 455, fill="#C9C4DC")
s.rect(61, 452, 63, 455, fill="#FF8FB8")
s.line(74, 462, 84, 462, PAPER)
s.line(79, 463, 79, 471, PAPER)
for x in (71, 85):
    s.rect(x, 465, x + 3, 466, fill="#57C9B0")
    s.line(x + 1, 467, x + 1, 471, "#57C9B0")
for x in (70, 78, 86):
    s.line(x, 450, x, 453, "#2C8C5A")
    s.disc(x, 455, 2, "#58C27E")
# flowers: buckets
for i, x in enumerate(range(97, 136, 8)):
    s.rect(x, 464, x + 5, 471, fill=["#57C9B0", "#FFD23F", "#8FC4F0", "#FF8FB8", "#B7A6EF"][i])
    for dx, dy, c in [(0, -3, "#FF6FA8"), (2, -5, "#FFD23F"), (4, -3, PAPER), (1, -6, "#FF9E5E"), (3, -7, "#FF6FA8"), (5, -5, "#B7A6EF")]:
        s.put(x + dx, 464 + dy, c)
        s.put(x + dx, 465 + dy, "#2C8C5A")
    s.line(x + 1, 462, x + 4, 462, "#2C8C5A")
for x in range(98, 136, 6):
    s.disc(x, 454, 2, s.rnd.choice(["#FF6FA8", "#FFD23F", "#FF9E5E", PAPER]))
# com: glass counter with trays
s.rect(146, 456, 176, 471, fill="#E9E6F2")
s.rect(146, 452, 176, 462, fill="#BFE9FF", outline="#7F9EC0")
for i, x in enumerate(range(149, 174, 6)):
    s.rect(x, 457, x + 3, 459, fill=["#FF9E5E", "#58C27E", "#FFD23F", "#C0303A", "#E0B48E"][i])
s.rect(146, 463, 176, 471, fill="#FF9E5E")
s.rect(180, 464, 184, 466, fill="#2E7FA8")
s.line(180, 467, 180, 471, "#2E7FA8")
s.line(184, 467, 184, 471, "#2E7FA8")
# repair shop: half-open shutter, tyres
for y in range(FLOOR1 + 16, 458, 2):
    s.line(190, y, 237, y, "#9A93B8")
    s.line(190, y + 1, 237, y + 1, "#7F789E")
for x in (196, 206):
    s.disc(x, 466, 5, INK)
    s.disc(x, 466, 2, "#2E2356")
s.rect(222, 462, 234, 471, fill="#E8323C")
s.rect(224, 458, 232, 461, fill="#C0303A")

# ---------- street tree ----------
TR = "#8C6258"
for y in range(336, ROAD - 2):
    x = 3 + round(2 * math.sin(y / 30))
    s.rect(x, y, x + 3, y, fill="#A87A66")
    s.put(x + 3, y, TR)
s.line(5, 360, -4, 340, TR, width=2)
s.line(6, 352, 24, 328, TR, width=2)
for cx, cy, r in [(4, 318, 18), (26, 306, 20), (44, 322, 14), (16, 290, 15), (38, 294, 12), (-6, 300, 12), (52, 310, 9)]:
    s.disc(cx, cy, r, "#1F7A50")
for cx, cy, r in [(2, 314, 14), (24, 300, 16), (42, 318, 10), (14, 286, 11), (36, 290, 8), (50, 307, 6)]:
    s.disc(cx - 2, cy - 3, r, "#2C9A62")
for cx, cy, r in [(0, 308, 7), (20, 292, 9), (38, 312, 5), (12, 281, 6), (34, 286, 4)]:
    s.disc(cx - 3, cy - 4, r, "#58C27E")
for _ in range(40):
    x, y = s.rnd.randrange(-6, 58), s.rnd.randrange(280, 336)
    if s.get(x, y) in ((31, 122, 80), (44, 154, 98)):
        s.put(x, y, "#145C3C")

# ---------- pavement and road ----------
s.rect(0, PAVE, W, ROAD - 1, fill="#E6D8C6")
s.line(0, PAVE, W, PAVE, "#F6EBDC")
for x in range(4, W, 12):
    s.line(x, PAVE + 1, x, ROAD - 3, "#D2C2AE")
s.rect(0, ROAD - 2, W, ROAD - 1, fill="#B8A894")
s.bands(ROAD, H, [(ROAD, "#9088AC"), (H, "#7C749C")], soft=1)
for x in range(-8, W, 34):
    s.rect(x, 512, x + 18, 513, fill=PAPER)
s.rect(1, ROAD - 6, 10, ROAD - 3, fill="#B8A894")

# ---------- poles and tangled wires ----------
POLE = "#7A748F"
for px_ in (45, 187):
    s.rect(px_, 388, px_ + 2, ROAD - 2, fill=POLE)
    s.line(px_, 388, px_, ROAD - 2, "#A39DB8")
    s.rect(px_ - 9, 394, px_ + 11, 395, fill=POLE)
    s.rect(px_ - 6, 404, px_ + 8, 405, fill=POLE)
    s.rect(px_ + 4, 410, px_ + 9, 418, fill="#5A5470", outline=INK)
for a, b in [((-10, 398), (45, 395)), ((46, 395), (188, 395)), ((188, 395), (W + 10, 398))]:
    for i in range(9):
        dy = [0, 1, 2, 9, 10, 11, 12, 13, 14][i]
        sag = [5, 8, 11, 4, 6, 9, 12, 7, 10][i]
        s.wire(a[0], a[1] + dy, b[0], b[1] + dy, sag, INK if i % 3 else "#3A2C63")
for px_ in (45, 187):
    for i, (dx, dy, r) in enumerate([(-5, 412, 4), (5, 402, 3), (-3, 420, 3), (-7, 404, 2)]):
        s.d.ellipse([px_ + dx - r, dy - r, px_ + dx + r, dy + r], outline=INK)
        s.d.ellipse([px_ + dx - r + 1, dy - r + 1, px_ + dx + r - 1, dy + r], outline="#3A2C63")
    s.wire(px_ + 1, 418, px_ + 22, 432, 5)
    s.wire(px_ + 1, 414, px_ - 24, 430, 4)

# ---------- street life ----------
def scooter(x, y, colour, dark, flip=False):
    k = -1 if flip else 1
    ox = x + (21 if flip else 0)

    def X(v):
        return ox + k * v

    for wx in (3, 18):
        s.disc(X(wx), y + 11, 3, INK)
        s.disc(X(wx), y + 11, 1, "#B7A6EF")
    s.d.rectangle([min(X(1), X(10)), y + 6, max(X(1), X(10)), y + 9], fill=colour)
    s.d.rectangle([min(X(1), X(10)), y + 9, max(X(1), X(10)), y + 9], fill=dark)
    s.d.rectangle([min(X(2), X(11)), y + 4, max(X(2), X(11)), y + 5], fill=INK)
    s.d.rectangle([min(X(8), X(15)), y + 10, max(X(8), X(15)), y + 10], fill=dark)
    s.line(X(14), y + 10, X(16), y + 3, colour, width=2)
    s.line(X(13), y + 2, X(17), y + 2, INK)
    s.put(X(17), y + 4, PAPER)
    s.put(X(18), y + 4, "#FFE9A6")
    s.line(X(16), y + 7, X(19), y + 8, colour)
    s.put(X(0), y + 6, "#E8323C")


scooter(134, ROAD - 19, "#FF8FB8", "#E0679A")
scooter(108, ROAD - 19, "#57C9B0", "#35A08A")
scooter(82, ROAD - 19, "#FFD23F", "#E0A848", flip=True)
s.sprite(CAT_SMALL, 126, 357, {"#": INK})
s.line(78, ROAD - 5, 160, ROAD - 5, "#C9B8A4")

# banh mi cart
CX, CY = 166, ROAD - 26
s.rect(CX, CY + 10, CX + 22, CY + 21, fill="#57C9B0")
s.rect(CX, CY + 19, CX + 22, CY + 21, fill="#35A08A")
s.rect(CX, CY, CX + 22, CY + 10, fill="#D6F1FF", outline="#7F9EC0")
for i, yy in enumerate((CY + 3, CY + 6)):
    for xx in range(CX + 3, CX + 19, 6):
        s.line(xx, yy, xx + 3, yy, "#E0A858")
        s.put(xx + 4, yy, "#C98A48")
s.rect(CX - 5, CY - 13, CX + 27, CY - 2, fill=PAPER, outline="#C0303A")
s.text(CX - 2, CY - 8, "BANH MI", "#C0303A", {1: ("acute",), 6: ("grave",)})
for wx in (CX + 4, CX + 18):
    s.disc(wx, CY + 23, 2, INK)
s.line(CX + 23, CY + 12, CX + 27, CY + 9, "#7A748F")

# vendor with a carrying pole
VX, VY = 30, ROAD - 2
s.sprite(["....#....", "...###...", "..#####..", ".#######.", "#########"], VX - 4, VY - 23, {"#": "#F6E3B0"})
s.line(VX - 4, VY - 19, VX + 4, VY - 19, "#D9BE7A")
s.rect(VX - 1, VY - 18, VX + 1, VY - 17, fill="#E8B894")
s.rect(VX - 2, VY - 16, VX + 2, VY - 8, fill="#B7A6EF")
s.rect(VX - 2, VY - 8, VX + 2, VY - 7, fill="#8E78E6")
s.line(VX - 1, VY - 6, VX - 2, VY, INK)
s.line(VX + 1, VY - 6, VX + 2, VY, INK)
s.line(VX - 13, VY - 15, VX + 13, VY - 15, "#8C6258")
for bx in (VX - 13, VX + 13):
    s.line(bx, VY - 15, bx - 3, VY - 7, "#8C6258")
    s.line(bx, VY - 15, bx + 3, VY - 7, "#8C6258")
    s.poly([(bx - 4, VY - 7), (bx + 4, VY - 7), (bx + 3, VY - 3), (bx - 3, VY - 3)], fill="#E0B070")
    s.line(bx - 4, VY - 7, bx + 4, VY - 7, "#C98A48")
    for dx, c in ((-2, "#58C27E"), (0, "#FF9E5E"), (2, "#FFD23F")):
        s.rect(bx + dx, VY - 9, bx + dx, VY - 8, fill=c)

# rider passing by
RX, RY = 196, 498
s.d.ellipse([RX - 1, RY + 13, RX + 23, RY + 16], fill="#6C6490")
scooter(RX, RY, "#8FC4F0", "#629DCF")
s.rect(RX + 6, RY - 5, RX + 9, RY + 3, fill="#FF9E5E")
s.line(RX + 9, RY - 3, RX + 14, RY + 1, "#FF9E5E")
s.rect(RX + 6, RY - 9, RX + 9, RY - 6, fill="#E8B894")
s.rect(RX + 5, RY - 10, RX + 9, RY - 8, fill="#E8323C")
s.line(RX + 8, RY + 4, RX + 11, RY + 9, INK)

s.save("saigon_day")
