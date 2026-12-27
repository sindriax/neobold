"""Night: a cat on the rooftops under a huge moon."""
from pixlib import CAT, H, PAPER, W, Scene

s = Scene(23)

s.bands(0, H, [
    (0, "#070A22"), (90, "#0A1030"), (180, "#0E1842"), (250, "#132359"),
    (310, "#193272"), (370, "#22458E"), (430, "#2F5BA8"), (480, "#4173BE"),
], soft=0.6)
s.stars(130, 330, ["#3E5AA8", "#7C9BE0", "#B7C8F5", PAPER], power=1.1)
for x, y in [(36, 52), (120, 30), (200, 84), (70, 170), (22, 250), (212, 214), (150, 132)]:
    s.twinkle(x, y, tip="#5F7ED0")

MX, MY, MR = 132, 316, 46
s.glow(MX, MY, 96, "#1D3A80", 0.8)
s.glow(MX, MY, 70, "#2A4F9C", 0.85)
s.glow(MX, MY, 56, "#4A76C4", 0.7)
s.disc(MX, MY, MR, "#FFF4C4")
for cx, cy, r in [(MX - 16, MY - 18, 9), (MX + 14, MY - 6, 6), (MX - 6, MY + 14, 11), (MX + 22, MY + 20, 5),
                  (MX + 4, MY - 30, 4), (MX - 30, MY + 4, 4), (MX + 28, MY - 22, 3)]:
    s.disc(cx, cy, r, "#F2E2A2")
    s.disc(cx + 1, cy + 1, r - 2, "#F8EBB4")
for y in range(MY - MR, MY + MR + 1):
    for x in range(MX - MR, MX + MR + 1):
        dx, dy = x - MX, y - MY
        if dx * dx + dy * dy <= MR * MR and (dx + 14) ** 2 + (dy + 12) ** 2 > (MR + 6) ** 2:
            s.put(x, y, "#EAD490")
s.streak(92, MY - 26, 74, "#1B356E", "#6F93D6")
s.streak(150, MY + 18, 70, "#22458E", "#86A8E4")
s.streak(8, 236, 64, "#132359", "#22458E")

# ---------- far skyline ----------
FAR = "#1C3676"
x = -6
while x < W:
    w, top = s.rnd.randint(12, 26), s.rnd.randint(392, 438)
    s.rect(x, top, x + w, H, fill=FAR)
    if s.rnd.random() < 0.4:
        s.rect(x + 3, top - 5, x + w - 5, top, fill=FAR)
    for _ in range(w // 3):
        s.put(x + s.rnd.randrange(1, w), top + s.rnd.randrange(4, 60), s.rnd.choice(["#7C9BE0", "#FFE08A", "#5F7ED0"]))
    x += w + s.rnd.randint(-2, 3)
# broadcast tower
TX = 34
for y in range(346, 440):
    half = 1 + (y - 346) * 0.12
    c = "#FF6B5E" if ((y - 346) // 9) % 2 == 0 else "#F4E9E0"
    s.put(round(TX - half), y, c)
    s.put(round(TX + half), y, c)
    if (y - 346) % 9 == 0:
        s.line(round(TX - half), y, round(TX + half), y, c)
s.line(TX, 330, TX, 346, "#FF6B5E")
s.put(TX, 329, "#FFE08A")
s.glow(TX, 329, 6, "#FF8FA3", 0.5)
s.rect(TX - 4, 380, TX + 4, 384, fill="#FF6B5E")
s.rect(TX - 6, 404, TX + 6, 407, fill="#F4E9E0")

# ---------- middle layer ----------
MID = "#122356"
LIT = ["#FFE08A", "#FFE08A", "#FFC978", "#FF8FB8", "#9EE6C8", "#B7A6EF"]


def tower(x0, x1, top, wall, pitch=(7, 8), size=(4, 5), chance=0.3, dark="#1A2E6C"):
    s.rect(x0, top, x1, H, fill=wall)
    for y in range(top + 6, H, pitch[1]):
        for x in range(x0 + 3, x1 - size[0], pitch[0]):
            s.rect(x, y, x + size[0] - 1, y + size[1] - 1, fill=s.rnd.choice(LIT) if s.rnd.random() < chance else dark)


tower(-4, 26, 420, MID)
tower(134, 178, 398, MID, chance=0.36)
s.rect(140, 390, 152, 398, fill=MID)
s.line(170, 380, 170, 398, MID)
tower(196, 244, 408, MID, chance=0.26)
s.rect(204, 400, 226, 408, fill=MID)


def neon(x, y, colour, cells):
    s.glow(x + 3, y + cells * 4, cells * 5, colour, 0.28, squash=1.2)
    s.rect(x, y, x + 6, y + cells * 8, fill="#0B1233", outline=colour)
    for i in range(cells):
        s.rect(x + 2, y + 2 + i * 8, x + 4, y + 6 + i * 8, fill=PAPER)
        s.put(x + 3, y + 4 + i * 8, colour)


neon(179, 410, "#FF6FA8", 5)
neon(126, 430, "#5FE0C0", 4)

# ---------- near rooftops ----------
NEAR, EDGE = "#0A1030", "#18265E"
DARKWIN = "#111B48"


def near(x0, x1, top):
    s.rect(x0, top, x1, H, fill=NEAR)
    s.rect(x0 - 1, top - 3, x1 + 1, top, fill=NEAR)
    s.line(x0 - 1, top - 3, x1 + 1, top - 3, EDGE)


def window(x, y, w=6, h=7, lit=None):
    s.rect(x, y, x + w - 1, y + h - 1, fill=lit or DARKWIN)
    if lit:
        s.rect(x, y + h - 3, x + w - 1, y + h - 1, fill={"#FFE08A": "#FFC978", "#FF8FB8": "#E0679A", "#9EE6C8": "#63C7A6"}[lit])


# tall building with the water tank and the cat
near(56, 126, 360)
for row, y in enumerate(range(372, H, 16)):
    for col, x in enumerate(range(62, 120, 12)):
        lit = "#FFE08A" if (row, col) in {(0, 1), (1, 3), (2, 0), (3, 2), (4, 4), (5, 1), (7, 3), (8, 0)} else \
              "#FF8FB8" if (row, col) in {(2, 3), (6, 2)} else "#9EE6C8" if (row, col) in {(4, 1)} else None
        window(x, y, 7, 8, lit)
    s.line(56, y + 11, 126, y + 11, EDGE)
# water tank
s.rect(66, 334, 88, 351, fill=NEAR)
s.poly([(66, 334), (77, 327), (88, 334)], fill=NEAR)
s.line(66, 339, 88, 339, EDGE)
s.line(66, 346, 88, 346, EDGE)
s.line(67, 334, 77, 328, EDGE)
for x in (68, 77, 86):
    s.line(x, 351, x, 357, NEAR)
s.line(66, 354, 88, 354, NEAR)
s.line(91, 336, 91, 357, NEAR)
for y in range(338, 357, 4):
    s.line(89, y, 91, y, NEAR)
# stair hut and aerial
s.rect(96, 345, 110, 357, fill=NEAR)
s.rect(100, 349, 104, 357, fill=DARKWIN)
s.line(60, 322, 60, 357, NEAR)
for y, half in ((324, 5), (328, 4), (332, 3)):
    s.line(60 - half, y, 60 + half, y, NEAR)
# cat against the moon
s.sprite(CAT, 113, 344, {"#": NEAR})

near(-6, 50, 444)
for y in range(456, H, 16):
    for x in range(0, 44, 12):
        window(x, y, 7, 8, "#FFE08A" if s.rnd.random() < 0.25 else None)
s.rect(8, 432, 22, 441, fill=NEAR)
s.line(10, 435, 20, 435, EDGE)
s.line(10, 438, 20, 438, EDGE)
s.line(38, 418, 38, 441, NEAR)
s.line(33, 421, 43, 421, NEAR)

near(138, 244, 456)
for y in range(468, H, 16):
    for x in range(144, 238, 12):
        window(x, y, 7, 8, s.rnd.choice(["#FFE08A", "#FFE08A", "#9EE6C8"]) if s.rnd.random() < 0.22 else None)
# washing line
for x in (150, 228):
    s.line(x, 436, x, 453, NEAR)
    s.line(x - 3, 437, x + 3, 437, NEAR)
s.wire(150, 437, 228, 437, 2, "#3E5AA8")
for x, w, h, c in [(158, 7, 9, "#FF8FB8"), (169, 5, 7, PAPER), (178, 9, 6, "#9EE6C8"), (191, 6, 10, "#B7A6EF"),
                   (201, 8, 7, "#FFD23F"), (213, 5, 8, PAPER)]:
    s.rect(x, 439, x + w - 1, 439 + h, fill=c)
    s.line(x, 439 + h, x + w - 1, 439 + h, "#3E5AA8")
s.rect(232, 440, 240, 453, fill=NEAR)

s.save("rooftops")
